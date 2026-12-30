# %% [markdown]
# # 3. Simulated thieves
# The data marks 141 real thefts, too few to train on. So I build **simulated** thieves, an idea used by Freeman et al. (2016) and
# Wiefling et al. (2022). All of them know the password. They differ in what else they copy:
#
# | Simulated thief | Copies | Where the values come from | Used for |
# |---|---|---|---|
# | far-away | nothing | a failed login from a known attack address outside Norway. First a network is drawn, each with the same chance, then a row in it | training and tests |
# | same country | the country | network and address of such a row in Norway, and the device of a random honest login | training and tests |
# | copycat | also the device | the same, but with the victim's own most used browser, system and device | training and tests |
# | **home network** | hides behind a home line | network and address of another honest person in Norway, on a network that is new for the victim and has no confirmed theft. Device as the copycat | **hidden**, tests only |
# | **slow and patient** | comes back again and again | at least three logins over one to two weeks. Network, device and the breaks between the logins are borrowed from another honest person in Norway | **hidden**, tests only |
#
# * **Hidden** kinds never train a model and never choose a setting. They show how the model reacts to a thief it was not built for.
#   Version 2 of this project already tested a home-network thief. Only slow and patient is new.
# * **No give-aways.** Each thief takes the place of a real honest login: same person, same moment. For the slow
#   thief this holds for his first login. So the hour and the length of the history cannot tell them apart.
# * All kinds but the far-away one only visit people from Norway. A victim without earlier logins has nothing to copy, so the last three
#   kinds need at least one.

# %%
from collections import Counter

TRAINING_KINDS = ["far-away", "same country", "copycat"]
HIDDEN_KINDS = ["home network", "slow and patient"]
PATIENCE = pd.Timedelta(days=14)  # a slow thief comes back over 7 to 14 days
FEW_AND_MANY = {"0": (0, 0), "1 to 9": (1, 9), "10 or more": (10, np.inf)}  # earlier logins


def most_used_before(rows, history, columns):
    """For each login: the values this person used most before it. In a tie, the one they used first. None at a first login."""
    asked = rows.assign(is_asked=True, row=np.arange(len(rows)))
    past = history[history["user"].isin(rows["user"].unique())].assign(is_asked=False, row=-1)
    both = pd.concat([asked, past])[["user", "time", "is_asked", "row", *columns]]
    both = both.sort_values(["user", "time", "is_asked"], ascending=[True, True, False], kind="stable")  # asked first: strictly earlier only
    answers, person, seen = [None] * len(rows), None, Counter()
    for user, _, is_asked, row, *value in both.itertuples(index=False, name=None):
        if user != person:
            person, seen = user, Counter()
        if is_asked:
            answers[row] = seen.most_common(1)[0][0] if seen else None
        else:
            seen[tuple(value)] += 1
    return answers


def possible_victims(kind, honest_logins, history):
    """The honest logins that this kind of thief can replace."""
    if kind == "far-away":
        return honest_logins
    usual = pd.Series(most_used_before(honest_logins, history, ["country"]), index=honest_logins.index).str[0]
    if kind == "same country":  # at a first login, the login itself says where the person lives
        usual = usual.fillna(honest_logins["country"])
    if kind == "slow and patient":  # his last login must still lie in the period
        usual = usual[honest_logins["time"] < honest_logins["time"].max() - PATIENCE]
    return honest_logins.loc[usual.index[usual == HOME]]


def draw_home_rows(thieves, honest_logins, history, rng):
    """For each thief, a random honest login in Norway, on a network that is new for the victim and has no confirmed theft."""
    robbed = history[history["theft"]].groupby("network")["time"].min() + GAP
    pool = honest_logins[honest_logins["country"] == HOME]
    rows = pool.sample(len(thieves), replace=True, random_state=rng).reset_index(drop=True)
    while True:
        tried = thieves.assign(network=rows["network"].to_numpy())
        bad = (count_before(tried, history, "network") > 0) | (tried["network"].map(robbed) <= tried["time"]).to_numpy()
        if not bad.any():
            return rows
        rows.loc[bad] = pool.sample(bad.sum(), replace=True, random_state=rng).set_axis(rows.index[bad])


