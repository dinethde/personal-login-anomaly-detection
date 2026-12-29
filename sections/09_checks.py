# %% [markdown]
# # 9. Five seeds and what-if checks
#
# Section 7 showed **one** training of each model. A network starts from random weights and the attacks are drawn at random, so one
# run can be lucky. Here everything is repeated with five seeds, and the success rule I fixed before any model was trained is
# applied by the code. Then three what-if checks: another value of $m$, login times that are slightly wrong, and what the
# techniques cost to run.
#
# The file names end in `test` when the test months are open, and in `train` when they are closed.
#
# Models that do not learn from random numbers (Freeman score, network ratio) still differ between seeds, because every seed
# draws new attacks.

# %%
import platform

from threadpoolctl import threadpool_limits

SEEDS = SETTINGS["seeds"]
SIMULATED = [ATTACK_NAMES[kind] for kind in KINDS]


def train_timed(seed):
    """A, B and C for one seed, and how long each training took."""
    trained, seconds = {}, {}
    for version in VERSIONS:
        started = time.perf_counter()
        trained[version] = train_version(version, clues_fit, clues_tune, seed)
        seconds[version] = time.perf_counter() - started
    return trained, seconds


# The shown seed was already trained and judged in sections 4 and 7
seed_runs = {shown_seed: (models, scored)}
training_seconds = {shown_seed: {row["version"]: row["seconds"] for row in training_summary}}
for seed in SEEDS:
    if seed not in seed_runs:
        print(f"training and judging seed {seed} ...", flush=True)
        trained_now, training_seconds[seed] = train_timed(seed)
        seed_runs[seed] = judge(seed, trained_now)

# %% [markdown]
# ## Catch rate over five seeds
# Share of simulated attacks, and of marked takeovers, caught when 5% of normal logins raise an alarm. First for regular users,
# then for all users, weighed by their size in the full file.


# %%
def every_seed(everyone):
    """The main table of section 7 for each seed, one row per seed, model and attack type."""
    tables = {seed: catch_table(seed_runs[seed][1], everyone) for seed in SEEDS}
    long = pd.concat(tables, names=["seed", "model"]).rename_axis(columns="attack").stack()
    return long.rename("caught").reset_index()


def spread_over_seeds(long, value="caught"):
    """Average, lowest and highest of the five runs."""
    grouped = long.groupby(["attack", "model"], sort=False)[value]
    return grouped.agg(average="mean", lowest="min", highest="max")


regular_runs, all_user_runs = every_seed(everyone=False), every_seed(everyone=True)
both_runs = pd.concat({"regular": regular_runs, "all": all_user_runs}, names=["users", "row"]).droplevel("row")
both_runs.to_csv(OUTPUTS / f"09_every_seed_{PERIOD}.csv")
print(f"regular users, {PERIOD} months, seeds {SEEDS}")
save_table(spread_over_seeds(regular_runs).round(3), f"09_catch_rate_seeds_{PERIOD}")
print(f"all users (weighted), {PERIOD} months, seeds {SEEDS}")
save_table(spread_over_seeds(all_user_runs).round(3), f"09_catch_rate_seeds_all_users_{PERIOD}")

# %% [markdown]
# **Every seed as its own point.** The short black line is the average of the five. The dotted line is what guessing would catch.

# %%
seed_figure, panels = plt.subplots(1, len(SIMULATED), figsize=(13, 4.2), sharey=True)
positions = {label: place for place, label in enumerate(MODEL_NAMES.values())}
for panel, attack in zip(panels, SIMULATED):
    of_attack = regular_runs[regular_runs["attack"] == attack]
    for number, (seed, rows) in enumerate(of_attack.groupby("seed")):
        shift = (number - (len(SEEDS) - 1) / 2) * 0.11  # side by side, so that equal results do not hide each other
        panel.scatter(rows["model"].map(positions) + shift, rows["caught"], s=18, label=f"seed {seed}")
    means = of_attack.groupby("model", sort=False)["caught"].mean()
    panel.scatter(means.index.map(positions), means, marker="_", s=500, color="black", label="average")
    panel.axhline(SETTINGS["false_alarms"], color="black", linestyle=":", linewidth=1)
    panel.set(title=attack, ylim=(-0.02, 1.03))  # room for points at 0 and 1
    panel.set_xticks(list(positions.values()), list(positions), rotation=40, ha="right", fontsize=8)
