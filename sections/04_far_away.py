# %% [markdown]
# # 4. Specialist 1: the far-away thief
#
# ## How methods are compared
# A method that raises an alarm for everybody catches every thief and annoys every customer. So all methods get the same limit: the
# **alarm line** is the lowest score that lets at most 1% of honest logins above it. Only a score **above** the line is an
# alarm. In a competition the line is drawn on the honest logins of the same months, so that all methods stop exactly as many. The finished
# model gets its lines from an earlier month (section 7), as in real life.


# %%
def alarm_line(honest_scores, share):
    """The lowest score with at most this share of honest logins above it."""
    ordered = np.sort(np.asarray(honest_scores))
    return ordered[int(np.ceil((1 - share) * len(ordered) - 1e-9)) - 1]


def x_of_y(caught):
    return f"{int(np.sum(caught))} of {len(caught)}"


def compare(methods, honest_clues, thieves, share):
    """One row for each method: marked thefts as 'x of y', simulated thieves as a share. `thieves` holds a table of clues for each kind."""
    rows = {}
    for name, score in methods.items():
        line = alarm_line(score(honest_clues), share)
        caught = {kind: score(clues) > line for kind, clues in thieves.items()}
        rows[name] = {"honest stopped": round(float(np.mean(score(honest_clues) > line)), 4)} | {
            kind: x_of_y(found) if kind == "marked thefts" else round(float(np.mean(found)), 3) for kind, found in caught.items()}
    return pd.DataFrame.from_dict(rows, orient="index")


check("scoring", "the line for 2% of 100 logins with scores 1 to 100", 98.0, float(alarm_line(range(1, 101), 0.02)))
check("scoring", "with many equal scores no more than the limit is stopped", 0.0, float(np.mean(np.ones(10) > alarm_line(np.ones(10), 0.2))))


def practice_thieves(honest_logins, kinds, seed):
    """Clues of new simulated thieves in the place of these honest logins."""
    return {f"{kind} (simulated)": clues_for(make_thieves(kind, honest_logins, data, 5_000, seed), data) for kind in kinds}


in_practice, is_theft = logins["period"] == "test", logins["theft"]
practice_logins = logins[drawn_and_honest & in_practice]
practice_honest = clues_of_logins.loc[practice_logins.index]
practice = {"marked thefts": clues_of_logins[is_theft & in_practice]} | practice_thieves(practice_logins, TRAINING_KINDS, SEED + 1)

# %% [markdown]
# ## The two competitors
# Both get the same two clues, `rare_country` and `rare_network`. Neither uses marks of thefts.
#
# * **The simple rule** adds them up. Because each clue is $-\ln$ of a share, adding means: how rare are this country *and* this network?
# * **K-means** learns $k$ groups of normal logins. The score of a login is the distance to the nearest group centre, so a login far from
#   all groups is odd. Both clues are first put on one scale. $k$ is chosen on the people kept aside, from 2, 5, 10 and 20.
#
# **Fixed before looking:** k-means wins only if it catches more simulated far-away thieves *and* at least three more marked thefts
# in the practice months. Otherwise the simpler one is kept.

# %%
import warnings

from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def simple_rule(clues):
    return clues["rare_country"].to_numpy() + clues["rare_network"].to_numpy()


def train_kmeans(clues, k, seed):
    return make_pipeline(StandardScaler(), KMeans(k, n_init=5, random_state=seed)).fit(clues[FAR_AWAY_CLUES])


def distance_to_group(model, clues):
    return model.transform(clues[FAR_AWAY_CLUES]).min(axis=1)


is_aside = logins["user"].isin(aside_people)
in_learning = (logins["period"] == "learn") & (logins["group"] == "drawn")
kmeans_training = clues_of_logins[in_learning & ~is_aside]  # all successful logins, without looking at marks
aside_logins = logins[in_learning & is_aside & logins["honest"]]
aside_honest = clues_of_logins.loc[aside_logins.index]
aside = practice_thieves(aside_logins, TRAINING_KINDS, SEED + 2)