def make_thieves(kind, honest_logins, data, count, seed):
    """Up to `count` simulated thieves of one kind, each in the place of a random one of the honest logins."""
    rng = np.random.default_rng([seed, (TRAINING_KINDS + HIDDEN_KINDS).index(kind)])
    history, attack = data["logins"], data["attack_rows"]
    if kind == "slow and patient":
        return make_slow_thieves(honest_logins, history, count, rng)
    pool = possible_victims(kind, honest_logins, history)
    victims = pool.sample(min(count, len(pool)), random_state=rng)
    thieves = victims[["time", "user"]].reset_index(drop=True)

    if kind == "home network":
        rows = draw_home_rows(thieves, honest_logins, history, rng)
    else:
        attack = attack[attack["time"].between(honest_logins["time"].min(), honest_logins["time"].max())]
        attack = attack[(attack["country"] == HOME) == (kind != "far-away")]
        weights = 1 / attack.groupby("network")["network"].transform("size") if kind == "far-away" else None
        rows = attack.sample(len(thieves), replace=True, weights=weights, random_state=rng)
    for column in ["ip", *VALUES]:
        thieves[column] = rows[column].to_numpy()

    if kind == "same country":
        thieves[DEVICE] = honest_logins[DEVICE].sample(len(thieves), replace=True, random_state=rng).to_numpy()
    elif kind != "far-away":
        thieves[DEVICE] = most_used_before(thieves, history, DEVICE)
    return thieves


def patient_run(logins):
    """The first logins of one person on one network that lie at least a day apart: at least three, over one to two weeks."""
    run = [logins.index[0]]
    for index, moment in logins["time"].items():
        since_start = moment - logins["time"].iloc[0]
        if since_start > PATIENCE:
            return []
        if moment - logins["time"][run[-1]] >= pd.Timedelta(days=1):
            run.append(index)
            if len(run) >= 3 and since_start >= PATIENCE / 2:
                return run
    return []


def make_slow_thieves(honest_logins, history, count, rng):
    """Thieves with several logins each. `thief` numbers them. The first login replaces an honest one, like all other kinds."""
    at_home = honest_logins[honest_logins["country"] == HOME]
    frequent = at_home.groupby(["user", "network"])["user"].transform("size") >= 3
    groups = at_home[frequent].groupby(["user", "network"])
    runs = [run for _, rows in groups if (run := patient_run(rows.iloc[rng.integers(len(rows) - 2):]))]
    pool = possible_victims("slow and patient", honest_logins, history)
    victims = pool.sample(min(count, len(pool)), random_state=rng)
    thieves = []
    for number, (victim, start) in enumerate(zip(victims["user"], victims["time"])):
        while (lender := honest_logins.loc[runs[rng.integers(len(runs))]])["user"].iloc[0] == victim:
            pass  # nobody lends to themselves
        thief = lender[["time", "ip", *VALUES]].assign(user=victim, thief=number)
        thief["time"] += start - thief["time"].iloc[0]  # the real breaks between the logins stay
        thief[DEVICE] = thief[DEVICE].iloc[[0] * len(thief)].to_numpy()  # the same device each time
        thieves.append(thief)
    return pd.concat(thieves, ignore_index=True)


def thief_clues(thieves, data, clues_for=clues_for):
    """The clues of simulated thieves. If a slow thief was not stopped, his logins become part of the victim's history."""
    if "thief" not in thieves:
        return clues_for(thieves, data)
    # Each slow thief gets a copy of his victim's history, so that two thieves never meet in one account
    copies = thieves[["user", "thief"]].drop_duplicates().merge(data["logins"][["user", "time", "ip", *VALUES]], on="user")
    both = pd.concat([copies.assign(simulated=False), thieves.assign(simulated=True)], ignore_index=True)
    return clues_for(thieves.assign(user=thieves["thief"]), data | {"logins": both.assign(user=both["thief"])})


with_thief = pd.concat([toy_history.assign(simulated=False), toy_events.iloc[[0]].assign(country="NO", simulated=True)])
toy = build_clues(toy_events.iloc[[0]].assign(country="NO", time=pd.Timestamp("2020-03-03 09:00")), with_thief, toy_daily, m=2, usual_rate=0.2)
check("thieves", "a thief's own earlier login counts as his past, but is not taken out of everybody's: 1 and 18/22", [1.0, 18 / 22],
      [toy["earlier_logins"].iloc[0], np.exp(-toy["rare_country"].iloc[0])])

