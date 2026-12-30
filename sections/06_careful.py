# %% [markdown]
# # 6. Specialist 3: the careful thief
# This one looks for small changes from a person's own habits. It learns from honest logins and simulated thieves which mix of clues is
# suspicious. Two methods compete, with the same clues, logins and thieves:
#
# * **Logistic regression** gives each clue a **weight**, multiplies, and adds everything up:
#   $\text{score} = b + w_1 x_1 + \dots + w_{10} x_{10}$. Each clue is first turned into "how far from the average", so that all are on one scale.
# * **Gradient boosting** builds many small trees one after another. Each new tree repairs the mistakes of the ones before. It can find clues that
#   only matter together. We tell it that a value that is stranger for this person, or a new address, can never lower the score.
#
# **Training data:** honest logins of the learning months, and 8,000 thieves of each kind: far-away, same country and copycat (all
# simulated). Honest logins are weighted, so that both sides count the same. **At a first login this specialist is silent,** because there are no
# habits yet, so first logins are not in the training.

# %%
from sklearn.linear_model import LogisticRegression

THIEVES_PER_KIND = 8_000


def training_table(honest_logins, data, seed, kinds=TRAINING_KINDS):
    """Clues of honest logins and of simulated thieves, and which of them are thieves. `kind` is only used to check and to leave one out."""
    assert not set(kinds) & set(HIDDEN_KINDS)
    known = honest_logins[honest_logins["earlier_logins"] > 0]
    tables = {"honest": data["clues"].loc[known.index]} | {
        kind: clues_for(make_thieves(kind, known, data, THIEVES_PER_KIND, seed), data) for kind in kinds}
    return pd.concat(tables, names=["kind", "row"]).reset_index("kind")


def train_regression(table, strength):
    model = make_pipeline(StandardScaler(), LogisticRegression(alpha=strength, class_weight="balanced", max_iter=2_000))
    return model.fit(table[CLUES], table["kind"] != "honest")


ONLY_UP = {clue: 1 for clue in PERSONAL_CLUES if clue != "experience"}  # these clues can never lower the score


def train_boosting(table, setting):
    leaves, trees = setting
    model = HistGradientBoostingClassifier(max_leaf_nodes=leaves, max_iter=trees, class_weight="balanced", monotonic_cst=ONLY_UP,
                                           early_stopping=False, random_state=SEED)
    return model.fit(table[CLUES], table["kind"] != "honest")


def careful_score(model, clues):
    """High means suspicious. Silent, the lowest possible score, at a first login."""
    return np.where(clues["earlier_logins"] == 0, -np.inf, model.decision_function(clues[CLUES]))


# %% [markdown]
# ## The settings
# Four settings each, chosen on the people kept aside, who never train a model. The best average over the three training kinds at 1% wins.
# For regression the setting is the strength $\alpha$ of the penalty: a large one keeps the weights small. For boosting it is the size and the number of trees.

# %%
training_honest = logins[drawn_and_honest & (logins["period"] == "learn") & ~is_aside]
table = training_table(training_honest, data, SEED)
print(table["kind"].value_counts().to_string())
METHODS = {"logistic regression": (train_regression, [1000, 100, 10, 1]),
           "gradient boosting": (train_boosting, [(8, 50), (8, 200), (31, 50), (31, 200)])}
SIMULATED = [f"{kind} (simulated)" for kind in TRAINING_KINDS]

tried_models = pd.concat({method: compare(
    {str(setting): lambda clues, model=train(table, setting): careful_score(model, clues) for setting in settings}, aside_honest, aside, 0.01)
    for method, (train, settings) in METHODS.items()}, names=["method", "setting"])
tried_models["average"] = tried_models[SIMULATED].mean(axis=1).round(3)
save(tried_models, "06_settings")
CHOSEN = {method: next(setting for setting in settings if str(setting) == tried_models.loc[method, "average"].idxmax())
          for method, (_, settings) in METHODS.items()}
