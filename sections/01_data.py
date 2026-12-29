# %% [markdown]
# # 1. The data
# Each row is one login to a large online service in Norway: when, who, from which address, network (ASN) and country, and on
# which browser, system and device. The data set was published by Wiefling et al. (2022) under CC BY 4.0. Its authors rebuilt
# the values **artificially** from real logins, so no real person can be recognised.
#
# The full file has 31 million rows. This notebook carries a random sample of it, with the rows copied as they are.

# %%
import os
import time
from pathlib import Path

# One core for the maths. With work this small, more cores would only get in each other's way
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

started = time.perf_counter()
OPEN_EXAM = True  # the lock: opened once, on 30 December 2026, after the rules and code were saved in git

SEED = 42
VALUES = ["country", "network", "browser", "system", "device"]
HOME = "NO"  # Norway, where most people of this service log in from
HISTORY = 10  # a person's first logins are history only, so that we know their habits
PER_PERSON = 10  # at most this many training logins for each person
KEPT_ASIDE = 0.20  # share of the main people who never train a model: settings are chosen on them
OUTPUTS = Path("outputs")
OUTPUTS.mkdir(exist_ok=True)
plt.style.use("tableau-colorblind10")  # colours that colour-blind readers can tell apart


def save(result, name):
    """Saves a table or a chart in outputs/ and shows it."""
    if isinstance(result, pd.DataFrame):
        result.to_csv(OUTPUTS / f"{name}.csv")
        display(result)
    else:
        result.savefig(OUTPUTS / f"{name}.png", dpi=130, bbox_inches="tight")
        plt.show()


# otherwise "NA", Namibia, is read as missing
raw = pd.read_csv("sample.csv.gz", keep_default_na=False, parse_dates=["time"])
print(f"{len(raw):,} rows, from {raw['time'].min():%d %B %Y} to {raw['time'].max():%d %B %Y}")

display(raw.head(3))

# %% [markdown]
# *The first three rows. Each address was replaced by a number, because only "the same address or not" matters.*
#
# **Who is in the sample?**
#
# | Group | What it holds |
# |---|---|
# | main | 10,000 random people with 10 or more honest logins in the learning months |
# | newer | 5,000 random people with fewer, or who first appear later |
# | theft | everybody else whose account is marked as stolen in the data |
# | attack | random failed logins from known attack addresses. The simulated thieves are built from them |

# %% [markdown]
# ## Cleaning
# All cleaning is done by the code below. Nothing was corrected by hand, and the sample file is never changed.
#
# 1. **Names without versions.** Otherwise every update would look like a new browser. The rule: drop each word that starts with
#    a digit, unless it is the first word, because "1Password" is a name.
# 2. **An empty device** becomes "unknown".
# 3. **Repeated attack rows** are removed, so that one busy attacker does not count many times.


# %%
def name_only(text):
    """'Opera Mobile 52.1.2254' becomes 'Opera Mobile'."""
    first, *rest = text.split(" ")
    return " ".join([first] + [word for word in rest if not word[:1].isdigit()]).strip() or "unknown"


def clean(rows):
    rows = rows.copy()
    for column in ("browser", "system"):
        rows[column] = rows[column].map({text: name_only(text) for text in rows[column].unique()})
    rows["device"] = rows["device"].replace("", "unknown")
    rows[["successful", "attack_ip", "theft"]] = rows[["successful", "attack_ip", "theft"]].astype(bool)
    is_attack = rows["group"].str.startswith("attack")
    repeated = is_attack & rows.duplicated(["group", "time", "ip", *VALUES])
    return rows[~repeated].reset_index(drop=True)


cleaned = clean(raw)
print(f"{len(raw) - len(cleaned):,} repeated attack rows removed")
example = raw.index[raw["browser"].str.startswith("Opera Mobile") & (raw["group"] == "main")][0]
save(pd.DataFrame({"before": raw.loc[example], "after": cleaned.loc[cleaned["user"].eq(raw.loc[example, "user"])
                   & cleaned["time"].eq(raw.loc[example, "time"])].iloc[0]}), "01_one_row")

