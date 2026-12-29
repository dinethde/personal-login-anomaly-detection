# %% [markdown]
# # 1. The data
#
# Each row is one login to a large online service in Norway: when, who, from which country and network, and on which browser,
# system and device. The data is by Wiefling et al. (2022), shared under CC BY 4.0. The authors made it artificial, but it
# follows the patterns of the real logins.
#
# The full file has 31 million rows. This notebook carries a sample of 290,105 rows. No normal login was made up by me.

# %%
import builtins
import json
import os
import re
from pathlib import Path

# One core for all the maths, set before the maths libraries are loaded. Otherwise idle helper threads slow the training down.
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

QUICK = globals().get("QUICK", False)  # True: few users, for a fast check
OPEN_TEST = globals().get("OPEN_TEST", False)  # False: the test months stay closed while the model is being built

SETTINGS = json.loads(Path("settings.json").read_text(encoding="utf-8"))
VALUES = ["country", "network", "browser", "system", "device"]
OUTPUTS = Path("outputs")
OUTPUTS.mkdir(exist_ok=True)


IN_NOTEBOOK = hasattr(builtins, "display")  # Jupyter adds it


def show(thing):
    """Shows a table or chart in the notebook. As a script it prints tables only."""
    if IN_NOTEBOOK:
        display(thing)  # noqa: F821 - Jupyter provides it
    elif not isinstance(thing, plt.Figure):
        print(thing.to_string() if hasattr(thing, "to_string") else thing)


def save_table(table, name):
    table.to_csv(OUTPUTS / f"{name}.csv")
    show(table)


def save_chart(figure, name):
    figure.savefig(OUTPUTS / f"{name}.png", dpi=150, bbox_inches="tight")
    show(figure)
    plt.close(figure)


def load_rows():
    """The sample as a table. Empty cells stay empty text, so that Namibia ("NA") is not read as missing."""
    return pd.read_csv("sample.csv.gz", keep_default_na=False, parse_dates=["time"])


raw = load_rows()
print(f"{len(raw):,} rows, {raw['time'].min():%d %b %Y} to {raw['time'].max():%d %b %Y}")
show(raw.groupby("group").agg(rows=("time", "size"), attack_ip=("attack_ip", "sum"), takeovers=("takeover", "sum")))

# %% [markdown]
# **What the groups are.** `regular`: 20,000 random users with five or more normal logins in the training months. `short`: 5,000
# random users with fewer, or who first appear later. `takeover`: every user whose account was taken over. The `pool` rows are
# failed logins in the file from known attack addresses. The simulated attackers are built from them later.
#
# The sample holds far more regular users than their fair share, because personal clues need a past. The next table keeps the true
# sizes, so that results for *all* users can be weighed correctly.

# %%
POPULATION = pd.read_csv("population.csv", index_col="group")
show(POPULATION.assign(share_of_test_logins=(POPULATION["normal_test"] / POPULATION["normal_test"].sum()).round(2)))

# %% [markdown]
# ## Cleaning
# Three things are cleaned. A browser or system keeps only its name, so that an update does not look like a new browser. An empty
# device becomes "unknown". One takeover row was not a successful login, so it is removed: nobody got in.


# %%
def name_only(text):
    """'Chrome Mobile 81.0.4044' becomes 'Chrome Mobile'."""
    return re.sub(r"\s+[\d.]+$", "", text)


def clean(rows):
    rows = rows.copy()
    for column in ("browser", "system"):
        names = {text: name_only(text) for text in rows[column].unique()}
        rows[column] = rows[column].map(names)
    rows["device"] = rows["device"].replace("", "unknown")
    for flag in ("successful", "attack_ip", "takeover"):
        rows[flag] = rows[flag].astype(bool)
    return rows


assert name_only("Chrome Mobile 81.0.4044.1944") == "Chrome Mobile"
assert name_only("Mac OS X 10.14.6") == "Mac OS X"

cleaned = clean(raw)
show(pd.DataFrame({"different before": raw[VALUES].nunique(), "different after": cleaned[VALUES].nunique()}))

# %% [markdown]
# ## Split by time
# A real system learns from the past and judges the future, so the split is by date: training to the end of August, testing from
# 8 September. The week between is left out of both, so that near-identical logins do not end up on both sides.
#
# A **normal** login is successful, not from a known attack address and not marked as a takeover. The models learn from these only.


# %%
def period_of(times):
    train_end, test_start = SETTINGS["train_end"], SETTINGS["test_start"]
    return np.select([times < train_end, times >= test_start], ["train", "test"], default="gap")


def part_of(users):
    """Keeps 10% of the users aside: half to stop and compare models ("tune"), half to set the alarm lines ("alarm")."""
    names = np.sort(users.unique())
    draw = pd.Series(np.random.default_rng(SETTINGS["seed"]).random(len(names)), index=names)
    aside = SETTINGS["kept_aside_share"]
    part = pd.Series(np.select([draw < aside / 2, draw < aside], ["tune", "alarm"], default="fit"), index=names)
    return users.map(part)


from_pool = cleaned["group"].str.startswith("pool")
attack_pool = cleaned[from_pool].sort_values("group", kind="stable")  # "any" comes before "home"
attack_pool = attack_pool.drop_duplicates(["time", *VALUES]).reset_index(drop=True)
attack_pool["any_country"] = attack_pool["group"].str.endswith("_any")  # the others were picked from the main country only
attack_pool["period"] = period_of(attack_pool["time"])
attack_pool = attack_pool[["time", *VALUES, "period", "any_country"]]

logins = cleaned[~from_pool & cleaned["successful"]].sort_values(["user", "time"], kind="stable").reset_index(drop=True)
if QUICK:
    logins = logins[(logins["user"] % 10 == 0) | (logins["group"] == "takeover")].reset_index(drop=True)
logins["normal"] = ~logins["attack_ip"] & ~logins["takeover"]
logins["period"] = period_of(logins["time"])
random_user = logins["group"] != "takeover"
logins["part"] = part_of(logins["user"]).where(random_user & logins["normal"] & (logins["period"] == "train"), "")
logins = logins.drop(columns="successful")

counts = logins.groupby(["period", "group"]).agg(logins=("time", "size"), normal=("normal", "sum"), takeovers=("takeover", "sum"))
save_table(counts.loc[["train", "gap", "test"]], "01_split")

# %% [markdown]
# The checks below stop the notebook if the split is ever wrong.

# %%
assert logins.loc[logins["period"] == "train", "time"].max() < logins.loc[logins["period"] == "test", "time"].min()
assert logins[logins["part"] != ""].groupby("user")["part"].nunique().max() == 1  # a user is never on two sides
assert not logins.loc[logins["part"] != "", ["attack_ip", "takeover"]].any(axis=None)  # nothing bad to learn from
print("normal training logins:", logins.loc[logins["part"] != "", "part"].value_counts().to_dict())
