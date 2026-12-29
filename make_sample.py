"""Cuts the small sample that goes inside the notebook out of the 9 GB file. Rows are copied as they are: nothing is cleaned or made up here.

Usage: python make_sample.py <path to rba-dataset.csv>
Data: Wiefling et al. (2022), https://github.com/das-group/rba-dataset, licence CC BY 4.0. Its values are artificial.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
LEARN_END, PRACTICE_START, EXAM_START, END = "2020-09-01", "2020-09-08", "2020-12-01", "2021-03-01"
MAIN_FROM = 10  # a main person has at least this many honest logins in the learning months
N_MAIN, N_NEWER, N_ATTACK_ROWS = 10_000, 5_000, 5_000
HOME = "NO"
COLUMNS = {
    "Login Timestamp": "time", "User ID": "user", "IP Address": "ip", "Country": "country", "ASN": "network",
    "Browser Name and Version": "browser", "OS Name and Version": "system", "Device Type": "device",
    "Login Successful": "successful", "Is Attack IP": "attack_ip", "Is Account Takeover": "theft",
}
FLAGS = ["successful", "attack_ip", "theft"]
OUT = Path(__file__).parent


def read(path, columns):
    """Yields the file in parts, because it does not fit in memory. Everything but numbers and flags stays text, as in the file."""
    names = [name for name, short in COLUMNS.items() if short in columns]
    text = {name: str for name in names if COLUMNS[name] not in ("user", "network", *FLAGS)}
    for part in pd.read_csv(path, usecols=names, dtype=text, keep_default_na=False, chunksize=2_000_000):
        part = part.rename(columns=COLUMNS)
        yield part[part["time"] < END]  # the dates are year first, so text can be compared
        print(".", end="", flush=True)


def period_of(time):
    return np.select(
        [time < LEARN_END, time < PRACTICE_START, time < EXAM_START],
        ["learn", "gap", "practice"],
        default="exam",
    )


def choose_people(path):
    """Draws the people. Only the learning months decide who is a main person: later logins would favour people who stay active."""
    parts, victims = [], set()
    for part in read(path, ["time", "user", *FLAGS]):
        victims |= set(part.loc[part["theft"], "user"])
        part = part[part["successful"]]
        honest = ~part["attack_ip"] & ~part["theft"]
        parts.append(pd.DataFrame({"user": part["user"], "honest": honest, "period": period_of(part["time"])}))
    logins = pd.concat(parts, ignore_index=True)  # in time order, like the file
    logins["earlier"] = logins.groupby("user").cumcount()

    honest = logins[logins["honest"]]
    counts = pd.crosstab(honest["user"], honest["period"])
    is_main = counts["learn"] >= MAIN_FROM
    # The training rule: the first 10 logins are history only, then up to 10 per person are used
    usable = honest[(honest["period"] == "learn") & (honest["earlier"] >= MAIN_FROM)]
    left = usable.groupby("user").size().reindex(counts.index[is_main], fill_value=0)

    rng = np.random.default_rng(SEED)
    main = rng.choice(counts.index[is_main], N_MAIN, replace=False)
    newer = rng.choice(counts.index[~is_main], N_NEWER, replace=False)
    table = counts.groupby(np.where(is_main, "main", "newer")).sum().add_prefix("honest_")
    table.insert(0, "people", is_main.groupby(np.where(is_main, "main", "newer")).size())
    table["training_logins_by_the_rule"] = [left.clip(upper=10).sum(), 0]
    table["people_with_a_training_login"] = [(left > 0).sum(), 0]
    print("\nwhole file:", len(victims), "people with a marked theft")
    # A person drawn by chance keeps that group, even if their account was also stolen
    return {u: "theft" for u in victims} | {u: "newer" for u in newer} | {u: "main" for u in main}, table


def collect(path, group_of):
    """All successful logins of the chosen people, and random failed logins from known attack addresses for each period."""
    rng = np.random.default_rng(SEED)
    logins, attacks = [], {}
    for part in read(path, list(COLUMNS.values())):
        logins.append(part[part["user"].isin(group_of) & part["successful"]])
        attack = part[part["attack_ip"] & ~part["successful"] & ~part["theft"]]
        attack = attack.assign(draw=rng.random(len(attack)), period=period_of(attack["time"]))
        for period in ("learn", "practice", "exam"):
            for place, here in {"any": True, "home": attack["country"] == HOME}.items():
                rows = attack[(attack["period"] == period) & here]
                name = f"attack_{period}_{place}"
                attacks[name] = pd.concat([attacks.get(name), rows]).nsmallest(N_ATTACK_ROWS, "draw")
    logins = pd.concat(logins)
    logins["group"] = logins["user"].map(group_of)
    logins["user"] = logins["user"].rank(method="dense").astype(int)  # short numbers keep the file small
    # whose account it was is not needed
    attacks = pd.concat([rows.assign(group=name, user=-1) for name, rows in attacks.items()])
    return pd.concat([logins, attacks])[[*COLUMNS.values(), "group"]]


def main():
    path = sys.argv[1]
    group_of, table = choose_people(path)
    sample = collect(path, group_of).sort_values(["group", "user", "time"], kind="stable")
    sample["ip"] = pd.factorize(sample["ip"])[0]  # a number instead of the address: only "same or not" matters
    sample[FLAGS] = sample[FLAGS].astype(int)
    out = OUT / "sample.csv.gz"
    # no date inside: same input, same file
    sample.to_csv(out, index=False, compression={"method": "gzip", "mtime": 0})
    table.rename_axis("group").to_csv(OUT / "whole_file_counts.csv")
    print("\n", table.T.to_string())
    print(pd.crosstab(sample["group"], period_of(sample["time"])).to_string())
    print(f"{len(sample):,} rows, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
