"""Check of stage 1: counts the raw file again with Python's own csv reader, row by row, without pandas."""
import csv
import sys
from collections import Counter

import numpy as np

NOBODY = "-4324475583306591935"
kept_out = {str(user) for user in np.load("data/kept_out.npy")}
counts, users = Counter(), {}
top = Counter()
with open("../archive/rba-dataset.csv", newline="", encoding="utf-8") as file:
    rows = csv.reader(file)
    names = next(rows)
    time, user, ok, bad_ip, theft = (names.index(name) for name in (
        "Login Timestamp", "User ID", "Login Successful", "Is Attack IP", "Is Account Takeover"))
    for number, row in enumerate(rows):
        if number % 4_000_000 == 0:
            print(".", end="", flush=True)
        month = row[time][:7]
        if not "2020-02" <= month <= "2020-11":
            continue
        period = "September to November" if month >= "2020-09" else "February to August"
        groups = ["all people"] if row[user] in kept_out else ["all people", "used here"]
        for group in groups:
            key = (group, period)
            counts[(*key, "tries")] += 1
            counts[(*key, "successful")] += row[ok] == "True"
            counts[(*key, "honest")] += (row[ok], row[bad_ip], row[theft]) == ("True", "False", "False")
            counts[(*key, "thefts")] += row[theft] == "True"
            counts[(*key, "failed with unknown name")] += row[user] == NOBODY
            if row[user] != NOBODY:
                users.setdefault(key, set()).add(row[user])
        if row[ok] == "False":
            top[row[user]] += 1
        elif row[user] == NOBODY:
            counts["successful logins of the unknown name"] += 1
counts.update({(*key, "people"): len(found) for key, found in users.items()})

print("\nmost failed tries:", top.most_common(3))
print("successful logins of the unknown name:", counts.pop("successful logins of the unknown name", 0))
wrong = 0
with open("outputs/01_counts.csv") as file:
    rows = csv.reader(file)
    names = next(rows)[2:]
    for group, period, *numbers in rows:
        for name, number in zip(names, numbers):
            same = int(number) == counts[(group, period, name)]
            wrong += not same
            print("same " if same else "WRONG", group, "|", period, "|", name, number, counts[(group, period, name)])
sys.exit(f"{wrong} counts differ" if wrong else 0)
