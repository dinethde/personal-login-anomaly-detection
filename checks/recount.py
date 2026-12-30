"""Counts the raw file a second time by another road: plain text lines instead of pandas. Compares with sample/whole_file_counts.csv.

Usage: python checks/recount.py <path to rba-dataset.csv>
"""
import csv
import os
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

PART = 100_000_000
SAVED = Path(__file__).parents[1] / "sample/whole_file_counts.csv"


def count(job):
    path, start = job
    found, people = Counter(), set()
    with open(path, "rb") as file:
        file.seek(start)
        file.readline()  # the header, or a row that the part before counts
        while file.tell() <= start + PART and (line := file.readline()):
            _, time, user, _ = line.split(b",", 3)
            _, successful, attack, theft = line.strip().rsplit(b",", 3)
            month = time[:7].decode()
            yes = successful == b"True", attack == b"True", theft == b"True"
            found[month, "rows"] += 1
            for name, flag in zip(("successful", "attack_ip", "theft"), yes):
                found[month, name] += flag
            found[month, "honest"] += yes == (True, False, False)
            if yes[0]:
                people.add(user)
    return found, people


if __name__ == "__main__":
    path = sys.argv[1]
    before = os.stat(path)
    with Pool(6) as pool:
        results = pool.map(count, [(path, start) for start in range(0, before.st_size, PART)], chunksize=1)
    found = sum((part for part, _ in results), Counter())
    saved = {(row["month"], name): int(row[name]) for row in csv.DictReader(open(SAVED)) for name in row if name != "month"}
    print("the same numbers for every month:", {key: n for key, n in found.items() if n} == {key: n for key, n in saved.items() if n})
    print({name: sum(n for (_, key), n in found.items() if key == name) for name in ("rows", "successful", "honest", "theft")})
    print("people with a successful login:", len(set().union(*(people for _, people in results))))
    print("the raw file is unchanged:", (before.st_size, before.st_mtime_ns) == (os.stat(path).st_size, os.stat(path).st_mtime_ns))
