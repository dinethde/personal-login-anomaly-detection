"""Tries settings on the training months only and saves every try to tuning.csv. The test months stay closed.

python tune.py             train all tries (about 15 minutes)
python tune.py --quick     few users and one seed, to see that it runs; saves nothing

The list of tries and the rule for choosing were written down before the first run.
"""
import contextlib
import io
import itertools
import multiprocessing
import os
import sys
import time
from pathlib import Path

# One thread per process. The workers are copies of this process, and a copy of one that already runs several threads can hang.
os.environ["OMP_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402 - must come after the line above
import pandas as pd  # noqa: E402

HERE = Path(__file__).parent
QUICK = "--quick" in sys.argv
WORKERS = 8
SEEDS = [11, 12, 13]  # not the seeds of the final run
ATTACK_SEED = 2000  # not the attacks that logistic regression learns from

# The same 12 tries for A, B and C
LAYERS = [[16, 2, 16], [16, 4, 16], [16, 8, 16]]
LEARNING_RATES = [0.001, 0.003]
PATIENCE = [5, 15]
STRENGTHS = [0.01, 0.1, 1.0, 10.0]  # logistic regression
ABOUT_EQUAL = 0.02  # tries this close to the best count as equal; then the simplest one wins


def load_sections():
    """Runs sections 01 to 06 with the test months closed and returns their names."""
    names = {"__name__": "__main__", "QUICK": QUICK, "OPEN_TEST": False}
    os.environ["MPLBACKEND"] = "Agg"
    with contextlib.redirect_stdout(io.StringIO()):
        for path in sorted(Path("sections").glob("0[1-6]_*.py")):
            exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), names)
    return names


def average_caught(score, clues):
    """Share of attacks above the line that 5% of the normal logins go above: one number per type, and their average."""
    line = np.quantile(score(clues["normal"]), 1 - N["SETTINGS"]["false_alarms"])
    caught = {kind: float((score(clues[kind]) > line).mean()) for kind in N["KINDS"]}
    return {**caught, "average": float(np.mean(list(caught.values())))}


def try_autoencoder(job):
    version, layers, rate, patience, seed = job
    N["torch"].set_num_threads(1)
    settings = {**N["SETTINGS"]["autoencoder"], "patience": patience, version: {"layers": layers, "learning_rate": rate}}
    model = N["train_version"](version, CLUES["fit"], CLUES["tune"], seed, settings)
    return {"model": version, "layers": "-".join(map(str, layers)), "learning_rate": rate, "patience": patience, "seed": seed,
            "rounds": len(model.history), **average_caught(model.score, CLUES)}


def try_logistic(strength):
    settings = {**N["SETTINGS"], "logistic": {"strength": strength}}
    model = N["train_logistic"](CLUES["fit"], CLUES["known"], settings)
    return {"model": "logistic", "strength": strength, **average_caught(model.score, CLUES)}


def choose(tries):
    """The best average over the seeds. Among tries about equal to it, the first in the list, which is the simplest."""
    average = tries.groupby(["layers", "learning_rate", "patience"], sort=False)["average"].mean()
    return average[average >= average.max() - ABOUT_EQUAL].index[0], average


if __name__ == "__main__":
    os.chdir(HERE)
    N = load_sections()
    logins, all_clues = N["logins"], N["all_clues"]
    tune = logins["part"] == "tune"
    CLUES = {"fit": all_clues(logins[logins["part"] == "fit"]), "tune": all_clues(logins[tune]),
             "normal": all_clues(logins[tune & (logins["group"] == "regular")]),
             "known": pd.concat([all_clues(N["make_attacks"](kind, "train", 1000, N["users_of"]("fit"))) for kind in N["KINDS"]]),
             **{kind: all_clues(N["make_attacks"](kind, "train", ATTACK_SEED, N["users_of"]("tune"))) for kind in N["KINDS"]}}
    jobs = list(itertools.product("ABC", LAYERS, LEARNING_RATES, PATIENCE, SEEDS[:1] if QUICK else SEEDS))
    rows, started = [], time.time()
    with multiprocessing.get_context("fork").Pool(WORKERS) as pool:
        results = pool.imap(try_autoencoder, jobs)
        for number in range(1, len(jobs) + 1):
            rows.append(results.next(timeout=600))  # stops with an error instead of waiting for ever
            print(f"{number} of {len(jobs)} after {time.time() - started:.0f} s", flush=True)
    rows += [try_logistic(strength) for strength in STRENGTHS]
    tries = pd.DataFrame(rows)
    if not QUICK:
        tries.round(4).to_csv("tuning.csv", index=False)
    for version in "ABC":
        chosen, average = choose(tries[tries["model"] == version])
        print(f"\nversion {version}: chosen {chosen}\n{average.round(3).to_string()}")
    print("\n" + tries[tries["model"] == "logistic"][["strength", *N["KINDS"], "average"]].round(3).to_string(index=False))
