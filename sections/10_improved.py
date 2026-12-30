# %% [markdown]
# # 10. Can it be improved?
# The final test showed two weak spots: honest people in small countries are stopped far too often, and the far-away specialist uses up a
# part of the shared 1% without catching much that the others miss. Two simple ideas compete with the first version:
#
# | | What changes | Why |
# |---|---|---|
# | **Idea 1** | the far-away specialist judges only **first logins**, compared with other first logins | from the second login on, the careful specialist knows what is normal for this person |
# | **Idea 2** | the three warnings are **added up**, instead of taking only the highest | two specialists who are both a little worried can raise an alarm together |
#
# For idea 2, a specialist's warning is $-\ln(1 - \text{score})$, with the score on the shared scale. It grows fast when the score comes close to 1. This is the "how rare?" formula of the clues: a login stranger
# than 99% of honest logins gives $-\ln 0.01 = 4.6$, a normal one almost 0.
#
# The clues, the specialists and their training stay the same. **Fixed before building** (`docs/decisions.md`): an idea is kept only if, in
# the practice months, it (1) stops at most 1.05% of honest logins, (2) misses no more marked thefts, (3) catches more simulated thieves on
# average, and (4) stops fewer honest logins in small countries. If both do, the one with fewer false alarms in small countries wins.


# %%
def highest(system, clues, data):
    """The first version: the loudest specialist decides."""
    return judge(system, clues, data)["final"]


def far_away_only_at_first(system, clues, data):
    """Idea 1."""
    scaled = judge(system, clues, data)[SPECIALISTS]
    of_first = system["limit_scores"][system["limit_clues"]["earlier_logins"] == 0]
    at_first = on_one_scale(three_scores(system["model"], clues, data), of_first)["far-away"]
    return scaled.assign(**{"far-away": at_first.where(clues["earlier_logins"] == 0, 0)}).max(axis=1)


def warning(scaled, honest_count):
    """High when few honest logins score higher. One pretend honest login is added, so that it is never ln 0."""
    return -np.log(1 - scaled + 1 / honest_count)


def added_up(system, clues, data):
    """Idea 2."""
    return warning(judge(system, clues, data)[SPECIALISTS], len(system["limit_scores"])).sum(axis=1)


IDEAS = {"first version": highest, "idea 1: far-away only at first login": far_away_only_at_first, "idea 2: warnings added up": added_up}


def idea_methods(data, start, seed):
    """The first version and both ideas, each with its own line at 1% on the month before. Beside them version 2's best method."""
    system = train_system(data, start, seed)
    lines = {name: alarm_line(final(system, system["limit_clues"], data), LIMIT) for name, final in IDEAS.items()}
    methods = {name: lambda clues, old, final=final, line=lines[name]: final(system, clues, data) > line for name, final in IDEAS.items()}
    return methods | {RIVAL: train_rivals(data, start, seed)[RIVAL]}


check("improving", "warnings of scores 0.99 and 0 with 100 honest logins: -ln 0.02 and -ln 1.01", [3.912023, -0.00995033],
      warning(np.array([0.99, 0.0]), 100).tolist())

# %%
idea_counts = pd.concat([test_period(data, start, end, TRAINING_KINDS, SEEDS, idea_methods) for start, end in MONTHS.items()], ignore_index=True)
learned = logins.loc[drawn_and_honest & (logins["period"] == "learn"), "country"].value_counts(normalize=True)
BIG_COUNTRIES = list(learned.index[learned >= 0.01])


def compare_ideas(counts):
    """The usual table, with the false alarms in small countries, and the simulated thieves without the network with most false alarms."""
    table = show(counts, ["method"])
    small = counts[(counts["kind"] == "honest") & ~counts["country"].isin(BIG_COUNTRIES)]
    table.insert(1, "honest in small countries", show(small, ["method"])["honest"])
    elsewhere = show(counts[~counts["worst network"] & (counts["kind"] == "same country (simulated)")], ["method"])
    table[f"same country (simulated), without network {WORST_NETWORK}"] = elsewhere["same country (simulated)"]
    return table


save(compare_ideas(idea_counts), "10_ideas")
print("countries with at least 1% of the honest logins:", ", ".join(BIG_COUNTRIES), "- all others are small")

# %% [markdown]
# *September to November, three seeds. These months were used many times, so a gain here is a hint and not a proof.*
#
# **The last column matters.** Network 207674 had one theft among very many logins. All its logins get the same network score, so they fall above or
# below the line together, simulated thieves and honest people alike.

# %%
SIMULATED_KINDS = [f"{kind} (simulated)" for kind in TRAINING_KINDS]


def shares_by_seed(counts, rows=slice(None)):
    totals = counts[rows].groupby(["method", "seed", "kind"])[["sum", "size"]].sum()
    return (totals["sum"] / totals["size"]).unstack("kind")


