# %% [markdown]
# # 2. Turning a login into clues
# A model needs numbers. Each clue answers one question about a login:
#
# | Clue | Question |
# |---|---|
# | `rare_country`, `rare_network` | How rare is this country, or network, for everybody else? |
# | `surprise_country`, `_network`, `_browser_name`, `_system_name`, `_device` | How unusual is this value for this person? |
# | `new_address` | Has this person never used this address? |
# | `new_address_settled` | Is it a new address, for someone who rarely changes it? |
# | `experience` | How many earlier logins do we know of this person? |
#
# **Rare for everybody.** $P$ is the share of all logins **before today** with this value, without the person's own logins.
# The clue is $-\ln P$: the rarer, the higher. It is counted in the whole file, day by day.
#
# **Unusual for this person.** The person has $N$ earlier logins, and $c$ of them had this value. We blend their own share with
# everybody's:
#
# $$\text{share} = \text{trust} \cdot \frac{c}{N} + (1 - \text{trust}) \cdot P \qquad \text{trust} = \frac{N}{N + m}$$
#
# At a first login the trust is 0, so only everybody counts. With every login the person's own past weighs more. The clue is
# $-\ln(\text{share})$. This is known as an m-estimate (Micci-Barreca, 2001).
#
# **The rule that matters most:** a clue only uses what was known before that login. No clue uses the marks of thefts.


# %%
def count_before(events, history, column=None):
    """For each event: how many earlier logins in `history` have the same person (and the same value in `column`)."""
    same = ["user"] if column is None else ["user", column]
    past = history[["time", *same]].sort_values("time", kind="stable")
    past["count"] = past.groupby(same).cumcount() + 1  # this was the person's 1st, 2nd, 3rd ... login of this kind
    asked = events[["time", *same]].assign(row=np.arange(len(events))).sort_values("time", kind="stable")
    # merge_asof finds the last matching login before each event. Two logins at the same moment do not count each other
    found = pd.merge_asof(asked, past, on="time", by=same, allow_exact_matches=False)
    return found.set_index("row")["count"].sort_index().fillna(0).to_numpy()


def share_of_others(events, history, daily, column):
    """P: the share of other people's logins with this value, on all days before today."""
    today = events.assign(time=events["time"].dt.normalize(), value=events[column].astype(str), row=np.arange(len(events)))
    counts = daily[daily["column"] == column].sort_values("day")
    counts = counts.assign(so_far=counts.groupby("value")["logins"].cumsum(), time=counts["day"].astype(today["time"].dtype))
    all_values = counts.groupby("time")["logins"].sum().cumsum().rename("all_so_far").reset_index()

    asked = today[["time", "value", "row"]].sort_values("time", kind="stable")
    found = pd.merge_asof(asked, counts[["time", "value", "so_far"]], on="time", by="value", allow_exact_matches=False)
    found = pd.merge_asof(found, all_values, on="time", allow_exact_matches=False).set_index("row").sort_index().fillna(0)
    if "simulated" in history:  # logins of a simulated thief are not in the daily counts, so they cannot be taken out of them
        history = history[~history["simulated"]]
    with_value = found["so_far"].to_numpy() - count_before(today, history, column)
    total = found["all_so_far"].to_numpy() - count_before(today, history)
    # One pretend login with the value and one without it, so that the share is never exactly 0 or 1
    return (with_value + 1) / (total + 2)


def surprise(count, total, share, m):
    trust = total / (total + m)
    own_share = count / np.maximum(total, 1)
    return -np.log(trust * own_share + (1 - trust) * share)


def address_change_rate(events, history, usual_rate):
    """How often this person changed address between two logins so far. Little history: close to the usual rate."""
    past = history.sort_values(["user", "time"], kind="stable")
    changed = past["ip"].ne(past["ip"].shift()) & past["user"].eq(past["user"].shift())
    changes = count_before(events, past[changed])
    pairs = np.maximum(count_before(events, history) - 1, 0)
    return (changes + 5 * usual_rate) / (pairs + 5)  # as if we had seen 5 usual pairs before


