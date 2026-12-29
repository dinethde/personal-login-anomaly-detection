# %% [markdown]
# # 2. Turning a login into clues
#
# A model needs numbers. "Norway" is not a number, but "80% of logins come from Norway" is. This section turns every login into
# clues of two kinds.
#
# * **Shared clues** ask: how rare is this for *everyone*?
# * **Personal clues** ask: how rare is this for *this user*, going by their earlier logins only?
#
# The most important rule is that a clue may **never look into the future**. The function below counts only logins strictly before
# the one being judged. Every personal clue is made with it.

# %%
DAY = 24 * 60 * 60 * 1000  # milliseconds
START = pd.Timestamp("2020-02-01")


def in_milliseconds(times):
    return ((times - START) // pd.Timedelta(milliseconds=1)).to_numpy(dtype=np.int64)


def keys(rows, column, codes, shift=0):
    """One sortable number per login, made of user, value and time. Sorting it puts a user's logins with one value in time order."""
    value = rows[column].map(codes).fillna(len(codes)).to_numpy(dtype=np.int64) if column else 0
    width = len(codes) + 1 if column else 1
    return (rows["user"].to_numpy(dtype=np.int64) * width + value) * 2**36 + in_milliseconds(rows["time"]) - shift


def count_before(events, past, column=None, days=None):
    """For each event: how many earlier logins in `past` had the same user (and the same value in `column`).

    With `days`, only the logins of the last so many days count.
    """
    codes = {value: number for number, value in enumerate(past[column].unique())} if column else {}
    sorted_past = np.sort(keys(past, column, codes))
    before = np.searchsorted(sorted_past, keys(events, column, codes), side="left")
    if days is None:  # everything since this user (and value) first appears
        first = keys(events.assign(time=START), column, codes)
    else:
        first = np.maximum(keys(events, column, codes, shift=int(days * DAY)), keys(events.assign(time=START), column, codes))
    return before - np.searchsorted(sorted_past, first, side="left")


# %% [markdown]
# **A small test with made-up logins**, where the right answers are easy to see. User 1 logs in from Norway, Norway and Sweden.

# %%
toy = pd.DataFrame({
    "user": [1, 1, 1, 2],
    "time": pd.to_datetime(["2020-03-01 10:00", "2020-03-01 20:00", "2020-03-05 10:00", "2020-03-02 10:00"]),
    "country": ["NO", "NO", "SE", "NO"],
})
assert count_before(toy, toy).tolist() == [0, 1, 2, 0]  # the first login has no past; user 2 is not mixed in
assert count_before(toy, toy, "country").tolist() == [0, 1, 0, 0]  # Sweden is new for user 1
assert count_before(toy, toy, days=1).tolist() == [0, 1, 0, 0]  # on 5 March nothing happened in the last 24 hours
assert count_before(toy, toy.iloc[:1]).tolist() == [0, 1, 1, 0]  # a login that is not in the past is not counted
print("counting works on the made-up logins")

# %% [markdown]
# ## How common is a value for everyone?
# The share comes from the normal training logins of the random users. Every value gets one extra pretend login, so that a value
# nobody has used before has a tiny share instead of zero.

# %%
everyone = logins[logins["part"] != ""]
SHARES = {}
for column in VALUES:
    seen = everyone[column].value_counts()
    SHARES[column] = ((seen + 1) / (len(everyone) + len(seen) + 1), 1 / (len(everyone) + len(seen) + 1))


def share_for_everyone(events, column):
    shares, never_seen = SHARES[column]
    return events[column].map(shares).fillna(never_seen).to_numpy(dtype=float)


for column in VALUES:
    assert abs(SHARES[column][0].sum() + SHARES[column][1] - 1) < 1e-9  # all shares together make 100%
save_table(pd.concat({c: SHARES[c][0].head(3).round(3).rename("share") for c in VALUES}, names=["clue", "value"]).to_frame(), "02_common_values")

# %% [markdown]
# ## How common is it for this user?
# With only a few logins, a user's own share jumps around. So each user starts from the share for everyone and moves towards their
# own habits as they log in more:
#
# $$\text{user share} = \frac{c + m \cdot P}{N + m} \qquad\qquad \text{personal ratio} = \ln\frac{P}{\text{user share}}$$
#
# Here $N$ is the number of earlier logins, $c$ is how many of them had this value, and $P$ is the share for everyone. This is
# known as an m-estimate (Zadrozny and Elkan, 2001). I set $m = 2$ before seeing any result: it is my own choice, tested later.
#
# * **Below 0:** usual for this user. **Above 0:** less usual for this user than for everyone.
# * **No earlier logins:** the ratio is exactly 0, "can't tell". It does not call a new user's every move strange.

# %%
SHARED_CLUES = [f"surprise_{c}" for c in VALUES] + ["hour_sin", "hour_cos", "weekday_sin", "weekday_cos"]
PERSONAL_CLUES = [f"ratio_{c}" for c in VALUES] + [f"new_{c}" for c in VALUES] + ["past_length", "burst"]
past_logins_all = logins[["user", "time", *VALUES]]  # every successful login; no labels are used
first_login = logins.groupby("user")["time"].min()


def blend_ratio(share, count, total, m):
    """ln(P / user share). Positive means less usual here than for everyone."""
    return np.log(share * (total + m) / (count + m * share))


def round_the_clock(part_of_circle):
    angle = 2 * np.pi * part_of_circle
    return np.sin(angle), np.cos(angle)


def build_clues(events, m=None):
    """All shared and personal clues for a table of logins or attacks."""
    m = SETTINGS["m"] if m is None else m
    clues = pd.DataFrame(index=events.index)
    time = events["time"].dt
    clues["hour_sin"], clues["hour_cos"] = round_the_clock((time.hour + time.minute / 60) / 24)
    clues["weekday_sin"], clues["weekday_cos"] = round_the_clock(time.day_of_week / 7)

    total = count_before(events, past_logins_all)
    for column in VALUES:
        share = share_for_everyone(events, column)
        count = count_before(events, past_logins_all, column)
        clues[f"surprise_{column}"] = -np.log(share)
        clues[f"ratio_{column}"] = blend_ratio(share, count, total, m)
        clues[f"new_{column}"] = ((count == 0) & (total > 0)).astype(float)

    days_known = (events["time"] - events["user"].map(first_login)).dt.total_seconds().to_numpy() / 86_400
    usual_per_day = total / np.maximum(days_known, 1)  # under one day counts as one day
    today = count_before(events, past_logins_all, days=1)
    clues["burst"] = np.where(total > 0, np.log((today + 1) / (usual_per_day + 1)), 0.0)
    clues["past_length"] = np.log1p(total)
    clues["past_logins"] = total
    return clues[SHARED_CLUES + PERSONAL_CLUES + ["past_logins"]]


# %% [markdown]
# ## Checks on the clues
# First the formula on easy numbers, then the clues of real training logins against a slow and simple recount.

# %%
assert np.isclose(np.exp(blend_ratio(0.4, 0, 18, 2)), 10)  # never used, common value
assert np.isclose(np.exp(blend_ratio(0.01, 0, 18, 2)), 10)  # never used, rare value: just as new
assert np.isclose(blend_ratio(0.4, 0, 0, 2), 0)  # no past: can't tell
assert blend_ratio(0.4, 17, 18, 2) < 0  # the usual value

training = logins[logins["part"] != ""]
clues_training = build_clues(training)
assert np.isfinite(clues_training.to_numpy()).all()
no_past = clues_training["past_logins"] == 0
assert (clues_training.loc[no_past, PERSONAL_CLUES] == 0).all(axis=None)


def slow_recount(login, m):
    """The same personal clues for one login, written out the long way."""
    earlier = logins[(logins["user"] == login["user"]) & (logins["time"] < login["time"])]
    answer = {"past_logins": len(earlier)}
    for column in VALUES:
        share = share_for_everyone(login.to_frame().T, column)[0]
        count = sum(value == login[column] for value in earlier[column])
        answer[f"ratio_{column}"] = np.log(share / ((count + m * share) / (len(earlier) + m)))
        answer[f"new_{column}"] = float(count == 0 and len(earlier) > 0)
    return answer


for index, login in training.sample(200, random_state=SETTINGS["seed"]).iterrows():
    for name, value in slow_recount(login, SETTINGS["m"]).items():
        assert np.isclose(value, clues_training.loc[index, name]), (index, name)
print("the clues of 200 random logins match a slow recount")

# %% [markdown]
# **Do the personal clues say anything?** The table shows how often each value is new for the user, for normal training logins and
# for the marked takeovers of the training months. Both rows leave out logins without a past, where nothing can be new.

# %%
takeovers_training = logins[logins["takeover"] & (logins["period"] == "train")]
clues_takeovers = build_clues(takeovers_training)
flags = [f"new_{c}" for c in VALUES]
with_past = {"normal logins": clues_training[~no_past], "marked takeovers": clues_takeovers[clues_takeovers["past_logins"] > 0]}
new_values = pd.DataFrame({name: table[flags].mean() for name, table in with_past.items()}).T.round(3)
new_values.insert(0, "logins", [len(table) for table in with_past.values()])
save_table(new_values, "02_new_values")
