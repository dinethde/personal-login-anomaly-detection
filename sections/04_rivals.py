# %% [markdown]
# # 4. The scoring, and two simple rivals
#
# ## How methods are compared
# A method that raises an alarm for everybody catches every thief and annoys every customer. So each method gets the same
# allowance: **exactly 1% of the honest logins may raise an alarm.** Then I ask what share of the thieves is above that line. An
# allowance of 5% is shown as a second view.
#
# Some methods give the same score to many logins. If the alarm line falls inside such a tie, only part of the tied honest logins
# fits in the allowance. Then the same part of the tied thieves counts as caught.


# %%
def alarm_line(honest_scores, allowance):
    """The lowest score at which no more than the allowed share of honest logins is above the line."""
    ordered = np.sort(honest_scores)
    return ordered[int(np.ceil((1 - allowance) * len(ordered) - 1e-9)) - 1]


def catch_rate(honest_scores, thief_scores, allowance):
    """Share of thieves caught when exactly the allowed share of honest logins raises an alarm. Ties are shared out."""
    honest, thieves = np.asarray(honest_scores), np.asarray(thief_scores)
    line = alarm_line(honest, allowance)
    part_of_tie = (allowance - np.mean(honest > line)) / np.mean(honest == line)
    return np.mean(thieves > line) + part_of_tie * np.mean(thieves == line)


# %% [markdown]
# ## Two rivals that do not learn
# A trained model is only worth its trouble if it beats something simpler.
#
# **The network score** is one clue alone: how unusual is this network for this person? There are two forms. The old one is from
# version 1 of this project and compares the person with everyone: surprise minus rare. The new one is the "surprise" clue itself. **The
# better of the two is the rival to beat**, chosen on the people kept aside.
#
# **The points checklist** works like a security rule written by hand. I fixed the points before seeing any result.

# %%
POINTS = {"new_country": 3, "new_network": 2, "new_browser": 1, "new_system": 1, "new_device": 1}


def simple_scores(clues):
    return {"network score, old": clues["surprise_network"] - clues["rare_network"],
            "network score, new": clues["surprise_network"],
            "checklist": sum(points * clues[clue] for clue, points in POINTS.items())}


# %% [markdown]
# ## The people kept aside
# All choices in this notebook are made on the 20% of main people who never train a model, in the learning months only.

# %%
aside_logins = judged_logins("learn", OPEN_EXAM)
aside_logins = aside_logins[aside_logins["user"].isin(aside_people) & (aside_logins["earlier_logins"] >= HISTORY)]
aside = {"honest": aside_logins} | {
    kind: make_thieves(kind, aside_logins, 5_000, SEED)
    for kind in TRAINING_KINDS
}
aside_clues = {name: build_clues(rows, history, everyone) for name, rows in aside.items()}


def catches_on_aside(score, allowance=0.01):
    """Catch rate for each kind of thief on the people kept aside. `score` turns clues into scores."""
    honest = score(aside_clues["honest"])
    return {
        f"{kind} (simulated)": catch_rate(honest, score(aside_clues[kind]), allowance)
        for kind in aside_clues if kind != "honest"
    }


SIMPLE = list(simple_scores(aside_clues["honest"]))
choice = pd.DataFrame(
    {name: catches_on_aside(lambda clues: simple_scores(clues)[name]) for name in SIMPLE}
).T.rename_axis("caught at 1% false alarms")
save(choice.round(3), "04_rivals")
RIVAL = choice.loc[SIMPLE[:2], "copycat (simulated)"].idxmax()
print(f"the rival to beat: {RIVAL}")

# %% [markdown]
# *Learning months, people kept aside. The checklist catches no copycat at all: a copycat gets at
# most 2 points, for its network, and more than 1% of the honest logins get 3 points or more.*

# %%
assert (simple_scores(aside_clues["honest"])["checklist"] >= 3).mean() > 0.01
assert simple_scores(aside_clues["copycat"])["checklist"].max() <= 2
halves = np.random.default_rng(SEED).permutation(len(aside_logins)) % 2 == 0
for name in SIMPLE:
    scores = simple_scores(aside_clues["honest"])[name]
    assert not np.isnan(scores).any()
    # "thieves" that are honest logins: about 1%
    assert abs(catch_rate(scores[halves], scores[~halves], 0.01) - 0.01) < 0.005