print("chosen:", CHOSEN)

# %% [markdown]
# *Learning months, people kept aside, 1% of honest logins stopped.*
#
# ## The contest
# **Fixed before looking:** boosting wins only if it catches at least 2 percentage points more simulated thieves on average in the practice months, and
# no fewer marked thefts. At a tie, regression wins, because it is easier to explain.

# %%
careful_models = {method: train(table, CHOSEN[method]) for method, (train, _) in METHODS.items()}
careful_contest = {method: lambda clues, model=model: careful_score(model, clues) for method, model in careful_models.items()}
careful_results = pd.concat({f"{share:.1%}": compare(careful_contest, practice_honest, practice, share) for share in (0.01, 0.003)},
                            names=["limit", "method"])
careful_results["average of simulated"] = careful_results[SIMULATED].mean(axis=1).round(3)
save(careful_results, "06_contest")

at_limit = careful_results.loc["1.0%"]
thefts_found = at_limit["marked thefts"].str.split().str[0].astype(int)
boosting_wins = (at_limit.loc["gradient boosting", "average of simulated"] >= at_limit.loc["logistic regression", "average of simulated"] + 0.02
                 and thefts_found["gradient boosting"] >= thefts_found["logistic regression"])
CAREFUL = "gradient boosting" if boosting_wins else "logistic regression"
print("kept as specialist 3:", CAREFUL)

# %% [markdown]
# *Practice months (September to November), which earlier versions have seen.*

# %%
by_experience = {}
for method, score in careful_contest.items():
    line = alarm_line(score(practice_honest), 0.01)
    for kind, clues in {"honest stopped": practice_honest, **practice}.items():
        caught = pd.Series(score(clues) > line).groupby(experience_group(clues["earlier_logins"]).to_numpy())
        by_experience[method, kind] = {name: x_of_y(caught.get_group(name)) if name in caught.groups else "-" for name in FEW_AND_MANY}
save(pd.DataFrame.from_dict(by_experience, orient="index").rename_axis(["method", "earlier logins"]), "06_experience")

# %% [markdown]
# *How many logins are above the 1% line, by the number of earlier logins of the person.*
#
# **Is the winner just lucky?** The contest was run once. Here it runs with two more seeds: new thieves to train on and new thieves to find. Beside it stands
# k-means on the same ten clues, although it learns without marks. This check was added after the final tests. It changes no choice.

# %%
def kmeans_on_ten(seed):
    model = make_pipeline(StandardScaler(), KMeans(K, n_init=5, random_state=seed)).fit(kmeans_training[CLUES])
    return lambda clues: np.where(clues["earlier_logins"] == 0, -np.inf, model.transform(clues[CLUES]).min(axis=1))


again = {}
for seed in (SEED, SEED + 10, SEED + 20):
    if seed == SEED:
        contestants, thieves = dict(careful_contest), practice
    else:
        other_table = training_table(training_honest, data, seed)
        contestants = {method: lambda clues, model=train(other_table, CHOSEN[method]): careful_score(model, clues) for method, (train, _) in METHODS.items()}
        thieves = {"marked thefts": practice["marked thefts"]} | practice_thieves(practice_logins, TRAINING_KINDS, seed + 1)
    again[seed] = compare(contestants | {"k-means, ten clues": kmeans_on_ten(seed)}, practice_honest, thieves, 0.01)
again = pd.concat(again, names=["seed", "method"])
again["average of simulated"] = again[SIMULATED].mean(axis=1).round(3)
save(again, "06_three_seeds")

# %% [markdown]
# *Practice months, 1% of honest logins stopped.*
#
# ## Does it learn our simulated thieves by heart?
# Each kind is left out of the training once. A large fall means that the method only knows the thieves it was shown.

# %%
left_out = {}
for kind in TRAINING_KINDS:
    for method, (train, _) in METHODS.items():
        model = train(table[table["kind"] != kind], CHOSEN[method])
        without = compare({method: lambda clues: careful_score(model, clues)}, practice_honest, practice, 0.01)
        left_out[kind, method] = {"in the training": at_limit.loc[method, f"{kind} (simulated)"],
                                  "left out": without.loc[method, f"{kind} (simulated)"]}
