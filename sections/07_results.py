# %% [markdown]
# # 7. Results
#
# Now every model judges the same logins and the same attacks.
#
# **How the comparison is made fair.** A model that raises an alarm for everything catches every thief and annoys every user. So
# each model gets its line at the point where **5% of normal logins** raise an alarm. Then I ask: how many attacks are above it?
#
# **A very simple rival.** The last row uses no model at all, only one clue from section 2: how unusual is this network for this
# user, compared with everyone? If a model cannot beat one clue, that is worth knowing.

# %%
MODEL_NAMES = {
    "A": "A: everyone", "B": "B: + this user", "C": "C: + similar users",
    "freeman": "Freeman score", "logistic": "Logistic regression", "network": "One clue: network ratio",
}
ATTACK_NAMES = {**NAMES, "takeover": "marked takeovers"}
PERIOD = "test" if OPEN_TEST else "train"
WHERE = "test months, one seed" if OPEN_TEST else "training months, users kept aside, one seed"


def alarm_point(normal_scores, false_alarms=0.05, weights=None):
    """The score that the given share of normal logins goes above."""
    order = np.argsort(normal_scores)
    weights = np.ones(len(order)) if weights is None else np.asarray(weights, dtype=float)
    below = np.cumsum(weights[order]) / weights.sum()
    return np.asarray(normal_scores)[order][min(np.searchsorted(below, 1 - false_alarms), len(order) - 1)]


def catch_rate(normal_scores, attack_scores, false_alarms=0.05, weights=None):
    """Share of attacks caught when exactly `false_alarms` of the normal logins raise an alarm.

    Many logins can sit exactly on the line, above all with a score made of counts. Then the same part of the tied normal logins
    and of the tied attacks raises an alarm, so that every model is judged at exactly the same number of false alarms.
    """
    normal, attacks = np.asarray(normal_scores), np.asarray(attack_scores)
    line = alarm_point(normal, false_alarms, weights)
    above, tied = np.average(normal > line, weights=weights), np.average(normal == line, weights=weights)
    return float(np.mean(attacks > line) + (false_alarms - above) / tied * np.mean(attacks == line))


# Made-up scores with known answers: 100 normal logins score 1 to 100, so 5% are above 95
hundred = np.arange(1, 101)
assert alarm_point(hundred) == 95
assert np.isclose(catch_rate(hundred, [94, 95, 96, 200]), 0.5)
assert np.isclose(catch_rate(hundred, hundred), 0.05)  # "attacks" that look like normal logins are caught 5% of the time
assert np.isclose(catch_rate([0] * 90 + [1] * 10, [0, 1]), 0.25)  # 10% tie on the line: half of them count, attacks too
assert alarm_point(np.array([1, 2]), 0.05, weights=[1, 99]) == 2  # a heavy login moves the line

# %% [markdown]
# ## What is judged
# Until the settings are locked, this section uses logins of the training months from users the models never learned from. The
# final run uses the test months.
#
# **All of this section is one training of each model.** Another seed can give quite different numbers, so nothing is decided here.
# Section 9 repeats it with five seeds.


# %%
def judged_logins():
    """Normal logins of random users: of the test months, or of the users kept aside for the alarm lines."""
    if OPEN_TEST:
        return logins[logins["normal"] & (logins["period"] == "test") & (logins["group"] != "takeover")]
    return logins[logins["part"] == "alarm"]


def weights_for_all_users(rows):
    """Gives regular and short users the weight they have in the full file, where short users are far more common."""
    total = POPULATION["normal_test" if OPEN_TEST else "normal_train"]
    return rows["group"].map(total / rows["group"].value_counts()).to_numpy()


def train_all(seed, trained=None):
    """The models that learn. `trained` can hold autoencoders that were already trained with this seed."""
    fit, tune = logins[logins["part"] == "fit"], logins[logins["part"] == "tune"]
    clues_fit, clues_tune = all_clues(fit), all_clues(tune)
    known_attacks = pd.concat([make_attacks(kind, "train", 1000 + seed, users_of("fit")) for kind in KINDS], ignore_index=True)
    models = dict(trained or {version: train_version(version, clues_fit, clues_tune, seed) for version in VERSIONS})
    models["logistic"] = train_logistic(clues_fit, all_clues(known_attacks))
    return models


def score_all(models, events, clues):
    scores = {name: model.score(clues) for name, model in models.items()}
    scores["freeman"] = freeman_score(events)
    scores["network"] = clues["ratio_network"]
    return pd.DataFrame(scores, index=events.index)[list(MODEL_NAMES)]