by_seed = shares_by_seed(idea_counts)
small_by_seed = shares_by_seed(idea_counts, ~idea_counts["country"].isin(BIG_COUNTRIES))["honest"]
first, first_small = by_seed.loc["first version"], small_by_seed["first version"]
passes = {}
for idea in list(IDEAS)[1:]:
    ours = by_seed.loc[idea]
    passes[idea] = {
        "1. at most 1.05% stopped": (ours["honest"] <= 0.0105).all(),
        "2. no fewer marked thefts": (ours["marked thefts"] >= first["marked thefts"]).all(),
        "3. more simulated thieves": (ours[SIMULATED_KINDS].mean(axis=1) > first[SIMULATED_KINDS].mean(axis=1)).all(),
        "4. fewer false alarms in small countries": small_by_seed[idea].mean() < first_small.mean()}
save(pd.DataFrame(passes).map(lambda met: "yes" if met else "NO"), "10_choice")
good = [idea for idea, met in passes.items() if all(met.values())]
IMPROVED = min(good, key=lambda idea: small_by_seed[idea].mean()) if good else "first version"
print("kept:", IMPROVED)

# %% [markdown]
# *The rule was written before the ideas were built.*
#
# Three facts behind these tables: how the block network looks, how few networks the simulated thieves use, and small countries in the final test,
# counted in the same way as here.

# %%
is_block = (final_logins["network"] == WORST_NETWORK) & (final_logins["time"] < "2020-10-24")
used, stolen = network_counts(final_data)
block = used[(used["network"] == WORST_NETWORK) & (used["day"] < "2020-10-24")]["number"].sum()
print(f"network {WORST_NETWORK} until 24 October: {block:,} logins in the whole file, {int(final_logins.loc[is_block, 'theft'].sum())} marked theft")
for start, end in MONTHS.items():
    month = logins[drawn_and_honest & logins["time"].between(start, end, inclusive="left")]
    print(f"networks of 3,000 simulated copycats, month from {start}:", make_thieves("copycat", month, data, 3_000, 1_001)["network"].nunique())
small_final = shares_by_seed(final_counts, ~final_counts["country"].isin(BIG_COUNTRIES))["honest"].unstack("method")
print(f"final test, honest logins in small countries stopped: {small_final['version 3'].min():.2%} to {small_final['version 3'].max():.2%}, "
      f"{small_final['without far-away'].min():.2%} to {small_final['without far-away'].max():.2%} without the far-away specialist")
#
# **A login where adding up helps.** This simulated copycat passes the first version, because no specialist alone is sure enough. The reason
# names the loudest specialist.

# %%
def follow_added_up(system, one_row, data):
    """Like `follow` in section 7, with the decision of idea 2."""
    clues, scaled = clues_for(one_row, data), judge(system, clues_for(one_row, data), data)
    line = alarm_line(added_up(system, system["limit_clues"], data), LIMIT)
    total, loudest = added_up(system, clues, data).iloc[0], scaled["final"].iloc[0]
    one_by_one = warning(scaled[SPECIALISTS], len(system["limit_scores"])).iloc[0].round(2)
    return {**{f"score, {name}": round(float(scaled[name].iloc[0]), 4) for name in SPECIALISTS}, "line, first version": round(float(system["line"]), 4),
            **{f"warning, {name}": float(value) for name, value in one_by_one.items()}, "warnings added up": round(float(total), 2), "line, idea 2": round(float(line), 2),
            "decision": "ask for a second proof" if total > line else "allow",
            "reason": reasons(system | {"line": loudest - 1e-9}, clues.iloc[0], scaled.iloc[0]) if total > line else "nothing special"}


line = alarm_line(added_up(system, system["limit_clues"], data), LIMIT)
passed_first = (added_up(system, practice["copycat (simulated)"], data) > line) & ~judged["alarm"]
helped = copycats.assign(browser=copycats["browser_name"], system=copycats["system_name"])[passed_first].head(1)
save(pd.Series(follow_added_up(system, helped, data), name="a copycat (simulated)").to_frame(), "10_one_login")

# %% [markdown]
# *One simulated copycat of the practice months.*
#
# ## The last test: February 2021
# The settings and the rule were locked again in `docs/decisions.md`, then the February file was opened, **once**. Both models learn until 24 December,
# draw their line in January and judge February. Version 2 of this project had used February before, with other simulated thieves. The
# month holds no marked theft.

# %%
OPENED.append("february")
last_data = prepare(load("until_november", "final_test", "february"))
LAST_KINDS = [*TRAINING_KINDS, *HIDDEN_KINDS]
last_counts = test_period(last_data, "2021-02-01", "2021-03-01", LAST_KINDS, SEEDS, idea_methods)
save(compare_ideas(last_counts), "10_february")
every_run = last_counts.groupby(["seed", "method", "kind"])[["sum", "size"]].sum()
every_run.rename(columns={"sum": "with an alarm", "size": "logins"}).to_csv(OUTPUTS / "10_every_run.csv")