left_out = pd.DataFrame.from_dict(left_out, orient="index").rename_axis(["kind (simulated)", "method"])
left_out["fall"] = (left_out["in the training"] - left_out["left out"]).round(3)
save(left_out, "06_left_out")

# %% [markdown]
# *Share caught at 1% in the practice months.*
#
# ## What did regression learn?

# %%
regression = careful_models["logistic regression"]
weights = pd.Series(regression[-1].coef_[0], index=CLUES).sort_values()
figure, axis = plt.subplots(figsize=(7, 3.8))
axis.barh(weights.index, weights, color=np.where(weights > 0, "#c0504d", "#4f81bd"))
axis.axvline(0, color="black", linewidth=0.8)
axis.set(xlabel="weight (clues on one scale)", title="Logistic regression: towards 'thief' (red) or 'honest' (blue)")
save(figure, "06_weights")

# %% [markdown]
# *Related clues share their weight, so one weight should not be read on its own. The rarity of a country has a negative weight, and this protects
# people who always log in from a small country. But a country that is new **and** rare then scores a little lower than one that is new and common.*
#
# ## How long do the three techniques take?
# Making the clues is not included, because all three need them.


# %%
def middle_time(action):
    """The middle one of three measured times, in seconds."""
    times = []
    for _ in range(3):
        begin = time.perf_counter()
        action()
        times.append(time.perf_counter() - begin)
    return sorted(times)[1]


ten_thousand = practice_honest.head(10_000)
trainers = {"k-means": lambda: train_kmeans(kmeans_training, K, SEED)} | {
    method: lambda train=train, method=method: train(table, CHOSEN[method]) for method, (train, _) in METHODS.items()}
scorers = {"k-means": contest["k-means, start 0"]} | careful_contest
save(pd.DataFrame({"training (seconds)": {name: middle_time(train) for name, train in trainers.items()},
                   "scoring 10,000 logins (seconds)": {name: middle_time(lambda: score(ten_thousand)) for name, score in scorers.items()}}).round(4),
     "06_times")

# %% [markdown]
# *The middle of three measured times, on one processor core. They differ a little with every run.*
#
# One regression score, added up step by step: put each clue on the common scale, multiply by its weight, and add up.

# %%
one = practice["copycat (simulated)"][lambda clues: clues["earlier_logins"] > 0].iloc[[0]]
by_hand = pd.DataFrame({"clue": one[CLUES].iloc[0], "average": regression[0].mean_, "spread": regression[0].scale_, "weight": regression[-1].coef_[0]})
by_hand["points"] = (by_hand["clue"] - by_hand["average"]) / by_hand["spread"] * by_hand["weight"]
save(by_hand.round(3), "06_by_hand")
check("careful thief", "regression score: all points and the start value added up", round(float(by_hand["points"].sum() + regression[-1].intercept_[0]), 6),
      round(float(careful_score(regression, one)[0]), 6))
silent = pd.DataFrame({"earlier_logins": [0, 1]} | {clue: [5.0, 5.0] for clue in CLUES})
check("careful thief", "silent at a first login, not at a second", [1.0, 0.0],
      np.isneginf(careful_score(regression, silent)).astype(float).tolist())

# %% [markdown]
# *"points" is how much each clue adds to the score of one simulated copycat: distance from the average, in spreads, times the weight.*

# %%
assert set(table["kind"]) == {"honest", *TRAINING_KINDS}  # no hidden thief
assert not set(training_honest["user"]) & set(aside_people)
assert training_table(training_honest, data, SEED).equals(table)
for method, (train, _) in METHODS.items():  # the same seed gives the same model
    assert np.array_equal(careful_score(train(table, CHOSEN[method]), practice_honest), careful_contest[method](practice_honest))