def judge(seed, trained=None):
    """Trains with one seed, draws new attacks, and scores everything. Returns the models and a dictionary of score tables."""
    models = train_all(seed, trained)
    victims = None if OPEN_TEST else users_of("alarm")  # before the test: only users that no model learned from
    events = {"normal": judged_logins(), **{kind: make_attacks(kind, PERIOD, seed, victims) for kind in KINDS},
              "takeover": marked_takeovers(PERIOD)}
    scored = {}
    for name, rows in events.items():
        clues = all_clues(rows)
        scored[name] = pd.concat([rows, clues, score_all(models, rows, clues).add_prefix("score_")], axis=1)
    return models, scored


models, scored = judge(shown_seed, autoencoders)
regular = scored["normal"][scored["normal"]["group"] == "regular"]
print(f"judged on the {WHERE}: {len(regular):,} normal logins of regular users, "
      + ", ".join(f"{len(scored[kind]):,} {ATTACK_NAMES[kind]}" for kind in [*KINDS, "takeover"]))

# %% [markdown]
# ## The main table
# Share of attacks caught when 5% of the normal logins of regular users raise an alarm. A guess would catch 5%.


# %%
def catch_table(scored, everyone=False):
    normal = scored["normal"] if everyone else scored["normal"][scored["normal"]["group"] == "regular"]
    weights = weights_for_all_users(normal) if everyone else None
    share = SETTINGS["false_alarms"]
    rows = {MODEL_NAMES[model]: {ATTACK_NAMES[kind]: catch_rate(normal[f"score_{model}"], scored[kind][f"score_{model}"], share, weights)
                                 for kind in [*KINDS, "takeover"]} for model in MODEL_NAMES}
    return pd.DataFrame(rows).T.rename_axis("model")


main_table = catch_table(scored)
save_table(main_table.round(3), f"07_catch_rate_{PERIOD}")

figure, axis = plt.subplots(figsize=(10, 4))
main_table.T.plot.bar(ax=axis, rot=0, width=0.8)
axis.axhline(SETTINGS["false_alarms"], color="black", linestyle=":", linewidth=1)
axis.set(ylabel="share of attacks caught", ylim=(0, 1), title=f"Attacks caught when 5% of normal logins raise an alarm ({WHERE})")
axis.legend(fontsize=8, ncols=3, loc="upper center", bbox_to_anchor=(0.5, -0.12))
save_chart(figure, f"07_catch_rate_{PERIOD}")

# %% [markdown]
# **For all users.** The same table, with the 5% counted on regular and short users weighed by their size in the full file. Many
# of those logins are a user's first or second, where nobody's habits are known.

# %%
save_table(catch_table(scored, everyone=True).round(3), f"07_catch_rate_all_users_{PERIOD}")

# %% [markdown]
# ## More than one line: precision and recall
# The curve moves the alarm line from strict to loose. **Recall** is the share of attacks caught. **Precision** is the share of
# alarms that are attacks. Precision depends on how many attacks there are, and I chose that number myself (it is printed below).
# So the curves are for comparing models. A real service sees far fewer attacks, and its precision would be much lower.

# %%
from sklearn.metrics import average_precision_score, precision_recall_curve


print(", ".join(f"{len(regular) / len(scored[kind]):.0f} normal logins for each {ATTACK_NAMES[kind]} attack" for kind in KINDS))


def with_normal(kind, model):
    column = f"score_{model}"
    values = np.concatenate([regular[column], scored[kind][column]])
    return np.repeat([0, 1], [len(regular), len(scored[kind])]), values


figure, axes = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
areas = {}
for axis, kind in zip(axes, KINDS):
    for model, label in MODEL_NAMES.items():
        truth, values = with_normal(kind, model)
        precision, recall, _ = precision_recall_curve(truth, values)
        areas.setdefault(label, {})[ATTACK_NAMES[kind]] = average_precision_score(truth, values)
        axis.plot(recall, precision, label=label)
    axis.set(title=ATTACK_NAMES[kind], xlabel="recall: attacks caught")
axes[0].set_ylabel("precision: alarms that are right")
figure.legend(*axes[0].get_legend_handles_labels(), fontsize=8, ncols=6, loc="upper center", bbox_to_anchor=(0.5, 0))
save_chart(figure, f"07_precision_recall_{PERIOD}")
save_table(pd.DataFrame(areas).T.rename_axis("area under the curve (PR-AUC)").round(3), f"07_pr_auc_{PERIOD}")

# %% [markdown]
# ## Does a longer past help?
# Personal clues need earlier logins. This table shows the share caught for victims with a short and a long past, at the same line
# as before.