# %% [markdown]
# *February 2021, limit 1%, three seeds. All thieves are simulated. Home network, and slow and patient, are the hidden kinds.*
#
# ## Which model is better?

# %%
last, last_small = shares_by_seed(last_counts), shares_by_seed(last_counts, ~last_counts["country"].isin(BIG_COUNTRIES))["honest"]
FIVE_KINDS = [*SIMULATED_KINDS, HOME_NETWORK, SLOW]
rules = {}
for name in ("first version", IMPROVED):  # the rule of the first final test again
    ours, theirs = last.loc[name], last.loc[RIVAL]
    gain = ours[[SLOW, HOME_NETWORK]].mean(axis=1) - theirs[[SLOW, HOME_NETWORK]].mean(axis=1)
    marked = int(by_seed.loc[name, "marked thefts"].min() * len(by_theft) + 0.5)
    rules[f"{name} against version 2's best"] = {
        "1. at most 1.05% of honest logins stopped": (f"{ours['honest'].max():.2%}", ours["honest"].max() <= 0.0105),
        "2. no fewer marked thefts (practice)": (f"{marked} against {practice_theirs}", marked >= practice_theirs),
        "3. hidden kinds at least 5 points better": (f"{gain.min():+.1%}", gain.min() >= 0.05),
        "4. neither hidden kind worse": (", ".join(f"{ours[kind].mean():.1%} against {theirs[kind].mean():.1%}" for kind in (SLOW, HOME_NETWORK)),
                                         all(ours[kind].mean() >= theirs[kind].mean() for kind in (SLOW, HOME_NETWORK)))}
new, old = last.loc[IMPROVED], last.loc["first version"]
new_small, old_small = last_small[IMPROVED].mean(), last_small["first version"].mean()
gain = (new[FIVE_KINDS] - old[FIVE_KINDS]).mean(axis=1)
rules["improved against first version"] = {
    "1. stops at most 1.05%, or no more than the first version": (
        f"{new['honest'].max():.2%} against {old['honest'].max():.2%}", ((new["honest"] <= 0.0105) | (new["honest"] <= old["honest"])).all()),
    "2. no fewer marked thefts (practice)": ("see the table of ideas", by_seed.loc[IMPROVED, "marked thefts"].min() >= first["marked thefts"].max()),
    "3. more simulated thieves, average of five kinds": (f"{gain.min():+.1%}", gain.min() > 0),
    "4. fewer honest logins stopped in small countries": (f"{new_small:.1%} against {old_small:.1%}", new_small < old_small),
    "5. neither hidden kind more than 1 point worse": (", ".join(f"{(new[kind] - old[kind]).mean():+.1%}" for kind in (SLOW, HOME_NETWORK)),
                                                      all((new[kind] - old[kind]).mean() >= -0.01 for kind in (SLOW, HOME_NETWORK)))}
save(pd.DataFrame.from_dict({(who, what): {"result": result, "met": "yes" if met else "NO"} for who, rule in rules.items()
                             for what, (result, met) in rule.items()}, orient="index"), "10_rule")

# %% [markdown]
# *The weakest of the three seeds counts for the first three conditions.*

# %%
last_logins = last_data["logins"]
last_honest = last_logins[last_logins["time"].between("2021-02-01", "2021-03-01", inclusive="left") & last_logins["honest"] & (last_logins["group"] == "drawn")]
last_system, last_clues = train_system(last_data, "2021-02-01", SEEDS[0]), last_data["clues"].loc[last_honest.index]
for name in ("first version", IMPROVED):
    line = alarm_line(IDEAS[name](last_system, last_system["limit_clues"], last_data), LIMIT)
    print(f"{name}, honest logins stopped:", share_and_luck(IDEAS[name](last_system, last_clues, last_data) > line, last_honest["user"]))

bars = last.loc[["first version", IMPROVED, RIVAL], FIVE_KINDS].groupby("method", sort=False).mean().T
bars.loc["honest people\nin small countries\nstopped"] = last_small.groupby("method").mean()[bars.columns]
figure, axis = plt.subplots(figsize=(11, 3.8))
bars.rename(index=lambda kind: kind.replace(" (simulated)", "\n(simulated)").replace(", ", "\n")).plot.bar(ax=axis, rot=0, width=0.8)
axis.set(ylabel="share", xlabel="", ylim=(0, 1), title="February 2021: simulated thieves caught, and the price for honest people in small countries")
axis.legend(fontsize=8, ncols=3)
for group in axis.containers:
    axis.bar_label(group, fmt="{:.0%}", fontsize=8)
save(figure, "10_february")

# %% [markdown]
# *Average of three seeds. For the five groups on the left high is good. For the last group low is good.*
#
# **The first version stays.** Adding up the warnings catches more simulated same-country thieves and copycats, but clearly fewer of the two hidden
# kinds. It fails two of its five conditions. The first version meets all four conditions against version 2 this time.

# %%
print(f"the whole notebook took {time.perf_counter() - started:.0f} seconds")
