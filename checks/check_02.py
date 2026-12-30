"""Check of stage 2: tiny examples worked out by hand, then real rows counted again the slow way."""
import sys

sys.path.insert(0, "sections")
import importlib

import numpy as np
import pandas as pd
from clues import TRIED, VALUES, look_back, pair

stage = importlib.import_module("02_clues")

# by hand: person 7 logs in at 10, 20, 20 and 30. Person 8 at 5
count, last = look_back(np.array([7, 7, 7, 8, 9]), np.array([10, 20, 31, 5, 50]),
                        np.array([7, 7, 7, 7, 8]), np.array([10, 20, 20, 30, 5]))
assert count.tolist() == [0, 1, 4, 0, 0] and last.tolist() == [-1, 10, 30, -1, -1]

# two different pairs must never get the same number, also with large values
assert pair(pd.Series([1]), pd.Series([1_000_003])).tolist() != pair(pd.Series([2]), pd.Series([0])).tolist()

# by hand: Ann uses address 1, 1, 2 on days 1, 2, 30. Bob uses address 2 on day 29. Ann fails once on day 29
tiny = pd.DataFrame({"time": pd.to_datetime(["2020-02-02", "2020-02-03", "2020-03-01", "2020-03-01 12:00", "2020-03-02"], format="mixed"),
                     "user": [11, 11, 22, 11, 11], "ip": [1, 1, 2, 9, 2], "successful": [True, True, True, False, True]})
for column in VALUES + TRIED:
    tiny[column] = tiny["ip"]
tiny["time"] = tiny["time"].astype("datetime64[ms]")
tries, logins, failed = stage.prepare(tiny)
found = stage.login_clues(logins, logins, failed).round(4)
assert found["new_ip"].tolist() == [1, 0, 1, 1]
assert np.allclose(found["rare_ip"], [-np.log(1 / 2), -np.log(2 / 3), -np.log(1 / 4), -np.log(2 / 5)], atol=1e-3)
assert np.isclose(found["sudden_ip"].iloc[3], np.log(2 / 1), atol=1e-3)  # address 2: once last week, never before
assert np.allclose(found["earlier_logins"], np.log1p([0, 1, 0, 2]), atol=1e-3)
assert np.allclose(found["failed_before"], np.log1p([0, 0, 0, 1]), atol=1e-3)
assert np.allclose(found["days_since_last"], np.log1p([1, 1, 29, 28]), atol=1e-3)
assert found["address_changes"].tolist() == [0, 0, 0, 0]  # Ann changes address with this very login, not before it
print("the tiny examples are right")

tries, logins, failed = stage.prepare(pd.read_pickle("data/tries.pkl"))
clues = pd.read_pickle("data/clues_logins.pkl")
assert clues.index.equals(logins.index)
rng = np.random.default_rng(1)
for row in rng.choice(logins.index, 200, replace=False):
    login = logins.loc[row]
    mine = logins[(logins["user"] == login["user"]) & (logins["time"] < login["time"])]
    fails = failed[(failed["user"] == login["user"]) & (failed["time"] < login["time"])
                   & (failed["time"] >= login["time"] - pd.Timedelta(days=7))]
    today = login["time"].normalize()
    before = logins[logins["time"] < today]
    slow = {"earlier_logins": np.log1p(len(mine)), "failed_before": np.log1p(len(fails))}
    steps = mine["ip"].to_numpy()
    slow["address_changes"] = (steps[1:] != steps[:-1]).sum() / max(len(mine), 1)
    since = mine["time"].max() if len(mine) else pd.Timestamp("2020-02-01")
    slow["days_since_last"] = np.log1p((login["time"] - since) / pd.Timedelta(days=1))
    there = before[before["network"] == login["network"]]
    slow["rare_agent_on_network"] = -np.log(((there["agent"] == login["agent"]).sum() + 1) / (len(there) + 2))
    days = (today - pd.Timestamp("2020-02-01")).days
    for column in VALUES + TRIED:
        same = before.loc[before[column] == login[column], "time"]
        old = (same < today - pd.Timedelta(days=7)).sum()
        slow[f"new_{column}"] = float((mine[column] == login[column]).sum() == 0)
        slow[f"rare_{column}"] = -np.log((len(same) + 1) / (len(before) + 2))
        slow[f"sudden_{column}"] = np.log((len(same) - old + 1) / (old / max((days - 7) / 7, 1) + 1)) if days >= 14 else 0
    assert set(slow) == set(clues.columns)
    for name, number in slow.items():
        assert np.isclose(number, clues.loc[row, name], atol=1e-3), (row, name, number, clues.loc[row, name])
print("the clues of 200 random logins match a slow recount")

people, networks = pd.read_pickle("data/clues_people.pkl"), pd.read_pickle("data/clues_networks.pkl")
for table, rows, key in ((people, logins, "person"), (networks, tries, "network")):
    for month, who in table.sample(30, random_state=2).index:
        past = rows[(rows[key] == who) & (rows["time"] < month) & (rows["time"] >= month - pd.Timedelta(days=90))]
        got = table.loc[(month, who)]
        if key == "person":
            steps = past.sort_values("moment", kind="stable")
            slow = {"logins": np.log1p(len(past))}
            for column in ("country", "network", "ip", "agent"):
                line = steps[column].to_numpy()
                slow[f"different_{column}"] = np.log(len(set(line)))
                slow[f"changes_{column}"] = (line[1:] != line[:-1]).sum() / max(len(line) - 1, 1)
            gaps = np.diff(steps["moment"])
            slow["irregular"] = gaps.std(ddof=1) / max(gaps.mean(), 1) if len(gaps) > 1 else 1
        else:
            window = tries[(tries["time"] < month) & (tries["time"] >= month - pd.Timedelta(days=90)) & tries["successful"]]
            accounts = past.loc[past["user"] != stage.NOBODY, "user"].nunique()
            worked = past[past["successful"]]
            slow = {"tries": np.log1p(len(past)), "accounts": np.log1p(accounts), "failed_share": 1 - past["successful"].mean(),
                    "accounts_per_address": np.log((accounts + 1) / past["ip"].nunique()),
                    "first_time_visitors": worked["first_login"].mean() - window["first_login"].mean() if len(worked) else 0,
                    "days_seen": (month - past["time"].min()).days,
                    "agents_per_address": np.log(past["agent"].nunique() / past["ip"].nunique()),
                    "top_agent_share": past["agent"].value_counts().iloc[0] / len(past)}
        assert set(slow) == set(table.columns)
        for name, number in slow.items():
            assert np.isclose(number, got[name], atol=1e-3), (key, month, who, name, number, got[name])
print("30 people and 30 networks match a slow recount")
for name in ("logins", "people", "networks"):
    columns = set(pd.read_pickle(f"data/clues_{name}.pkl").columns)
    assert not columns & {"theft", "attack_ip", "successful", "honest", "round_trip"}
print("no mark is in a clue table")