def build_clues(events, history, daily, m, usual_rate):
    """The table of clues for some logins or simulated thieves, one row for each."""
    total = count_before(events, history)
    clues = {"earlier_logins": total}
    for column in VALUES:
        share = share_of_others(events, history, daily, column)
        if column in ("country", "network"):
            clues[f"rare_{column}"] = -np.log(share)
        clues[f"surprise_{column}"] = surprise(count_before(events, history, column), total, share, m)
    clues["new_address"] = (count_before(events, history, "ip") == 0).astype(float)
    clues["new_address_settled"] = clues["new_address"] * (1 - address_change_rate(events, history, usual_rate))
    clues["experience"] = np.log1p(total)
    clues |= {"network": events["network"].to_numpy(), "time": events["time"].to_numpy()}  # no clues, but needed to look up the network
    return pd.DataFrame(clues, index=events.index)


FAR_AWAY_CLUES = ["rare_country", "rare_network"]
PERSONAL_CLUES = [f"surprise_{column}" for column in VALUES] + ["new_address", "new_address_settled", "experience"]
CLUES = FAR_AWAY_CLUES + PERSONAL_CLUES

# %% [markdown]
# ## Two settings
# **The usual rate** of changing address is counted in February, before the first login that we judge.
#
# **How fast do we trust a person's own past?** A good $m$ predicts the next login of honest people well: the values they really use
# should not surprise us. So we take the $m$ with the lowest average surprise, summed over the five values, in the learning months.
# No thief is needed for this choice. First logins are left out, because $m$ changes nothing there.

# %%
# A person's history is all their successful logins, because a service does not know the bad ones at once
history, daily = logins, data["daily"]
february = history[history["time"] < FIRST_LEARNING_DAY].sort_values(["user", "time"])
same_person = february["user"].eq(february["user"].shift())
USUAL_RATE = float(february["ip"].ne(february["ip"].shift())[same_person].mean())

drawn_and_honest = logins["honest"] & (logins["group"] == "drawn")
examples = logins[drawn_and_honest & (logins["period"] == "learn")].sample(20_000, random_state=SEED)
examples = examples[count_before(examples, history) > 0]
total = count_before(examples, history)
known = {column: (count_before(examples, history, column), share_of_others(examples, history, daily, column)) for column in VALUES}
tried_m = pd.Series({m: sum(surprise(count, total, share, m).mean() for count, share in known.values())
                     for m in (0.1, 0.2, 0.5, 1, 2, 5, 10)}, name="average surprise of honest logins")
save(tried_m.rename_axis("m").round(3).to_frame(), "02_trust")
M = tried_m.idxmin()
print(f"chosen: m = {M}. Usual rate of changing address in February: {USUAL_RATE:.3f}")

# %% [markdown]
# *The lowest average surprise wins. A small $m$ means that people's own habits are trusted quickly.*

# %%
def clues_for(events, data):
    """The clues with the two settings chosen above."""
    return build_clues(events, data["logins"], data["daily"], M, USUAL_RATE)


data["clues"] = clues_of_logins = clues_for(logins, data)  # kept, so that they are worked out only once
logins["earlier_logins"] = clues_of_logins["earlier_logins"]
save(clues_of_logins.loc[drawn_and_honest & (logins["period"] == "learn"), CLUES].describe().T[["min", "50%", "mean", "max"]].round(2),
     "02_clue_ranges")

# %% [markdown]
# *The range of each clue for honest logins in the learning months. There are no empty or infinite values.*
#
# ## Checks
# Five made-up logins, with the answers worked out by hand ($m = 2$, usual rate 0.2). Person 1 has three earlier logins, all from Norway,
# with the addresses 1, 1 and 2. On 1 March everybody together had 7 logins from Norway and 3 from Sweden, on 2 March 10 from Norway and on 3 March 5.

# %%
same_things = {"network": 1, "browser_name": "Chrome", "system_name": "iOS", "device": "mobile"}
toy_history = pd.DataFrame({"user": 1, "time": pd.to_datetime(["2020-03-01 09:00", "2020-03-02 09:00", "2020-03-03 10:00"]),
                            "ip": [1, 1, 2], "country": "NO"} | same_things)