# %% [markdown]
# *One row before and after cleaning. Only the version numbers are gone.*

# %%
save(
    pd.DataFrame({"different values before": raw[VALUES].nunique(), "after": cleaned[VALUES].nunique()}),
    "01_cleaning",
)
names = pd.unique(cleaned[["browser", "system"]].to_numpy().ravel())
print(
    "names that still hold a digit:",
    sorted(name for name in names if any(letter.isdigit() for letter in name)),
)

# %% [markdown]
# *Cleaning leaves a few dozen browser and system names. Country, network and device type are not touched, apart from the empty
# devices.*
#
# ## Split by date
# A real service learns from the past and judges the future, so the split is by date.
#
# | Period | Dates | Used for |
# |---|---|---|
# | learn | 3 February to 31 August 2020 | training, and choosing the settings |
# | gap | 1 to 7 September | nothing, so that near-identical logins do not sit on both sides |
# | practice | 8 September to 30 November | trying out the whole exam. **Version 1 of this project already saw these months** |
# | exam | 1 December 2020 to 28 February 2021 | the final test, opened once |
#
# A login is **honest** if it worked, does not come from a known attack address and is not marked as a theft.

# %%
PERIOD_STARTS = {"learn": "2020-02-01", "gap": "2020-09-01", "practice": "2020-09-08", "exam": "2020-12-01"}


def period_of(times):
    starts = pd.to_datetime(list(PERIOD_STARTS.values()))
    return np.array(list(PERIOD_STARTS))[starts.searchsorted(times, side="right") - 1]


from_attack = cleaned["group"].str.startswith("attack")
attack_rows = cleaned[from_attack].assign(
    period=lambda rows: period_of(rows["time"]), place=lambda rows: rows["group"].str.split("_").str[-1]
)
logins = cleaned[~from_attack].sort_values(["user", "time"], kind="stable").reset_index(drop=True)
logins["honest"] = logins["successful"] & ~logins["attack_ip"] & ~logins["theft"]
logins["period"] = period_of(logins["time"])

main_people = np.sort(logins.loc[logins["group"] == "main", "user"].unique())
aside_people = np.random.default_rng(SEED).choice(
    main_people, round(KEPT_ASIDE * len(main_people)), replace=False
)
training_people = np.setdiff1d(main_people, aside_people)

split = logins.groupby("period").agg(
    first=("time", "min"),
    last=("time", "max"),
    logins=("time", "size"),
    honest=("honest", "sum"),
    marked_thefts=("theft", "sum"),
).loc[list(PERIOD_STARTS)]
split["failed attack rows"] = attack_rows.groupby("period").size().reindex(split.index, fill_value=0)
save(split, "01_split")
print(f"{len(training_people):,} main people to train on, {len(aside_people):,} kept aside")

# %% [markdown]
# *The periods follow each other and do not overlap. The exam months hold no marked theft, so only simulated thieves can be tested
# there.*
#
# The checks below stop the notebook if the split is ever wrong.

# %%
assert (split["last"].iloc[:-1].to_numpy() < split["first"].iloc[1:].to_numpy()).all()
assert split.loc["learn", "last"] < pd.Timestamp("2020-09-01")
assert split.loc["practice", "first"] >= pd.Timestamp("2020-09-08")
assert split.loc["practice", "last"] < pd.Timestamp("2020-12-01") <= split.loc["exam", "first"]
assert not set(training_people) & set(aside_people)

# %% [markdown]
# **The lock on the exam.** The logins to be judged can only be fetched with this function. It refuses to give the exam logins
# while the exam is closed.


# %%
def judged_logins(period, exam_open, group="main"):
    """The honest logins of one group of people in a period: the ones on which false alarms are counted."""
    if period == "exam" and not exam_open:
        raise PermissionError("the exam is still locked")
    return logins[logins["honest"] & (logins["period"] == period) & (logins["group"] == group)]
