# %% [markdown]
# # 1. The data
# Each row is one login to a large online service in Norway: when, who, from which address, network (ASN) and country, and on
# which browser, system and device. The data set was published by Wiefling et al. (2022) under CC BY 4.0. Its authors rebuilt
# the values **artificially** from real logins, so no real person can be recognised.
#
# The full file has 31 million rows. This notebook carries:
#
# | File | What it holds |
# |---|---|
# | `logins` | all successful logins of **100,000 people drawn at random**, everybody with the same chance. Also those of everybody else whose account is marked as stolen, and random failed logins from known attack addresses |
# | `daily` | from the **whole** file: how many successful logins each country, network, browser, system and device had on each day |
#
# The people were drawn without looking at thefts. Those added because they were robbed are only used to count how many marked thefts
# are caught. They never train a model and never count as honest logins.

# %%
import os
import time
from io import StringIO
from pathlib import Path

# One core for the maths. With work this small, more cores would only get in each other's way
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn

print(f"numpy {np.__version__}, pandas {pd.__version__}, scikit-learn {sklearn.__version__}, matplotlib {plt.matplotlib.__version__}")
assert tuple(int(part) for part in sklearn.__version__.split(".")[:2]) >= (1, 10), "please run: pip install scikit-learn==1.10.0"

started = time.perf_counter()
OPENED = ["until_november"]  # the lock: other months are only added here when their test begins

SEED = 42
HOME = "NO"  # Norway, where most people of this service log in from
VALUES = ["country", "network", "browser_name", "system_name", "device"]
DEVICE = ["browser_name", "system_name", "device"]
FIRST_LEARNING_DAY = "2020-03-01"  # February is only history, because everybody looks new in the first weeks
GAP = pd.Timedelta(days=7)  # we assume that a theft is confirmed after a week
KEPT_ASIDE = 0.20  # share of the drawn people who never train a model: settings are chosen on them
OUTPUTS = Path("outputs")
OUTPUTS.mkdir(exist_ok=True)
pd.set_option("display.max_colwidth", None)  # never cut a long text in a table
plt.style.use("tableau-colorblind10")  # colours that colour-blind readers can tell apart


def save(result, name):
    """Saves a table or a chart in outputs/ and shows it."""
    if isinstance(result, pd.DataFrame):
        result.to_csv(OUTPUTS / f"{name}.csv")
        display(result)
    else:
        result.savefig(OUTPUTS / f"{name}.png", dpi=130, bbox_inches="tight")
        plt.show()


tests = []  # every small example with a known answer, shown together in section 8


def check(part, what, expected, actual):
    """Compares a known answer with the answer of the code."""
    is_number = np.asarray(expected).dtype.kind == "f"
    same = np.allclose(expected, actual) if is_number else expected == actual
    tests.append({"part": part, "what is tested": what, "expected": expected,
                  "actual": np.asarray(actual).round(4).tolist() if is_number else actual,
                  "result": "pass" if same else "FAIL"})
    print("pass" if same else "FAIL", "-", what)


def read_table(file):
    return pd.read_csv(file, keep_default_na=False)  # otherwise "NA", Namibia, is read as missing


def read(kind, period):
    """Reads one file of the sample. A period that is still closed gives an error."""
    if period not in OPENED:
        raise PermissionError(f"{period} is still closed")
    return read_table(f"sample/{kind}_{period}.csv.gz")


raw = read("logins", "until_november")
print(f"{len(raw):,} rows, from {raw['time'].min()[:10]} to {raw['time'].max()[:10]}")
display(raw.head(3))

# %% [markdown]
# *The first three rows. Each address was replaced by a number, because only "the same address or not" matters.*
#
# ## Cleaning
# All cleaning is done by the code below. Nothing was corrected by hand, and the sample files are never changed.
#
# 1. **Short names beside the exact ones.** Without versions, because otherwise every update would look like a new browser. The rule:
#    drop each word that starts with a digit, unless it is the first word, because "1Password" is a name.
# 2. **An empty value** becomes "unknown". "NA" stays: it is the country code of Namibia.
#
# No row is removed.


# %%
def name_only(text):
    """'Opera Mobile 52.1.2254' becomes 'Opera Mobile'."""
    first, *rest = text.split(" ")
    return " ".join([first] + [word for word in rest if not word[:1].isdigit()]).strip() or "unknown"


def short_names(texts):
    return texts.map({text: name_only(text) for text in texts.unique()})


def clean_logins(rows):
    rows = rows.assign(browser_name=short_names(rows["browser"]), system_name=short_names(rows["system"]))
    rows["device"] = rows["device"].replace("", "unknown")
    rows["time"] = pd.to_datetime(rows["time"])
    rows[["successful", "attack_ip", "theft"]] = rows[["successful", "attack_ip", "theft"]].astype(bool)
    return rows


def clean_daily(rows):
    """The daily counts with the same short names as the logins."""
    rows = rows.assign(day=pd.to_datetime(rows["day"]), value=rows["value"].replace("", "unknown"))
    named = rows["column"].isin(["browser", "system"])
    rows.loc[named, "value"] = short_names(rows.loc[named, "value"])
    rows.loc[named, "column"] += "_name"
    return rows.groupby(["column", "value", "day"], as_index=False)["logins"].sum()


