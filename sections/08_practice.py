# %% [markdown]
# # 8. The practice test: month by month, against version 2
# For each of the three practice months, everything is learned again from the months before it: the third specialist, the scale and the line.
# Then the month is judged. Each run is repeated with three seeds, which change the simulated thieves and so also the training.
#
# **The rivals** are the four methods of version 2 of this project. They get the same people, months, thieves and limit: 1% of **all**
# honest logins, with the line drawn on the month before.
#
# | Rival | What it does |
# |---|---|
# | checklist | points for new things: country 3, network 2, browser, system and device 1 each |
# | network score | one clue: how unusual is this network for this person? |
# | regression and tree, version 2 | trained on people with 10 or more earlier logins, with version 2's 16 clues and its settings |

# %%
from sklearn.tree import DecisionTreeClassifier

SEEDS = [1, 2, 3]
WORST_NETWORK = worst["honest_logins_stopped"].idxmax()  # section 5: most false alarms. Used in section 10
THEFT_COUNTRY = logins.loc[logins["theft"] & (logins["time"] < PRACTICE_START), "country"].mode()[0]
OLD_CLUES = [f"{kind}_{column}" for column in VALUES for kind in ("new", "surprise", "rare")] + ["new_address"]


def old_clues_for(events, data):
    """Version 2's clues. Only "rare" is counted a little better: day by day instead of once over the learning months."""
    history, total = data["logins"], count_before(events, data["logins"])
    clues = {"earlier_logins": total, "new_address": (count_before(events, history, "ip") == 0).astype(float)}
    for column in VALUES:
        count, share = count_before(events, history, column), share_of_others(events, history, data["daily"], column)
        clues |= {f"new_{column}": (count == 0).astype(float), f"surprise_{column}": surprise(count, total, share, 2),
                  f"rare_{column}": -np.log(share)}
    return pd.DataFrame(clues, index=events.index)


