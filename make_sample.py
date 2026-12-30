"""Cuts the sample for the notebook out of the 9 GB file, and counts the whole file day by day.
Rows are copied as they are: nothing is cleaned or made up here.

Usage: python make_sample.py <path to rba-dataset.csv> [number of people]
Data: Wiefling et al. (2022), https://github.com/das-group/rba-dataset, licence CC BY 4.0. Its values are artificial.
"""
import io
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_PEOPLE = 100_000
N_ATTACK_ROWS = 3_000  # for each month, from Norway and from elsewhere
HOME = "NO"
PART = 64_000_000  # bytes: the file does not fit in memory, so it is read in parts, several at a time
FILES = {"until_november": "2020-02-01", "final_test": "2020-12-01", "february": "2021-02-01"}  # file: its first day
COLUMNS = {
    "Login Timestamp": "time", "User ID": "user", "IP Address": "ip", "Country": "country", "ASN": "network",
    "Browser Name and Version": "browser", "OS Name and Version": "system", "Device Type": "device",
    "Login Successful": "successful", "Is Attack IP": "attack_ip", "Is Account Takeover": "theft",
}
FLAGS = ["successful", "attack_ip", "theft"]
COUNTED = ["country", "network", "browser", "system", "device"]
OUT = Path(__file__).parent / "sample"


def read_part(path, number):
    """The rows that start in one part of the file. Everything but numbers and flags stays text."""
    with open(path, "rb") as file:
        header = file.readline()
        start = max(number * PART, len(header))
        file.seek(start - 1)
        file.readline()  # finishes the row that began in the part before
        start = file.tell()
        rows = file.read(max(0, (number + 1) * PART - start))
        rows += b"" if rows.endswith(b"\n") or not rows else file.readline()
    types = {name: str for name, short in COLUMNS.items() if short not in ("user", "network", *FLAGS)}
    part = pd.read_csv(io.BytesIO(header + rows), usecols=list(COLUMNS), dtype=types, keep_default_na=False)
    return part.rename(columns=COLUMNS)


def count_part(job):
    """What the whole file is needed for: who logged in, who was robbed, and how often each value was used on each day."""
    part = read_part(*job)
    month = part["time"].str[:7]
    honest = part["successful"] & ~part["attack_ip"] & ~part["theft"]
    totals = part[FLAGS].assign(rows=1, honest=honest).groupby(month).sum()
    logins = part[part["successful"]]
    day = logins["time"].str[:10].rename("day")
    daily = [logins.groupby([day, logins[column].astype(str).rename("value")]).size().rename("logins").reset_index()
             .assign(column=column) for column in COUNTED]
    return totals, logins["user"].unique(), part.loc[part["theft"], "user"].unique(), pd.concat(daily)


def collect_part(job):
    """All successful logins of the chosen people, and random failed logins from known attack addresses."""
    path, number, chosen = job
    part = read_part(path, number)
    logins = part[part["user"].isin(chosen) & part["successful"]]
    attack = part[part["attack_ip"] & ~part["successful"] & ~part["theft"]]
    attack = attack.assign(draw=np.random.default_rng([SEED, number]).random(len(attack)))
    return logins, keep_random(attack)


def keep_random(attack):
    """The rows with the smallest random numbers, for each month, at home and elsewhere."""
    kinds = [attack["time"].str[:7], attack["country"] == HOME]
    return attack[attack.groupby(kinds)["draw"].rank(method="first") <= N_ATTACK_ROWS]


def write(rows, name):
    """One file for each period, so that the final test and February can stay closed."""
    file = np.array(list(FILES))[np.searchsorted(list(FILES.values()), rows.iloc[:, 0].str[:10], side="right") - 1]
    for period in FILES:
        out = OUT / f"{name}_{period}.csv.gz"
        # no date inside: same input, same file
        rows[file == period].to_csv(out, index=False, compression={"method": "gzip", "mtime": 0})
        print(f"{out.name}: {(file == period).sum():,} rows, {out.stat().st_size / 1e6:.2f} MB")


def main():
    path = sys.argv[1]
    n_people = int(sys.argv[2]) if len(sys.argv) > 2 else N_PEOPLE
    OUT.mkdir(exist_ok=True)
    parts = range(Path(path).stat().st_size // PART + 1)
    with Pool(8) as pool:
        totals, users, victims, daily = zip(*pool.imap(count_part, [(path, part) for part in parts]))
        everybody = np.unique(np.concatenate(users))
        victims = np.unique(np.concatenate(victims))
        # Everybody has the same chance, so 1% of the sample means 1% of all people's logins
        drawn = np.random.default_rng(SEED).choice(everybody, n_people, replace=False)
        chosen = np.union1d(drawn, victims)
        logins, attacks = zip(*pool.imap(collect_part, [(path, part, chosen) for part in parts]))

    logins = pd.concat(logins)
    logins["group"] = np.where(logins["user"].isin(drawn), "drawn", "robbed")
    attacks = keep_random(pd.concat(attacks)).drop(columns="draw").assign(group="attack", user=-1)
    logins["user"] = logins["user"].rank(method="dense").astype(int)  # short numbers keep the files small
    sample = pd.concat([logins, attacks]).sort_values(["group", "user", "time"], kind="stable")
    sample["ip"] = pd.factorize(sample["ip"])[0]  # a number instead of the address: only "same or not" matters
    sample[FLAGS] = sample[FLAGS].astype(int)
    write(sample[[*COLUMNS.values(), "group"]], "logins")

    daily = pd.concat(daily).groupby(["day", "column", "value"], as_index=False)["logins"].sum()
    write(daily, "daily")
    totals = pd.concat(totals).groupby(level=0).sum().rename_axis("month")
    totals.to_csv(OUT / "whole_file_counts.csv")
    print(totals.to_string())
    print(f"{len(everybody):,} people, {len(victims)} with a marked theft, {n_people:,} drawn")


if __name__ == "__main__":
    main()
