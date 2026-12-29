# %% [markdown]
# # 2. Turning a login into clues
#
# A model needs numbers. "Norway" is not a number, but "83% of logins come from Norway" is. This section turns every login into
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