panels[0].set_ylabel("share of attacks caught")
panels[0].legend(fontsize=8)
seed_figure.suptitle(f"Simulated attacks caught at 5% false alarms on regular users, five seeds, {PERIOD} months")
seed_figure.tight_layout()
save_chart(seed_figure, f"09_seeds_{PERIOD}")

# %% [markdown]
# **Marked takeovers**, one column per seed. They are the same logins every time; only the models and the alarm point change.

# %%
takeovers_by_seed = pd.DataFrame({f"seed {seed}": takeover_counts(seed_runs[seed][1]).stack() for seed in SEEDS})
save_table(takeovers_by_seed.rename_axis(["model", "marked takeovers"]), f"09_marked_takeovers_seeds_{PERIOD}")

# %% [markdown]
# **PR-AUC over five seeds** (the area under the precision-recall curve of section 7).


# %%
def pr_auc_of(run, model_key, kind):
    normal = run["normal"].loc[run["normal"]["group"] == "regular", f"score_{model_key}"]
    attacks = run[kind][f"score_{model_key}"]
    truth = np.repeat([0, 1], [len(normal), len(attacks)])
    return average_precision_score(truth, np.concatenate([normal, attacks]))


pr_auc_runs = pd.DataFrame([
    {"seed": seed, "model": label, "attack": ATTACK_NAMES[kind], "pr_auc": pr_auc_of(seed_runs[seed][1], key, kind)}
    for seed in SEEDS for key, label in MODEL_NAMES.items() for kind in KINDS
])
save_table(spread_over_seeds(pr_auc_runs, "pr_auc").round(3), f"09_pr_auc_seeds_{PERIOD}")

# %% [markdown]
# ## The success rule
# Fixed before any model was trained, on the catch rate of regular users:
#
# 1. On VPN **and** on targeted attacks, the worst of the challenger's five runs is better than the best of the rival's five.
# 2. On naive attacks, the challenger's average is not lower than the rival's by more than the rival's own spread (highest
#    minus lowest).
#
# "The idea works" means B against A and C against A. The other rows use the same test: what the group clue adds (C against B), and
# whether B and C beat the three simpler rivals. The rule is strict: one bad seed is enough for a "no".

# %%
COMPARISONS = [("B", "A"), ("C", "A"), ("C", "B"), ("B", "freeman"), ("C", "freeman"), ("B", "logistic"), ("C", "logistic"),
               ("B", "network"), ("C", "network")]


def five_runs(long, model_key, kind):
    chosen = (long["model"] == MODEL_NAMES[model_key]) & (long["attack"] == ATTACK_NAMES[kind])
    return long.loc[chosen, "caught"]


def apply_rule(long, challenger, rival):
    """The parts of the rule: the two numbers that are compared, and whether the challenger passes."""
    parts = []
    for kind in ("vpn", "targeted"):
        worst, best = five_runs(long, challenger, kind).min(), five_runs(long, rival, kind).max()
        parts.append({"part": f"{ATTACK_NAMES[kind]}: worst of five above rival's best",
                      "challenger": worst, "to beat": best, "met": worst > best})
    theirs = five_runs(long, rival, "naive")
    ours, floor = five_runs(long, challenger, "naive").mean(), theirs.mean() - (theirs.max() - theirs.min())
    parts.append({"part": "naive (simulated): average not below rival's average minus spread",
                  "challenger": ours, "to beat": floor, "met": ours >= floor})
    name = f"{MODEL_NAMES[challenger]} against {MODEL_NAMES[rival]}"
    return [{"comparison": name, **part} for part in parts]


