"""Stage 3: k-means groups of networks, people and logins, made from February to August. The marks are not opened here."""
import hashlib
import os

os.environ["OMP_NUM_THREADS"] = "1"  # with more threads the same seed gave slightly different groups

import numpy as np
import pandas as pd
from clues import LOGIN_CLUES, TRIED_CLUES, strongest_clues, to_scale
from common import DATA, LATER, OUTPUTS, SEED, save_table
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

SIZES = {"networks": [10, 30, 100], "people": [10, 30, 100], "logins": [10, 100, 1000]}
LEARN_ROWS = 500_000  # the group centres are learned on at most this many random rows, then every row gets its nearest centre


def early_clues(kind, columns=None):
    """The clue table of February to August, with every clue on the same scale (average 0, spread 1)."""
    table = pd.read_pickle(DATA / f"clues_{kind}.pkl")
    if kind == "logins":
        table = table[pd.read_pickle(DATA / "logins.pkl")["time"] < LATER]
    else:
        table = table[table.index.get_level_values("month") < LATER]
    return to_scale(table[columns or table.columns], kind)


def make_groups(rows, size, seed, share=1.0):
    """Learns the centres on random rows. `share` below 1 first leaves a part of the rows out."""
    rng = np.random.default_rng(seed)
    allowed = rng.permutation(len(rows))[: int(share * len(rows))]
    return KMeans(size, n_init=1, random_state=seed).fit(rows[allowed[:LEARN_ROWS]])


if __name__ == "__main__":
    centres, groups, stability, sentences, prints = {}, {}, [], [], []
    runs = [(kind, None, size, "") for kind in SIZES for size in SIZES[kind]]
    runs.append(("logins", LOGIN_CLUES + TRIED_CLUES, 100, " with region and city"))
    loaded = None
    for kind, columns, size, extra in runs:
        columns = columns or (LOGIN_CLUES if kind == "logins" else None)
        if loaded != (kind, extra):
            table = early_clues(kind, columns)
            rows, names, loaded = table.to_numpy(), list(table.columns), (kind, extra)
        name = f"{kind} {size}{extra}"
        model = make_groups(rows, size, SEED)
        label = model.predict(rows)
        centres[name], groups[name] = model, pd.Series(label.astype("int16"), index=table.index)
        some = np.random.default_rng(0).permutation(len(rows))[:200_000]
        line = {"groups of": name, "rows": len(rows), "same seed again": (make_groups(rows, size, SEED).predict(rows) == label).mean()}
        for other in (1, 2, 3):
            line[f"seed {other}"] = adjusted_rand_score(label[some], make_groups(rows, size, other).predict(rows[some]))
        line["80% of the rows"] = adjusted_rand_score(label[some], make_groups(rows, size, 4, 0.8).predict(rows[some]))
        stability.append(line)
        counts = np.bincount(label, minlength=size)
        if kind != "logins" or size == 10:
            sentences += [{"groups of": name, "group": i, "rows": counts[i], "share": round(counts[i] / len(rows), 4), "what it is": text}
                          for i, text in enumerate(strongest_clues(model.cluster_centers_, names))]
        assert line["same seed again"] == 1, name
        prints.append({"groups of": name, "fingerprint": hashlib.sha256(label.astype("int16").tobytes()).hexdigest()[:16]})
        print(line, flush=True)
    pd.to_pickle(centres, DATA / "centres.pkl")
    pd.to_pickle(groups, DATA / "groups.pkl")
    save_table(pd.DataFrame(stability).set_index("groups of").round(3), "03_stability")
    save_table(pd.DataFrame(prints).set_index("groups of"), "03_fingerprints")  # shows later that the groups did not change
    pd.DataFrame(sentences).to_csv(OUTPUTS / "03_groups.csv", index=False)
