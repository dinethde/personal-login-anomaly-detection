# %% [markdown]
# # 2. Turning a login into clues
# A model needs numbers. For each login I ask three questions about each of its five values (country, network, browser, system
# and device type):
#
# | Clue | Question | Formula |
# |---|---|---|
# | new | Has this person never used it? | $1$ if $c = 0$, otherwise $0$ |
# | surprise | How unusual is it for this person? | $-\ln\frac{c + 2P}{N + 2}$ |
# | rare | How unusual is it for everyone else? | $-\ln P$ |
#
# $N$ is the number of the person's **earlier** logins, $c$ is how many of them had this value, and $P$ is its share among
# everyone else. The $2P$ in "surprise" starts each person off with two pretend logins that look like everyone's. So with little
# history the clue leans on everyone, and with a long history it leans on the person (an m-estimate: Zadrozny and Elkan, 2001).
#
# One extra clue asks if the exact IP address is new for the person. Section 5 tests whether it helps.
#
# **The rule that matters most:** a person's own counts may never look into the future. The next function counts only logins from
# strictly before the one being judged, and every personal clue is made with it. The shares $P$ are counted once, over the learning months. So for a
# training login they include some later logins of other people. For the exam, everything is in the past.


# %%
from collections import Counter


def count_before(events, history, column=None):
    """For each event: how many earlier logins in `history` have the same person (and the same value in `column`)."""
    same = ["user"] if column is None else ["user", column]
    past = history[["time", *same]].sort_values("time", kind="stable")
    # this was the person's 1st, 2nd, 3rd ... login of this kind
    past["count"] = past.groupby(same).cumcount() + 1
    asked = events[["time", *same]].assign(row=np.arange(len(events))).sort_values("time", kind="stable")
    # merge_asof finds the last matching login before each event. Two logins at the same moment do not count each other
    found = pd.merge_asof(asked, past, on="time", by=same, allow_exact_matches=False)
    return found.set_index("row")["count"].sort_index().fillna(0).to_numpy()


def share_of_others(events, everyone, column):
    """P: the share of other people's logins with this value. The person's own logins are taken out first."""
    with_value = events[column].map(everyone[column].value_counts()).fillna(0).to_numpy()
    own = everyone.groupby(["user", column]).size().rename("own").reset_index()
    own_with_value = events[["user", column]].merge(
        own, how="left", on=["user", column]
    )["own"].fillna(0).to_numpy()
    own_total = events["user"].map(everyone["user"].value_counts()).fillna(0).to_numpy()
    # One pretend login with the value and one without it, so that the share is never exactly 0 or 1
    return (with_value - own_with_value + 1) / (len(everyone) - own_total + 2)


def surprise(count, total, share):
    return -np.log((count + 2 * share) / (total + 2))


def build_clues(events, history, everyone):
    """The table of clues for some logins or simulated thieves, one row for each."""
    total = count_before(events, history)
    clues = {"earlier_logins": total}
    for column in VALUES:
        count = count_before(events, history, column)
        share = share_of_others(events, everyone, column)
        clues[f"new_{column}"] = (count == 0).astype(float)
        clues[f"surprise_{column}"] = surprise(count, total, share)
        clues[f"rare_{column}"] = -np.log(share)
    clues["new_ip"] = (count_before(events, history, "ip") == 0).astype(float)
    return pd.DataFrame(clues, index=events.index)


CLUES = [f"{kind}_{column}" for column in VALUES for kind in ("new", "surprise", "rare")]

# %% [markdown]
# **What is usual for a person?** The simulated thieves of section 3 copy this, so it also looks at earlier logins only.

# %%
DEVICE = ["browser", "system", "device"]


def most_used_before(rows, columns):
    """For each login: the values this person used most in their earlier honest logins. In a tie, the one they used first."""
    answers, person, seen = [], None, Counter()
    for user, honest, *value in rows[["user", "honest", *columns]].itertuples(index=False, name=None):
        if user != person:  # the rows are sorted by person and time
            person, seen = user, Counter()
        answers.append(seen.most_common(1)[0][0] if seen else None)
        if honest:
            seen[tuple(value)] += 1
    return answers


