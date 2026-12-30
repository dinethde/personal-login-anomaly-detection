"""Check of stage 1: 2,000 rows from the start and the middle of the raw file are in the table with their exact values."""
import sys

sys.path.insert(0, "sections")
import importlib

import numpy as np
import pandas as pd

stage = importlib.import_module("01_data")
tries, values = pd.read_pickle("data/tries.pkl"), pd.read_pickle("data/values.pkl")
kept_out = np.load("data/kept_out.npy")
print("types of the stored values:", {column: {type(value).__name__ for value in found} for column, found in values.items()})

names = pd.read_csv(stage.RAW, nrows=0).columns
found = asked = 0
for skip in (0, 9_000_000):
    raw = pd.read_csv(stage.RAW, skiprows=1 + skip, nrows=1000, names=names, dtype=str, keep_default_na=False)
    raw = raw[~raw["User ID"].astype("int64").isin(kept_out)]
    times = pd.to_datetime(raw["Login Timestamp"])
    near = tries[tries["time"].between(times.min(), times.max())]
    text = pd.DataFrame({column: near[column].map(lambda i, column=column: str(values[column][i])) for column in stage.TEXT.values()})
    rows = set(zip(near["time"], near["user"], *(text[column] for column in text)))
    for time, (_, row) in zip(times, raw.iterrows()):
        asked += 1
        found += (time, int(row["User ID"]), *(row[name] for name in stage.TEXT)) in rows
print(f"{found} of {asked} raw rows found again with exact values")
sys.exit(found != asked)