toy_events = pd.DataFrame({
    "user": [2, 1, 1, 1, 1],
    "time": pd.to_datetime(["2020-03-02 08:00", "2020-03-03 09:00", "2020-03-03 09:00", "2020-03-03 10:00", "2020-03-04 08:00"]),
    "ip": [9, 1, 9, 1, 9], "country": ["SE", "NO", "SE", "NO", "NO"]} | same_things)
toy_daily = pd.DataFrame([("country", "NO", "2020-03-01", 7), ("country", "SE", "2020-03-01", 3), ("country", "NO", "2020-03-02", 10),
                          ("country", "NO", "2020-03-03", 5)], columns=["column", "value", "day", "logins"])
toy_daily = pd.concat([toy_daily, *(toy_daily.assign(column=column, value=str(value)) for column, value in same_things.items())])
toy_daily = toy_daily.assign(day=pd.to_datetime(toy_daily["day"])).groupby(["column", "value", "day"], as_index=False)["logins"].sum()
toy = build_clues(toy_events, toy_history, toy_daily, m=2, usual_rate=0.2)
check("clues", "earlier logins: the first one has none, and a login at the same moment does not count", [0.0, 2.0, 2.0, 2.0, 3.0],
      toy["earlier_logins"].tolist())
check("clues", "share of everybody else: 4/12, 16/20, 4/20, 16/20, 20/24", [4 / 12, 16 / 20, 4 / 20, 16 / 20, 20 / 24],
      np.exp(-toy["rare_country"]).tolist())
check("clues", "blended share: 1/3 at the first login, then 3.6/4, 0.4/4, 3.6/4 and 4.667/5", [1 / 3, 0.9, 0.1, 0.9, 14 / 15],
      np.exp(-toy["surprise_country"]).tolist())
check("clues", "new address, settled: 0.8, 0, 1 - 1/6, 0 and 1 - 2/7", [0.8, 0.0, 5 / 6, 0.0, 5 / 7], toy["new_address_settled"].tolist())

# %% [markdown]
# 200 random real logins are worked out again in the slowest and simplest way. And if later logins are changed, no earlier clue may
# change. The notebook stops if a number differs.


# %%
def slow_clues(login):
    """The clues of one login, written out the long way."""
    mine = history[(history["user"] == login["user"]) & (history["time"] < login["time"])].sort_values("time")
    today = login["time"].normalize()
    mine_before_today = mine[mine["time"] < today]
    n = len(mine)
    changes = sum(a != b for a, b in zip(mine["ip"], mine["ip"].iloc[1:]))
    new = login["ip"] not in set(mine["ip"])
    answer = {"earlier_logins": n, "new_address": float(new), "experience": np.log(n + 1),
              "new_address_settled": new * (1 - (changes + 5 * USUAL_RATE) / (max(n - 1, 0) + 5))}
    for column in VALUES:
        rows = daily[(daily["column"] == column) & (daily["day"] < today)]
        with_value = rows.loc[rows["value"] == str(login[column]), "logins"].sum() - (mine_before_today[column] == login[column]).sum()
        share = (with_value + 1) / (rows["logins"].sum() - len(mine_before_today) + 2)
        answer[f"rare_{column}"] = -np.log(share)
        answer[f"surprise_{column}"] = -np.log(((mine[column] == login[column]).sum() + M * share) / (n + M))
    return answer


for index, login in logins.sample(200, random_state=SEED).iterrows():
    slow = slow_clues(login)
    for clue in ["earlier_logins", *CLUES]:
        assert np.isclose(slow[clue], clues_of_logins.loc[index, clue]), (index, clue)
print("the clues of 200 random logins match a slow recount")

border = pd.Timestamp("2020-06-01")
early = logins[logins["time"] < border].sample(20_000, random_state=SEED)
other_history = history.assign(country=history["country"].where(history["time"] < border, "SE"), ip=history["ip"].where(history["time"] < border, 0))
other_daily = daily.assign(logins=daily["logins"].where(daily["day"] < border, 1))
assert build_clues(early, other_history, other_daily, M, USUAL_RATE).equals(clues_of_logins.loc[early.index])
print("changing all logins from June on changes no clue before June")
assert np.isfinite(clues_of_logins[CLUES]).all(axis=None) and len(CLUES) <= 15