check("cleaning", "a version number is dropped", "Opera Mobile", name_only("Opera Mobile 52.1.2254"))
check("cleaning", "a digit in the name itself stays", "1Password", name_only("1Password"))
check("cleaning", "an empty name becomes unknown", "unknown", name_only(""))
cleaned = clean_logins(raw)
check("cleaning", "Namibia (NA) is not read as missing", ["NA", "NO"], read_table(StringIO("country\nNA\nNO"))["country"].tolist())
print(f"{len(raw):,} rows before cleaning, {len(cleaned):,} after")
example = raw.index[raw["browser"].str.startswith("Opera Mobile") & (raw["group"] == "drawn")][0]
save(pd.DataFrame({"before": raw.loc[example], "after": cleaned.loc[example]}).fillna("").loc[cleaned.columns],
     "01_one_row")

# %% [markdown]
# *One row before and after cleaning. The exact values stay, and two short names are added.*

# %%
before = {"browser_name": "browser", "system_name": "system"}
save(pd.DataFrame({
    "different values before": {column: raw[before.get(column, column)].nunique() for column in VALUES},
    "after": cleaned[VALUES].nunique(),
    "empty before": {column: raw[before.get(column, column)].astype(str).eq("").sum() for column in VALUES},
}), "01_cleaning")

# %% [markdown]
# *Cleaning leaves a few dozen browser and system names. Country and network are not touched.*
#
# ## Split by date
# A real service learns from the past and judges the future, so the split is by date. One rule makes all periods, for a test that
# starts on any day:
#
# | Period | When | Used for |
# |---|---|---|
# | history | February | only to know people's habits |
# | learn | from 1 March until 7 days before the next period | training |
# | limit | the month before the test, without its last 7 days | the alarm lines |
# | test | later months | judging |
#
# The 7 days between them are left out, because a service needs time to confirm a theft. The 7 days are our assumption.
#
# A login is **honest** if it worked, does not come from a known attack address and is not marked as a theft. This is only used for
# training and scoring, never in a clue.


# %%
def period_of(times, test_start):
    """The name of the period of each login, when the test starts on this day."""
    test = pd.Timestamp(test_start)
    limit = test - pd.DateOffset(months=1)
    starts = [pd.Timestamp("2020-02-01"), pd.Timestamp(FIRST_LEARNING_DAY), limit - GAP, limit, test - GAP, test]
    names = np.array(["history", "learn", "gap", "limit", "gap", "test"])
    return names[np.searchsorted(np.array(starts, dtype="datetime64[ns]"), times.to_numpy("datetime64[ns]"), side="right") - 1]


PRACTICE_START = "2020-09-01"


def load(*periods):
    """The cleaned tables that all later steps use, for one or more files of the sample."""
    rows = pd.concat([clean_logins(read("logins", period)) for period in periods], ignore_index=True)
    is_attack = rows["group"] == "attack"
    logins = rows[~is_attack].sort_values(["user", "time"], kind="stable").reset_index(drop=True)
    logins["honest"] = logins["successful"] & ~logins["attack_ip"] & ~logins["theft"]
    return {
        "logins": logins,
        "attack_rows": rows[is_attack].reset_index(drop=True),
        "daily": pd.concat([clean_daily(read("daily", period)) for period in periods], ignore_index=True),
    }


data = load("until_november")
logins = data["logins"]
logins["period"] = period_of(logins["time"], PRACTICE_START)

drawn_people = np.unique(logins.loc[logins["group"] == "drawn", "user"])
aside_people = np.random.default_rng(SEED).choice(drawn_people, round(KEPT_ASIDE * len(drawn_people)), replace=False)

split = logins.groupby("period").agg(
    first=("time", "min"), last=("time", "max"), logins=("time", "size"), honest_of_drawn_people=("honest", "sum"),
    marked_thefts=("theft", "sum"),
).loc[["history", "learn", "limit", "test"]]
split["honest_of_drawn_people"] = logins[logins["honest"] & (logins["group"] == "drawn")].groupby("period").size()
save(split, "01_split")
print(f"{len(drawn_people) - len(aside_people):,} people to train on, {len(aside_people):,} kept aside. The rest of the 100,000 first log in from December on")

# %% [markdown]
# *The periods follow each other and do not overlap. December to February lie in files of their own, which are still closed here.*

# %%
assert (split["last"].iloc[:-1] + GAP < split["first"].iloc[1:].to_numpy()).iloc[1:].all()  # 7 empty days around the limit period
assert split.loc["test", "last"] < pd.Timestamp("2020-12-01")
assert not logins[["user", "time", *VALUES]].isna().any(axis=None)
for closed in {"final_test", "february"} - set(OPENED):
    try:
        read("logins", closed)
        raise AssertionError(f"{closed} could be read too early")
    except PermissionError as error:
        print("as it should be:", error)
