# %% [markdown]
# # 7. Three specialists, one decision
# The three scores mean different things, so they first need **one shared scale**: which share of earlier honest logins had a lower
# score? 0.99 then means the same for all three: stranger than 99% of honest logins.
#
# The final score is the **highest** of the three. There is an alarm if it is above one line, and the line lets at most 1% of all
# honest logins get an alarm. So the three share the 1%, and it is enough if any of them is very sure. An average would let two specialists who see
# nothing cancel the one who does.
#
# Scale and line come from the month before the test. No login of that month was used to train a specialist.

# %%
SPECIALISTS = ["far-away", "risky network", "careful"]
LIMIT = 0.01  # share of all honest logins that may be stopped
CEILING = 0.03  # our own choice: no more than this for people with 0, or with 1 to 9 earlier logins


def three_scores(model, clues, data):
    return pd.DataFrame({"far-away": far_away_score(clues), "risky network": network_score(clues, data), "careful": careful_score(model, clues)},
                        index=clues.index)


def on_one_scale(scores, honest_scores):
    """For each score: the share of earlier honest logins with a lower one."""
    return pd.DataFrame({name: np.searchsorted(np.sort(honest_scores[name]), scores[name], side="left") / len(honest_scores)
                         for name in scores}, index=scores.index)


def train_system(data, test_start, seed):
    """Everything that is learned before the first day of the test: the third specialist, the scale and the line."""
    logins, period = data["logins"], period_of(data["logins"]["time"], test_start)
    honest = logins["honest"] & (logins["group"] == "drawn")
    learning = logins[honest & (period == "learn") & ~logins["user"].isin(aside_people)]
    limit = logins[honest & (period == "limit")]
    assert not set(learning.index) & set(limit.index) and learning["time"].max() < limit["time"].min() < pd.Timestamp(test_start)
    model = METHODS[CAREFUL][0](training_table(learning, data, seed), CHOSEN[CAREFUL])
    limit_clues = data["clues"].loc[limit.index]
    return only({"model": model, "limit_clues": limit_clues, "limit_scores": three_scores(model, limit_clues, data)}, SPECIALISTS)


def only(system, names):
    """The same system with only these specialists. They get the whole 1%, so the line is drawn again."""
    scores = system["limit_scores"][list(names)]
    return system | {"limit_scores": scores, "line": alarm_line(on_one_scale(scores, scores).max(axis=1), LIMIT)}


def judge(system, clues, data):
    """The scores on one scale, the highest of them, and the decision."""
    scaled = on_one_scale(three_scores(system["model"], clues, data)[list(system["limit_scores"])], system["limit_scores"])
    return scaled.assign(final=scaled.max(axis=1), alarm=scaled.max(axis=1) > system["line"])


system = train_system(data, PRACTICE_START, SEED)
print(f"the line: an alarm above {system['line']:.4f}")

# %% [markdown]
# ## New people
# People with few earlier logins look strange more often. We allow at most 3% false alarms for people with 0, and with 1 to 9, earlier
# logins. This number is our own choice, not from a paper.

# %%
def by_experience_group(alarm, earlier_logins):
    """Honest logins stopped, for all and by the number of earlier logins."""
    groups = experience_group(earlier_logins)
    parts = {"all": alarm} | {name: alarm[groups == name] for name in FEW_AND_MANY}
    return {name: f"{part.mean():.2%} ({part.sum()} of {len(part)})" for name, part in parts.items()}


limit_alarm = judge(system, system["limit_clues"], data)["alarm"]
practice_alarm = judge(system, practice_honest, data)["alarm"]
save(pd.DataFrame({"month that sets the line": by_experience_group(limit_alarm, system["limit_clues"]["earlier_logins"]),
                   "practice months": by_experience_group(practice_alarm, practice_honest["earlier_logins"])}).rename_axis("earlier logins"),
     "07_new_people")
assert limit_alarm.mean() <= LIMIT
limit_by_group = limit_alarm.groupby(experience_group(system["limit_clues"]["earlier_logins"])).mean()
print("the ceiling for new people holds:", bool((limit_by_group[["0", "1 to 9"]] <= CEILING).all()))

# %% [markdown]
# *Honest logins stopped. The practice months were not used for the line.*
#
# ## First look: is the team better than each specialist alone?
# Each specialist alone may use the whole 1%. Lines from August, tested on September to November.

# %%
def result_row(alarm_of, honest_clues, thieves):
    """One row of a result table. `alarm_of` turns clues into alarms."""
    return {"honest stopped": f"{alarm_of(honest_clues).mean():.2%}"} | {
        kind: x_of_y(alarm_of(clues)) if kind == "marked thefts" else round(float(alarm_of(clues).mean()), 3) for kind, clues in thieves.items()}


teams = {"all three": SPECIALISTS} | {f"only {name}": [name] for name in SPECIALISTS}
save(pd.DataFrame.from_dict({name: result_row(lambda clues: judge(only(system, members), clues, data)["alarm"], practice_honest, practice)
                             for name, members in teams.items()}, orient="index"), "07_alone")

# %% [markdown]
# *Marked thefts as "x of y", simulated thieves as a share. The three together catch the most marked thefts.*
#
# How much is caught if more or fewer false alarms are allowed? For this chart each line is drawn on the practice months themselves.

