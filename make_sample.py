"""Makes the small sample that goes inside the notebook. The rows are copied as they are: this script makes nothing up. The published data itself is
artificial, made by its authors to follow the patterns of real logins.

Usage: python make_sample.py <path to rba-dataset.csv>
Data: Wiefling et al. (2022), https://github.com/das-group/rba-dataset, licence CC BY 4.0.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
START, END = "2020-02-03", "2020-12-01"  # December to February has no takeovers, so it is not used
TRAIN_END, TEST_START = "2020-09-01", "2020-09-08"
N_REGULAR = 20_000  # random users with 5 or more normal logins in the training months
N_SHORT = 5_000  # random users with fewer than that, also those who first appear later
N_POOL = 4_000  # failed logins from attack IPs, per period and place
MAIN_COUNTRY = "NO"
CHUNK = 2_000_000
COLUMNS = {
    "Login Timestamp": "time", "User ID": "user", "Country": "country", "ASN": "network",
    "Browser Name and Version": "browser", "OS Name and Version": "system", "Device Type": "device",
    "Login Successful": "successful", "Is Attack IP": "attack_ip", "Is Account Takeover": "takeover",
}
TEXT = ["Login Timestamp", "Country", "Browser Name and Version", "OS Name and Version", "Device Type"]


def read(path, names):
    """Yields the file in parts, because all 9 GB do not fit in memory."""
    parts = pd.read_csv(path, usecols=names, chunksize=CHUNK, dtype={n: str for n in names if n in TEXT},
                        keep_default_na=False)
    for part in parts:
        part = part.rename(columns=COLUMNS)
        yield part[(part["time"] >= START) & (part["time"] < END)]  # works on text: the dates are year first


def choose_users(path):
    """Counts normal logins per user, then picks the users. Returns {user: group}.

    Only the training months decide the group. Choosing by later logins would favour users who stay active and predictable
    in the test months, and make the false alarms look too low.
    """
    counts, taken_over = [], set()
    for part in read(path, ["Login Timestamp", "User ID", "Login Successful", "Is Attack IP", "Is Account Takeover"]):
        normal = part["successful"] & ~part["attack_ip"] & ~part["takeover"]
        months = np.select([part["time"] < TRAIN_END, part["time"] >= TEST_START], ["train", "test"], default="gap")
        counts.append(pd.crosstab(part.loc[normal, "user"], months[normal]))
        taken_over |= set(part.loc[part["takeover"], "user"])
    counts = pd.concat(counts).fillna(0).groupby(level=0).sum().sort_index()
    is_regular = counts["train"] >= 5
    rng = np.random.default_rng(SEED)
    regular = rng.choice(counts.index[is_regular], N_REGULAR, replace=False)
    short = rng.choice(counts.index[~is_regular], N_SHORT, replace=False)
    # How large each group is in the full file: needed to weigh the groups when one number for all users is wanted.
    group = np.where(is_regular, "regular", "short")
    population = counts.groupby(group).agg(users=("train", "size"), normal_train=("train", "sum"), normal_test=("test", "sum"))
    population.astype(int).rename_axis("group").to_csv(Path(__file__).with_name("population.csv"))
    print(population.astype(int), f"\n{len(taken_over)} users taken over")
    # A random user who was also taken over stays "random": they were picked by chance.
    return {u: "takeover" for u in taken_over} | {u: "short" for u in short} | {u: "regular" for u in regular}


def collect(path, groups):
    """Takes the successful logins and takeovers of the chosen users, and a random pool of failed logins from attack IPs."""
    rng = np.random.default_rng(SEED)
    logins, pools = [], {}
    for part in read(path, list(COLUMNS)):
        mine = part["user"].isin(groups.keys()) & (part["successful"] | part["takeover"])
        logins.append(part[mine])
        attack = part[part["attack_ip"] & ~part["successful"] & ~part["takeover"]].copy()
        attack["draw"] = rng.random(len(attack))
        train, test = attack["time"] < TRAIN_END, attack["time"] >= TEST_START
        home = attack["country"] == MAIN_COUNTRY
        for name, rows in {"train_home": train & home, "train_any": train, "test_home": test & home, "test_any": test}.items():
            pools[name] = pd.concat([pools.get(name), attack[rows]]).nsmallest(N_POOL, "draw")
    logins = pd.concat(logins)
    logins["group"] = logins["user"].map(groups)
    pool = pd.concat([rows.assign(group="pool_" + name) for name, rows in pools.items()]).drop(columns="draw")
    pool["user"] = -1  # whose account was attacked is not needed
    return logins, pool


def main():
    path = sys.argv[1]
    groups = choose_users(path)
    logins, pool = collect(path, groups)
    logins["user"] = logins["user"].rank(method="dense").astype(int)  # short numbers keep the file small
    sample = pd.concat([logins, pool])[[*COLUMNS.values(), "group"]]
    sample = sample.sort_values(["group", "user", "time"], kind="stable")
    for flag in ("successful", "attack_ip", "takeover"):
        sample[flag] = sample[flag].astype(int)
    out = Path(__file__).with_name("sample.csv.gz")
    sample.to_csv(out, index=False, compression={"method": "gzip", "mtime": 0})  # no date inside: same input, same file
    print(sample.groupby("group").agg(rows=("user", "size"), users=("user", "nunique"), attack_ip=("attack_ip", "sum"), takeover=("takeover", "sum")))
    print(f"{len(sample):,} rows, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