def judged_by_rule(long, comparisons):
    """One table with every part, and one with the verdict: all parts must be met."""
    parts = pd.DataFrame([part for pair in comparisons for part in apply_rule(long, *pair)])
    verdicts = parts.groupby("comparison", sort=False)["met"].all().map({True: "yes", False: "no"}).rename("passes the rule")
    parts["met"] = parts["met"].map({True: "yes", False: "no"})
    return parts.set_index(["comparison", "part"]).round(4), verdicts.to_frame()


rule_parts, rule_verdicts = judged_by_rule(regular_runs, COMPARISONS)
save_table(rule_parts, f"09_success_rule_{PERIOD}")
save_table(rule_verdicts, f"09_verdicts_{PERIOD}")

# %% [markdown]
# **Short pasts only.** The group clue was meant for users the system hardly knows. The same rule, C against B, on the simulated
# attacks whose victim had fewer than 8 earlier logins, at the same alarm point as above.


# %%
def short_past_runs():
    rows = []
    for seed in SEEDS:
        run = seed_runs[seed][1]
        normal = run["normal"][run["normal"]["group"] == "regular"]
        for kind in KINDS:
            short = run[kind][run[kind]["past_logins"] < SETTINGS["short_past_below"]]
            for key in VERSIONS:
                caught = catch_rate(normal[f"score_{key}"], short[f"score_{key}"], SETTINGS["false_alarms"])
                rows.append({"seed": seed, "model": MODEL_NAMES[key], "attack": ATTACK_NAMES[kind],
                             "attacks": len(short), "caught": caught})
    return pd.DataFrame(rows)


short_runs = short_past_runs()
save_table(spread_over_seeds(short_runs).join(spread_over_seeds(short_runs, "attacks")["average"].rename("attacks")).round(3),
           f"09_short_past_{PERIOD}")
short_parts, short_verdicts = judged_by_rule(short_runs, [("C", "B")])
save_table(short_parts, f"09_short_past_rule_{PERIOD}")

# %% [markdown]
# ## The two alarm lines over five seeds
# The lines were placed to cost 5% on users kept aside. This table shows the share of normal logins they really raise, for the
# line for short pasts, the line for long pasts, and both together.

# %%
lines_aside = logins[logins["part"] == ("alarm" if OPEN_TEST else "tune")]  # never the logins that are being judged
lines_aside_clues = all_clues(lines_aside)


def false_alarms_of_lines(seed):
    seed_models, run = seed_runs[seed]
    normal = run["normal"]
    short = (normal["past_logins"] < SETTINGS["short_past_below"]).to_numpy()
    users = {"regular": (normal["group"] == "regular").to_numpy().astype(float), "all": weights_for_all_users(normal)}
    shares = {}
    for version in VERSIONS:
        lines = alarm_lines(seed_models[version].score(lines_aside_clues), lines_aside_clues["past_logins"].to_numpy())
        alarms = raises_alarm(normal[f"score_{version}"].to_numpy(), normal["past_logins"].to_numpy(), lines)
        for who, weights in users.items():
            for line, rows in {"short-past line": short, "long-past line": ~short, "both": short | ~short}.items():
                shares[version, who, line] = np.average(alarms[rows], weights=weights[rows])
    return pd.Series(shares)


false_alarm_table = pd.DataFrame({f"seed {seed}": false_alarms_of_lines(seed) for seed in SEEDS})
save_table(false_alarm_table.rename_axis(["version", "users", "line"]).round(3), f"09_false_alarms_{PERIOD}")

# %% [markdown]
# ## What if m had been 1, 5 or 10?
# $m$ says how strongly a new user is pulled towards "everyone". I fixed $m = 2$ before any result and it stays, whatever this
# shows. $m$ changes clues only. B, C and logistic regression are trained again; version A has no clue that uses $m$, so its
# trained model is the same. **One seed only**, so small differences mean nothing: compare them with the spread between seeds above.