# %%
allowed = np.linspace(0.001, 0.03, 30)
figure, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for (name, members), style in zip(teams.items(), ("-", "--", ":", "-.")):
    final = {kind: judge(only(system, members), clues, data)["final"] for kind, clues in ({"honest": practice_honest} | practice).items()}
    lines = [alarm_line(final["honest"], share) for share in allowed]
    axes[0].plot(allowed, [(final["marked thefts"] > line).mean() for line in lines], style, label=name)
    axes[1].plot(allowed, [np.mean([(final[kind] > line).mean() for kind in SIMULATED]) for line in lines], style, label=name)
for axis, title in zip(axes, ("38 marked thefts", "simulated thieves, average of three kinds")):
    axis.axvline(LIMIT, color="grey", linestyle=":")
    axis.set(title=title, xlabel="honest logins stopped", ylim=(0, 1))
    axis.xaxis.set_major_formatter(plt.matplotlib.ticker.PercentFormatter(1, decimals=1))
axes[0].set_ylabel("share caught")
axes[0].legend(fontsize=8)
save(figure, "07_trade_off")

# %% [markdown]
# *Practice months. The dotted line is the limit of 1%. The best team depends on the kind of thief.*
#
# ## One login, from the raw row to the decision
# A marked theft, a simulated copycat that only the careful specialist stops, and an honest login of the practice months. The reason is given in
# words, so that a person at the help desk can use it.

# %%
WORDS = {"rare_country": "a country that few people use", "rare_network": "a network that few people use",
         "surprise_country": "an unusual country for this person", "surprise_network": "an unusual network for this person",
         "surprise_browser_name": "an unusual browser for this person", "surprise_system_name": "an unusual system for this person",
         "surprise_device": "an unusual kind of device for this person", "new_address": "a new address",
         "new_address_settled": "a new address, although this person rarely changes it"}


def reasons(system, clues, decision):
    """Why there was an alarm, in words. `clues` and `decision` are one row each."""
    found = []
    if decision["far-away"] > system["line"]:
        found.append("country and network are rare for everybody")
    if decision["risky network"] > system["line"]:
        found.append("earlier thefts on this network")
    if decision["careful"] > system["line"]:
        scale, regression = system["model"]
        stranger = pd.Series((clues[CLUES].to_numpy(float) - scale.mean_) / scale.scale_, index=CLUES)
        points = (stranger * regression.coef_[0])[stranger > 0].drop("experience", errors="ignore")  # only name what is really unusual
        found += [WORDS[clue] for clue in points[points > 0].nlargest(2).index]
    return ", ".join(found) or "nothing special"


def follow(system, one_row, data):
    """One login, a table with one row: its values, its clues, the three scores on one scale, and the decision."""
    clues, login = clues_for(one_row, data), one_row.iloc[0]
    decision = judge(system, clues, data).iloc[0]
    return {**login[["time", "country", "network", "browser", "system", "device"]], "earlier logins": int(clues["earlier_logins"].iloc[0]),
            **clues[CLUES].iloc[0].astype(float).round(2), **decision[[*SPECIALISTS, "final"]].astype(float).round(4),
            "decision": "ask for a second proof" if decision["alarm"] else "allow", "reason": reasons(system, clues.iloc[0], decision)}


shown_theft = practice_thefts[practice_thefts["earlier_logins"] > 0].head(1)
shown_honest = practice_logins[(practice_logins["earlier_logins"] > 0) & ~practice_alarm].head(1)
copycats = make_thieves("copycat", practice_logins, data, 5_000, SEED + 1)  # the same thieves as in `practice`
judged = judge(system, practice["copycat (simulated)"], data)
only_careful = (judged["careful"] > system["line"]) & (judged[["far-away", "risky network"]] <= system["line"]).all(axis=1)
shown_copycat = copycats.assign(browser=copycats["browser_name"], system=copycats["system_name"])[only_careful].head(1)
save(pd.DataFrame({"a marked theft": follow(system, shown_theft, data), "a copycat (simulated)": follow(system, shown_copycat, data),
                   "an honest login": follow(system, shown_honest, data)}), "07_one_login")

# %% [markdown]
# *The last four scores are shares of honest logins with a lower score: 0.99 means stranger than 99 of 100. An alarm needs a final score above the line.*
#
# ## Checks

# %%
toy_scale = pd.DataFrame({"far-away": [1.0, 2.0, 3.0, 4.0], "risky network": [0.0, 0.0, 0.0, 0.1]})
toy_scaled = on_one_scale(pd.DataFrame({"far-away": [3.5, 1.0], "risky network": [0.0, 0.2]}), toy_scale)
check("joining", "far-away score 3.5 beats 3 of 4 earlier ones, 1.0 beats none", [0.75, 0.0], toy_scaled["far-away"].tolist())
check("joining", "network score 0 beats none, 0.2 beats all 4", [0.0, 1.0], toy_scaled["risky network"].tolist())
theft_clues = clues_of_logins.loc[shown_theft.index]
lower = 0  # the marked theft again, counted one by one: how many honest logins of the limit month are less far away?
far_away_of_theft = theft_clues["rare_country"].iloc[0] + theft_clues["rare_network"].iloc[0]
for rare_country, rare_network in system["limit_clues"][["rare_country", "rare_network"]].itertuples(index=False):
    lower += rare_country + rare_network < far_away_of_theft
check("joining", "the marked theft above, far-away score counted one by one", lower / len(system["limit_clues"]),
      float(judge(system, theft_clues, data)["far-away"].iloc[0]))