logins["usual_country"]= [usual[0] if usual else "" for usual in most_used_before(logins, ["country"])]
logins["usual_device"] = most_used_before(logins, DEVICE)

# %% [markdown]
# **Which logins feed the clues?**
#
# * A person's *history* is all their successful logins, also those a service would not know to be bad.
# * "Everyone" is the honest logins of the training people in the learning months. The people kept aside are not in it.
#
# **Which logins are used for training?** A person's first 10 logins are history only. After that, up to 10 honest logins per
# person are picked at random, so that very busy people do not fill the training data.

# %%
history = logins[["user", "time", "ip", *VALUES]]
everyone = logins[logins["honest"] & (logins["period"] == "learn") & logins["user"].isin(training_people)]
clues_of_logins = build_clues(logins, history, everyone)
logins["earlier_logins"] = clues_of_logins["earlier_logins"]


def pick_training_logins(seed):
    """Up to 10 random honest logins for each training person, all with at least 10 logins before them."""
    allowed = logins.loc[everyone.index]
    allowed = allowed[allowed["earlier_logins"] >= HISTORY]
    return allowed.sample(frac=1, random_state=seed).groupby("user").head(PER_PERSON).sort_index()


training_logins = pick_training_logins(SEED)
print(f"{len(training_logins):,} training logins of {training_logins['user'].nunique():,} people")

# %% [markdown]
# ## Checks on real rows
# 200 random logins are worked out again in the slowest and simplest way. The notebook stops if one number differs.


# %%
def slow_clues(login):
    """The clues of one login, written out the long way."""
    mine = logins["user"] == login["user"]
    earlier = logins[mine & (logins["time"] < login["time"])]
    others = everyone[everyone["user"] != login["user"]]
    answer = {"earlier_logins": len(earlier), "new_ip": float(login["ip"] not in set(earlier["ip"]))}
    for column in VALUES:
        count = (earlier[column] == login[column]).sum()
        share = ((others[column] == login[column]).sum() + 1) / (len(others) + 2)
        answer[f"new_{column}"] = float(count == 0)
        answer[f"surprise_{column}"] = -np.log((count + 2 * share) / (len(earlier) + 2))
        answer[f"rare_{column}"] = -np.log(share)
    return answer


for index, login in logins[logins["period"] != "exam"].sample(200, random_state=SEED).iterrows():
    for clue, value in slow_clues(login).items():
        assert np.isclose(value, clues_of_logins.loc[index, clue]), (index, clue)
assert np.isfinite(clues_of_logins).all(axis=None)
assert training_logins.groupby("user").size().max() <= PER_PERSON and training_logins["honest"].all()
assert (training_logins["earlier_logins"] >= HISTORY).all()
assert set(training_logins["user"]) <= set(training_people)
print("the clues of 200 random logins match a slow recount")

# %% [markdown]
# ## What do the clues say?
# How often is each value new for the person? Learning months, at least 10 earlier logins. The marked thefts are few.

# %%
known = (logins["period"] == "learn") & (logins["earlier_logins"] >= HISTORY)
flags = [f"new_{column}" for column in [*VALUES, "ip"]]
groups = {
    "honest logins of main people": known & logins["honest"] & (logins["group"] == "main"),
    "marked thefts": known & logins["theft"],
}
save(
    pd.DataFrame(
        {f"{name} ({rows.sum():,})": clues_of_logins.loc[rows, flags].mean() for name, rows in groups.items()}
    ).round(3),
    "02_new_values",
)

# %% [markdown]
# *For honest people almost nothing is new, apart from the IP address. That one changes often, so on its own it is a weak sign.*

# %%
save(
    clues_of_logins.loc[
        training_logins.index, [*CLUES, "new_ip"]
    ].describe().T[["min", "50%", "mean", "max"]].round(2),
    "02_clue_ranges",
)

# %% [markdown]
# *The range of each clue in the training logins. There are no empty or infinite values.*