# %%
def events_to_judge(seed):
    """The same logins and attacks that `judge` of section 7 looks at."""
    victims = None if OPEN_TEST else users_of("alarm")
    return {"normal": judged_logins(), **{kind: make_attacks(kind, PERIOD, seed, victims) for kind in KINDS},
            "takeover": marked_takeovers(PERIOD)}


def retrain_and_judge(seed, make_clues, ready):
    """The main table when the clues come from `make_clues`. Models in `ready` are not trained again."""
    clues = make_clues(training)
    fit, tune = clues[training["part"] == "fit"], clues[training["part"] == "tune"]
    learners = {version: ready[version] if version in ready else train_version(version, fit, tune, seed) for version in VERSIONS}
    known = pd.concat([make_attacks(kind, "train", 1000 + seed, users_of("fit")) for kind in KINDS], ignore_index=True)
    learners["logistic"] = train_logistic(fit, make_clues(known))
    results = {}
    for name, rows in events_to_judge(seed).items():
        row_clues = make_clues(rows)
        results[name] = pd.concat([rows, score_all(learners, rows, row_clues).add_prefix("score_")], axis=1)
    return catch_table(results)


# The check: with m = 2 and the trained models it must give the main table of section 7 again
assert np.allclose(retrain_and_judge(shown_seed, all_clues, autoencoders), main_table)

m_tables = {SETTINGS["m"]: main_table}
for other_m in SETTINGS["m_checks"]:
    print(f"training again with m = {other_m} ...", flush=True)
    m_tables[other_m] = retrain_and_judge(shown_seed, lambda events: all_clues(events, other_m), {"A": autoencoders["A"]})
print(f"regular users, {PERIOD} months, seed {shown_seed} only")
save_table(pd.concat(dict(sorted(m_tables.items())), names=["m", "model"]).round(3), f"09_m_check_{PERIOD}")

# %% [markdown]
# ## What if the login times are slightly wrong?
# The authors say that the published times contain some randomness, but not how much. My clues lean on the order of the logins.
# So I shake them: every login moves by a random amount of up to **one hour** earlier or later (my own choice of size). Then
# histories, groups, clues and attacks are built again, the models are trained again, and everything is judged. A login stays in
# its own months. One seed only.

# %%
SHAKE_HOURS = 1


def shake(rows, hours, seed):
    """The logins with every time moved by up to `hours`, sorted by user and time again."""
    shift = np.random.default_rng(seed).uniform(-hours, hours, size=len(rows))
    moved = rows["time"] + pd.to_timedelta((shift * 3_600_000).astype(np.int64), unit="ms")
    in_period = rows.groupby("period")["time"]
    moved = moved.clip(in_period.transform("min"), in_period.transform("max")).astype(rows["time"].dtype)
    return rows.assign(time=moved).sort_values(["user", "time"], kind="stable")


def history_tables(rows):
    """Everything sections 2 and 5 work out from the logins and their times."""
    victims = rows[(rows["group"] == "regular") & rows["normal"]].reset_index(drop=True)
    return {
        "logins": rows, "past_logins_all": rows[["user", "time", *VALUES]], "first_login": rows.groupby("user")["time"].min(),
        "training": rows[rows["part"] != ""], "victim_logins": victims, "ROWS_OF": victims.groupby("user").indices,
        "TIMES": victims["time"].to_numpy(), "COUNTRIES": victims["country"].to_numpy(), "DEVICES": victims[DEVICE_VALUES].to_numpy(),
    }


def group_tables():
    """The counts of section 3 for each peer group, from the current logins. The group middles stay."""
    fit_rows = logins[logins["part"] == "fit"]
    groups = group_of(fit_rows)
    grouped = fit_rows[groups >= 0].assign(peer_group=groups[groups >= 0])
    return {
        "GROUP_SIZES": np.bincount(grouped["peer_group"], minlength=CHOSEN_K),
        "GROUP_COUNTS": {column: grouped.groupby(["peer_group", column]).size() for column in VALUES},
        "OWN_SIZES": grouped.groupby(["user", "peer_group"]).size(),
        "OWN_COUNTS": {column: grouped.groupby(["user", "peer_group", column]).size() for column in VALUES},
    }


