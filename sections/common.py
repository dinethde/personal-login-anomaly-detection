"""Settings and small helpers that every stage uses."""
from pathlib import Path

import pandas as pd

RAW = Path("../archive/rba-dataset.csv")
DATA = Path("data")  # large tables, ignored by git
OUTPUTS = Path("outputs")  # small result tables

SEED = 42
START, LATER, END = "2020-02-01", "2020-09-01", "2020-12-01"  # find patterns before LATER, check them from LATER to END
KEPT_OUT = 0.20  # share of people who are never used here
NOBODY = -4324475583306591935  # one ID that stands for all failed tries with an unknown user name


def save_table(table, name):
    """Saves a small result table and prints it."""
    table.to_csv(OUTPUTS / f"{name}.csv")
    print(f"\n{name}\n{table.to_string()}", flush=True)