def train_rivals(data, test_start, seed, strict=True):
    """Version 2's four methods with lines at 1% of all honest logins of the month before the test.
    With strict=False a score on the line is an alarm too."""
    logins, period = data["logins"], period_of(data["logins"]["time"], test_start)
    honest = logins["honest"] & (logins["group"] == "drawn")
    known = logins[honest & (period == "learn") & ~logins["user"].isin(aside_people) & (logins["earlier_logins"] >= 10)]
    known = known.sample(frac=1, random_state=seed).groupby("user").head(10)  # version 2's rule: at most 10 for each person
    thieves = [make_thieves(kind, known, data, len(known) // 3, seed) for kind in TRAINING_KINDS]
    table = old_clues_for(pd.concat([known, *thieves], ignore_index=True), data)
    is_thief = np.arange(len(table)) >= len(known)
    regression = make_pipeline(StandardScaler(), LogisticRegression(alpha=0.1, max_iter=2_000)).fit(table[OLD_CLUES], is_thief)
    tree = DecisionTreeClassifier(max_depth=5, min_samples_leaf=50, class_weight="balanced", random_state=SEED).fit(table[OLD_CLUES], is_thief)
    points = {"new_country": 3, "new_network": 2, "new_browser_name": 1, "new_system_name": 1, "new_device": 1}
    scores = {"v2 checklist": lambda clues: sum(point * clues[clue] for clue, point in points.items()),
              "v2 network score": lambda clues: clues["surprise_network"],
              "v2 regression": lambda clues: regression.decision_function(clues[OLD_CLUES]),
              "v2 tree": lambda clues: tree.predict_proba(clues[OLD_CLUES])[:, 1]}
    limit_clues = data["old_clues"].loc[logins.index[honest & (period == "limit")]]
    lines = {name: alarm_line(score(limit_clues), LIMIT) for name, score in scores.items()}
    return {name: lambda clues, old, score=score, line=lines[name]: score(old) > line if strict else score(old) >= line for name, score in scores.items()}


TEAMS = {"version 3": SPECIALISTS} | {f"without {name}": [other for other in SPECIALISTS if other != name] for name in SPECIALISTS} | {
    f"only {name}": [name] for name in SPECIALISTS}


def all_methods(data, start, seed):
    """Every team of specialists and the methods of version 2, trained for a test that starts on this day."""
    system = train_system(data, start, seed)
    teams = {name: lambda clues, old, team=only(system, members): judge(team, clues, data)["alarm"] for name, members in TEAMS.items()}
    return teams | train_rivals(data, start, seed)


def both_clues(events, data):
    """The clues of this version and of version 2. Logins from the file already have theirs."""
    if "honest" in events:
        return data["clues"].loc[events.index], data["old_clues"].loc[events.index]
    return thief_clues(events, data, clues_for), thief_clues(events, data, old_clues_for)


def test_period(data, start, end, kinds, seeds, methods_of=all_methods):
    """All methods on one period. One row for each method, seed, kind of login and group of people: how many, and how many with an alarm."""
    logins, found = data["logins"], []
    now = logins["time"].between(start, end, inclusive="left")
    honest = logins[now & logins["honest"] & (logins["group"] == "drawn")]
    for seed in seeds:
        methods = methods_of(data, start, seed)
        tested = {"honest": honest, "marked thefts": logins[now & logins["theft"]]} | {
            f"{kind} (simulated)": make_thieves(kind, honest, data, 3_000, 1_000 + seed) for kind in kinds}
        for kind, events in tested.items():
            if events.empty:  # a period without marked thefts
                continue
            clues, old = both_clues(events, data)
            assert np.isfinite(clues[CLUES]).all(axis=None) and np.isfinite(old).all(axis=None)
            groups = pd.DataFrame({"experience": experience_group(clues["earlier_logins"]).to_numpy(),
                                   "country": events["country"].to_numpy(), "device": events["device"].to_numpy(),
                                   "worst network": events["network"].to_numpy() == WORST_NETWORK,
                                   "login": events.index if kind == "marked thefts" else -1})  # to compare two methods theft by theft
            for method, alarm_of in methods.items():
                alarm = np.asarray(alarm_of(clues, old))
                rows = {kind: groups.assign(alarm=alarm)}
                if "thief" in events:  # a slow thief is one thief, however often he comes back
                    each = rows.pop(kind).groupby(events["thief"].to_numpy())
                    rows = {f"{kind}, first login": each.first(), f"{kind}, any login": each.first().assign(alarm=each["alarm"].any())}
                for name, table in rows.items():
                    counted = table.groupby(["experience", "country", "device", "worst network", "login"])["alarm"].agg(["sum", "size"]).reset_index()
                    found.append(counted.assign(start=start, method=method, seed=seed, kind=name))
    return pd.concat(found, ignore_index=True)


MONTHS = {"2020-09-01": "2020-10-01", "2020-10-01": "2020-11-01", "2020-11-01": "2020-12-01"}
data["old_clues"] = old_clues_for(logins, data)
practice_counts = pd.concat([test_period(data, start, end, TRAINING_KINDS, SEEDS) for start, end in MONTHS.items()], ignore_index=True)


# %%
def show(counts, by):
    """Marked thefts as 'x of y', all others as a share. Two numbers are the lowest and the highest of the seeds."""
    totals = counts.groupby([*by, "kind", "seed"], sort=False)[["sum", "size"]].sum().reset_index()

    def words(rows):
        kind, of = rows["kind"].iloc[0], rows["size"].iloc[0]
        numbers = sorted({rows["sum"].min(), rows["sum"].max()})
        if kind != "marked thefts":
            numbers = [f"{share:.2%}" if kind == "honest" else f"{share:.1%}" for share in
                       sorted({(rows["sum"] / rows["size"]).min(), (rows["sum"] / rows["size"]).max()})]
        return " to ".join(dict.fromkeys(map(str, numbers))) + (f" of {of}" if kind == "marked thefts" else "")

    table = pd.Series({key: words(rows) for key, rows in totals.groupby([*by, "kind"], sort=False)}).unstack(sort=False)
    table.index.names = by
    return table.fillna("-")


ORDER = [*TEAMS, "v2 checklist", "v2 network score", "v2 regression", "v2 tree"]
save(show(practice_counts, ["method"]).loc[ORDER], "08_practice")
every_run = practice_counts.groupby(["start", "seed", "method", "kind"])[["sum", "size"]].sum()
every_run.rename(columns={"sum": "with an alarm", "size": "logins"}).to_csv(OUTPUTS / "08_every_run.csv")

# %% [markdown]
# *September to November, three seeds. Marked thefts are counted, simulated thieves are shares. All methods had a limit of 1%, with a line from the
# month before. "honest" is what they really stopped. Every single run is in `outputs/08_every_run.csv`.*
#
# **Does each specialist earn its place?** The rule of the plan: a specialist is dropped only if nothing gets worse without it. Without any of the
# three something gets worse, so all three stay. For the far-away specialist it is close: without it one marked theft less is caught, but more
# of the simulated thieves from Norway, because the other two then get more of the shared 1%, and because one network crosses the line (section 10).
#
# **Why do the checklist and the old tree catch nobody?** They give the same highest score to more than 1% of the honest logins of the month before.
# No line can cut between equal scores, so at a true 1% they must stay silent: stopping one of these logins would mean stopping all of them. The next table shows what happens if everybody with the highest
# score is stopped.

# %%
ties = {}
for start in MONTHS:
    rivals = train_rivals(data, start, SEEDS[0], strict=False)
    now = logins["time"].between(start, MONTHS[start], inclusive="left")
    for name in ("v2 checklist", "v2 tree"):
        for kind, rows in {"honest": now & drawn_and_honest, "marked thefts": now & logins["theft"]}.items():
            alarm = rivals[name](None, data["old_clues"][rows])
            ties.setdefault(name, []).append({"kind": kind, "sum": alarm.sum(), "size": len(alarm), "seed": 1})
save(pd.concat({name: show(pd.DataFrame(rows).assign(method=name), ["method"]) for name, rows in ties.items()}).droplevel(0), "08_ties")

# %% [markdown]
# *The two silent methods when everybody at the line is stopped too, not only those above it.*

# %%
RIVAL = "v2 network score"  # the best of version 2 on marked thefts at a true 1%
MAIN_ROWS = ["version 3", "only risky network", RIVAL]
main_counts = practice_counts[practice_counts["method"].isin(MAIN_ROWS)]
save(show(main_counts, ["method", "start"]), "08_months")
save(show(main_counts, ["method", "experience"]), "08_experience")
by_country = main_counts.assign(country=np.where(main_counts["country"] == THEFT_COUNTRY, f"main theft country ({THEFT_COUNTRY})", "all others"))
save(show(by_country[by_country["kind"].isin(["honest", "marked thefts"])], ["method", "country"]), "08_country")

# %% [markdown]
# *The same results by month, by the number of earlier logins, and for the country with the most thefts before September against all others.*
#
# ## How much of this could be luck?
# 38 thefts are few. If the test could be repeated with other thefts, the share would change. The Wilson range says between which values the true
# share probably lies. Then the two methods are compared theft by theft: only the thefts
# that one catches and the other misses can tell them apart. If both were equally good, each of these would be a coin toss.

# %%
from math import comb, sqrt


def wilson(caught, of):
    """The 95% range of a share, for small numbers."""
    share, z = caught / of, 1.96
    middle, half = share + z**2 / (2 * of), z * sqrt(share * (1 - share) / of + z**2 / (4 * of**2))
    return (middle - half) / (1 + z**2 / of), (middle + half) / (1 + z**2 / of)


check("luck", "Wilson range of 29 of 34, worked out with the formula", [0.70, 0.94], [round(limit, 2) for limit in wilson(29, 34)])
by_theft = practice_counts[(practice_counts["kind"] == "marked thefts") & (practice_counts["seed"] == SEEDS[0])]
by_theft = by_theft.pivot(index="login", columns="method", values="sum").astype(bool)


def coin_toss(a, b):
    """How likely a split at least as uneven as a to b is with a fair coin."""
    return min(1.0, 2 * sum(comb(a + b, i) for i in range(min(a, b) + 1)) / 2 ** (a + b))


check("luck", "6 to 0 with a fair coin: 2 x 1/64", 0.03125, coin_toss(6, 0))
luck = {}
for method in MAIN_ROWS:
    low, high = wilson(by_theft[method].sum(), len(by_theft))
    extra, missed = int((by_theft["version 3"] & ~by_theft[method]).sum()), int((~by_theft["version 3"] & by_theft[method]).sum())
    luck[method] = {"caught": x_of_y(by_theft[method]), "range by luck": f"{low:.0%} to {high:.0%}", "only version 3 catches": extra,
                    "only this one catches": missed, "chance of such a split by luck": round(coin_toss(extra, missed), 3)}
save(pd.DataFrame.from_dict(luck, orient="index"), "08_luck")
networks = logins.loc[by_theft.index, "network"].nunique()
print(f"the {len(by_theft)} thefts come from only {networks} networks, so they are not independent of each other")

# %% [markdown]
# *First seed. The marked thefts were known when version 3 was planned, so this shows that the idea fits them. It does not prove that it
# will catch the next ones.*
#
# ## Nothing looks into the future

# %%
dates = {}
for start, end in MONTHS.items():
    times = logins.loc[drawn_and_honest, "time"]
    period = period_of(times, start)
    dates[start] = {"learning ends": times[period == "learn"].max(), "line month": f"{times[period == 'limit'].min():%d %b} to {times[period == 'limit'].max():%d %b}",
                    "first test login": times[(period == "test")].min(), "honest logins tested": int((times.between(start, end, inclusive="left")).sum())}
    assert dates[start]["learning ends"] + 2 * GAP < dates[start]["first test login"]
save(pd.DataFrame.from_dict(dates, orient="index"), "08_dates")

# %% [markdown]
# *One row for each test month. Learning and the line always end before the test begins.*
#
# ## All small examples in one table
# Most expected answers were worked out by hand from the rule. Three were counted a second time in another way: the regression score, the
# far-away score of the marked theft, and the Wilson range.

# %%
save(pd.DataFrame(tests), "08_tests")
print(f"{sum(test['result'] == 'pass' for test in tests)} of {len(tests)} pass")

# %% [markdown]
# *Expected beside actual for each example.*