groups_tried = compare({k: lambda clues, model=train_kmeans(kmeans_training, k, SEED): distance_to_group(model, clues)
                        for k in (2, 5, 10, 20)}, aside_honest, aside, 0.01).rename_axis("groups")
save(groups_tried, "04_groups")
K = int(groups_tried["far-away (simulated)"].idxmax())
print(f"chosen: {K} groups")

# %% [markdown]
# *Learning months, people kept aside, 1% of honest logins stopped. The row with the most far-away thieves is chosen.*

# %%
kmeans_models = {seed: train_kmeans(kmeans_training, K, seed) for seed in range(5)}
contest = {"simple rule": simple_rule} | {
    f"k-means, start {seed}": lambda clues, model=model: distance_to_group(model, clues) for seed, model in kmeans_models.items()}
far_away_results = pd.concat({f"{share:.1%}": compare(contest, practice_honest, practice, share) for share in (0.01, 0.003)},
                             names=["limit", "method"])
save(far_away_results, "04_contest")

# %% [markdown]
# *Practice months (September to November). The practice months were seen by earlier versions. The smaller limit is shown because the
# three specialists share the 1%. K-means starts at random, so five starts are shown.*

# %%
at_limit = far_away_results.loc["1.0%"].assign(thefts=lambda table: table["marked thefts"].str.split().str[0].astype(int))
middle = at_limit.iloc[1:].median(numeric_only=True)
kmeans_wins = (middle["far-away (simulated)"] > at_limit.loc["simple rule", "far-away (simulated)"]
               and middle["thefts"] >= at_limit.loc["simple rule", "thefts"] + 3)
far_away_score = contest["k-means, start 0"] if kmeans_wins else simple_rule
print("kept as specialist 1:", "k-means" if kmeans_wins else "the simple rule")

# %% [markdown]
# ## Does a rarer login always get a higher score?
# Made-up logins get rarer in 100 small steps, from the most common to the rarest values. A good score never falls on the way.

# %%
steps = pd.DataFrame({clue: np.linspace(clues_of_logins[clue].min(), clues_of_logins[clue].max(), 100) for clue in FAR_AWAY_CLUES})
falls = {name: int((np.diff(score(steps)) < 0).sum()) for name, score in contest.items()}
save(pd.Series(falls, name="steps where the score falls, of 99").to_frame(), "04_falls")
figure, axis = plt.subplots(figsize=(7, 3.5))
axis.plot(simple_rule(steps) / simple_rule(steps).max(), label="simple rule")
axis.plot(contest["k-means, start 0"](steps) / contest["k-means, start 0"](steps).max(), "--", label="k-means")
axis.set(xlabel="step, from common to rare (made-up logins)", ylabel="score, highest = 1", title="Does the score rise when a login gets rarer?")
axis.legend()
save(figure, "04_falls")

# %% [markdown]
# *K-means falls whenever the made-up login comes closer to one of its group centres. The rule never falls.*

# %%
two = pd.DataFrame({"rare_country": [-np.log(0.01)], "rare_network": [-np.log(0.001)]})
check("far-away thief", "rule: country used by 1 in 100, network by 1 in 1,000: 4.605 + 6.908", 11.513, round(float(simple_rule(two)[0]), 3))
corners = pd.DataFrame({"rare_country": [0, 0, 10, 10], "rare_network": [0, 2, 0, 2]}, dtype=float)
toy_model = make_pipeline(KMeans(2, n_init=5, random_state=SEED)).fit(corners)
check("far-away thief", "k-means: groups around (0, 1) and (10, 1), login at (3, 5): root of 9 + 16", 5.0,
      float(distance_to_group(toy_model, pd.DataFrame({"rare_country": [3.0], "rare_network": [5.0]}))[0]))