# %%
PAST_BANDS = {"0": (0, 0), "1 to 7": (1, 7), "8 to 19": (8, 19), "20 or more": (20, np.inf)}


def by_past(scored, model):
    line = alarm_point(scored["normal"].loc[scored["normal"]["group"] == "regular", f"score_{model}"], SETTINGS["false_alarms"])
    table = {}
    for band, (low, high) in PAST_BANDS.items():
        table[band] = {}
        for kind, rows in scored.items():
            rows = rows[rows["past_logins"].between(low, high)]
            name = "normal (false alarms)" if kind == "normal" else ATTACK_NAMES[kind]
            table[band][name] = f"{(rows[f'score_{model}'] > line).mean():.0%} of {len(rows):,}" if len(rows) else "-"
    return pd.DataFrame(table).T.rename_axis("earlier logins")


for model in ("A", "B", "C"):
    print(MODEL_NAMES[model])
    save_table(by_past(scored, model), f"07_by_past_{model}_{PERIOD}")

# %% [markdown]
# ## The marked takeovers
# These are the takeovers the data marks. I did not simulate them, but the data itself is artificial (section 1). There are few of
# them, so I show counts and not only shares. Most come from one country, Romania, so the table also leaves it out.

# %%
def takeover_counts(scored):
    normal, taken = scored["normal"], scored["takeover"]
    normal = normal[normal["group"] == "regular"]
    parts = {"all": taken.index == taken.index, "with a past": taken["past_logins"] > 0, "no past": taken["past_logins"] == 0,
             "from Romania": taken["country"] == "RO", "from elsewhere": taken["country"] != "RO"}
    table = {}
    for model, label in MODEL_NAMES.items():
        caught = taken[f"score_{model}"] > alarm_point(normal[f"score_{model}"], SETTINGS["false_alarms"])
        table[label] = {part: f"{caught[rows].sum()} of {np.sum(rows)}" for part, rows in parts.items()}
    return pd.DataFrame(table).T.rename_axis("marked takeovers caught")


save_table(takeover_counts(scored), f"07_marked_takeovers_{PERIOD}")

# %% [markdown]
# ## The two alarm lines, as a real service would use them
# A real service cannot look at the test logins to place its line. It uses the two lines set on users kept aside: one for users
# with a short past, one for a long past. The table shows what they lead to: how many normal logins are asked for more proof, how
# many users are asked at least once, and how many attacks are caught.

# %%
def alarm_lines_in_use(models, scored):
    aside = logins[logins["part"] == ("alarm" if OPEN_TEST else "tune")]  # never the logins that are being judged
    aside_clues = all_clues(aside)
    table = {}
    for version in VERSIONS:
        lines = alarm_lines(models[version].score(aside_clues), aside_clues["past_logins"].to_numpy())
        alarm = {name: raises_alarm(rows[f"score_{version}"].to_numpy(), rows["past_logins"].to_numpy(), lines) for name, rows in scored.items()}
        normal = scored["normal"].assign(alarm=alarm["normal"])
        row = {}
        for group, rows in normal.groupby("group"):
            row[f"normal logins asked again, {group} users"] = rows["alarm"].mean()
            row[f"users asked at least once, {group} users"] = rows.groupby("user")["alarm"].any().mean()
        row.update({f"caught: {ATTACK_NAMES[kind]}": alarm[kind].mean() for kind in [*KINDS, "takeover"]})
        table[MODEL_NAMES[version]] = row
    return pd.DataFrame(table).round(3)


save_table(alarm_lines_in_use(models, scored), f"07_alarm_lines_{PERIOD}")

# %% [markdown]
# ## Why did it raise an alarm?
# An alarm is easier to trust with a reason. For each alarm of version C, this is the clue it rebuilt worst.

# %%
def top_reasons(models, scored, version="C"):
    line = alarm_point(scored["normal"].loc[scored["normal"]["group"] == "regular", f"score_{version}"], SETTINGS["false_alarms"])
    reasons = {}
    for kind, rows in scored.items():
        alarms = rows[rows[f"score_{version}"] > line]
        worst = models[version].mistakes(alarms).idxmax(axis=1)
        reasons["normal (false alarms)" if kind == "normal" else ATTACK_NAMES[kind]] = worst.value_counts(normalize=True)
    return pd.DataFrame(reasons).fillna(0).sort_values("targeted (simulated)", ascending=False).head(10).rename_axis("worst clue")


save_table(top_reasons(models, scored).round(2), f"07_reasons_{PERIOD}")