@contextmanager
def shaken_logins(hours, seed):
    """Swaps in histories with shaken times, and puts the real ones back afterwards."""
    new_history = history_tables(shake(logins, hours, seed))
    real = {name: globals()[name] for name in [*new_history, "GROUP_SIZES", "GROUP_COUNTS", "OWN_SIZES", "OWN_COUNTS"]}
    try:
        globals().update(new_history)
        globals().update(group_tables())  # needs the new history in place
        yield
    finally:
        globals().update(real)


# The check: shaking by nothing must give the same clues as before
with shaken_logins(0, SETTINGS["seed"]):
    assert all_clues(training).equals(clues_training)

published_order = logins.index
print("training again with shaken times ...", flush=True)
with shaken_logins(SHAKE_HOURS, SETTINGS["seed"]):
    moved_share = np.mean(logins.index != published_order)
    shaken_table = retrain_and_judge(shown_seed, all_clues, {})
assert logins.index.equals(published_order)

print(f"{moved_share:.1%} of all logins changed their place in their user's history; regular users, {PERIOD} months, "
      f"seed {shown_seed} only")
shaken_names = {"published times": main_table, f"shaken by up to {SHAKE_HOURS} hour": shaken_table}
save_table(pd.concat(shaken_names, names=["times", "model"]).round(3), f"09_shaken_times_{PERIOD}")

# %% [markdown]
# ## What does it cost to run?
# Each step is run five times on one processor core. The **middle** value (median) is the one to quote. The five autoencoder
# trainings are those of the five seeds, so their times also differ because training stops after a different number of rounds.
# "Scoring" starts from ready inputs; the time to make the clues has its own row and is needed by every technique.
#
# **The energy is an estimate, not a measurement.** I assume that one busy core with its memory draws **10 watts**. This is my own
# round figure. Energy in joules is then 10 times the seconds. With another figure, scale the column.

# %%
ASSUMED_WATTS = 10


def five_times(work):
    seconds = []
    for _ in range(5):
        started = time.perf_counter()
        work()
        seconds.append(time.perf_counter() - started)
    return seconds


judged_now = seed_runs[shown_seed][1]["normal"]
judged_clues = judged_now[[*VERSIONS["C"], "past_logins"]]
known_clues = all_clues(known_attacks)
judged_profiles = profile_of(judged_now, past_logins_all)

with threadpool_limits(limits=1):  # one core for all three, so that they can be compared
    timings = {
        ("k-means", "training (chosen k only)"): five_times(
            lambda: KMeans(n_clusters=CHOSEN_K, n_init=10, random_state=SETTINGS["seed"]).fit(points)),
        **{(f"autoencoder {version}", "training"): [training_seconds[seed][version] for seed in SEEDS] for version in VERSIONS},
        ("logistic regression", "training"): five_times(lambda: train_logistic(clues_fit, known_clues)),
        ("all three", "making the clues"): five_times(lambda: all_clues(judged_now)),
        ("k-means", "scoring"): five_times(lambda: nearest_middle(judged_profiles)),
        ("autoencoder C", "scoring"): five_times(lambda: autoencoders["C"].score(judged_clues)),
        ("logistic regression", "scoring"): five_times(lambda: logistic.score(judged_clues)),
    }

run_times = pd.DataFrame({key: {"middle": np.median(runs), "average": np.mean(runs), "lowest": min(runs), "highest": max(runs)}
                          for key, runs in timings.items()}).T.rename_axis(["technique", "step"])
run_times["energy of the middle run, joules (estimate)"] = run_times["middle"] * ASSUMED_WATTS
print(f"seconds on one core of a {platform.machine()} machine. Training: {len(points):,} user profiles (k-means), "
      f"{len(clues_fit):,} logins. Making clues and scoring: {len(judged_now):,} logins.")
save_table(run_times.round(4), f"09_run_times_{PERIOD}")