# %% [markdown]
# ## What do they look like?
# Up to 5,000 thieves of each kind, in the place of honest logins of the learning months.

# %%
learning_logins = logins[drawn_and_honest & (logins["period"] == "learn")]


def experience_group(earlier_logins):
    """Which of the three groups: 0, 1 to 9, or 10 or more earlier logins."""
    return pd.cut(earlier_logins, [-1, 0, 9, np.inf], labels=list(FEW_AND_MANY)).astype(str)


examples = {kind: make_thieves(kind, learning_logins, data, 5_000, SEED) for kind in TRAINING_KINDS}
hidden_examples = {kind: make_thieves(kind, learning_logins, data, 5_000, SEED) for kind in HIDDEN_KINDS}  # never given to a model
looks = {}
for kind, thieves in (examples | hidden_examples).items():
    if "thief" in thieves:
        thieves = thieves.groupby("thief").head(1)
    clues = thief_clues(thieves, data)
    assert np.isfinite(clues[CLUES]).all(axis=None)
    looks[f"{kind} (simulated)"] = {
        "thieves": len(thieves), **{f"victims with {name} earlier": int(n) for name, n in
                                    experience_group(clues["earlier_logins"]).value_counts().reindex(list(FEW_AND_MANY), fill_value=0).items()},
        "networks": thieves["network"].nunique(), "average hour": round(thieves["time"].dt.hour.mean(), 1),
        "nothing new but the address": round(
            np.mean([count_before(thieves, history, column) > 0 for column in VALUES], axis=0).astype(int).mean(), 3)}
save(pd.DataFrame.from_dict(looks, orient="index"), "03_thieves")
slow = hidden_examples["slow and patient"].groupby("thief")["time"]
print(f"slow thieves: {slow.size().min()} to {slow.size().max()} logins each, over {(slow.max() - slow.min()).min().days} days or more")

# %% [markdown]
# *Victims also have few or no earlier logins, as in real life. The copycats with "nothing new but the address" use a network that
# the victim already used. Those are the hardest.*
#
# ## Can a model see that they are simulated?
# A *give-away* is a trace of how we built the thief. To look for one, a small model tries to tell simulated from honest logins by things that
# a thief should not change: hour, weekday, month and the number of earlier logins (the test of Lopez-Paz and Oquab, 2017).
# Half of the people train it, the other half test it. 0.5 is guessing. **Fixed before looking: at most 0.55, with up to 5,000 rows of each side.**

# %%
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score


def things_a_thief_should_not_change(rows):
    moment = rows["time"].dt
    return np.column_stack([moment.hour, moment.day_of_week, moment.month, count_before(rows, history)])


give_aways = {}
for kind, thieves in (examples | hidden_examples).items():
    if "thief" in thieves:
        thieves = thieves.groupby("thief").head(1)
    honest = possible_victims(kind, learning_logins, history)
    if kind in ("copycat", "home network", "slow and patient"):
        assert (count_before(honest, history) > 0).all()
    honest = honest.sample(len(thieves), random_state=SEED + 1)
    rows = pd.concat([honest, thieves], ignore_index=True)
    is_thief, trains = np.arange(len(rows)) >= len(honest), (rows["user"] % 2 == 0).to_numpy()
    things = things_a_thief_should_not_change(rows)
    model = HistGradientBoostingClassifier(max_depth=3, max_iter=50, random_state=SEED).fit(things[trains], is_thief[trains])
    give_aways[f"{kind} (simulated)"] = {"rows of each side": len(honest),
                                         "score": roc_auc_score(is_thief[~trains], model.predict_proba(things[~trains])[:, 1])}
give_aways = pd.DataFrame(give_aways).T.astype({"rows of each side": int}).round(3)
save(give_aways, "03_give_aways")

# %% [markdown]
# *0.5 means that the model can only guess.*

# %%
for kind, thieves in examples.items():
    assert thieves.equals(make_thieves(kind, learning_logins, data, 5_000, SEED))  # the same seed gives the same thieves
    assert not thieves.equals(make_thieves(kind, learning_logins, data, 5_000, SEED + 1))
assert (hidden_examples["home network"]["country"] == HOME).all()
assert (count_before(hidden_examples["home network"], history, "network") == 0).all()
assert (slow.size() >= 3).all() and ((slow.max() - slow.min()) >= pd.Timedelta(days=7)).all()
