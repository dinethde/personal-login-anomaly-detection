# %% [markdown]
# # 7. Following one login from start to end
# Here is one honest login, and one simulated copycat who takes its place: the same person at the same moment. Both are followed from
# the raw row to the decision. The person was kept aside, so neither model has seen them. I show the first pair where the thief is caught and the honest
# login passes, and where the person already knew the honest login's network. Nearly half of the simulated copycats are not caught.

# %%
regression_score = METHODS["logistic regression"]
LINE = alarm_line(regression_score(aside_clues["honest"]), 0.01)
honest_moments = aside_logins.reset_index().set_index(["user", "time"])["index"]
copycats = aside["copycat"]
# the honest login each copycat replaces
twins = honest_moments.loc[list(zip(copycats["user"], copycats["time"]))].to_numpy()
twin_clues = aside_clues["honest"].loc[twins]
caught, passes = regression_score(aside_clues["copycat"]) > LINE, regression_score(twin_clues) <= LINE
clear = caught & passes & (twin_clues["new_network"].to_numpy() == 0)
shown = np.flatnonzero(clear)[0]  # the first copycat that is caught while the honest login passes
thief, twin = copycats.iloc[[shown]], aside_logins.loc[[twins[shown]]]
pair_clues = pd.concat(
    [aside_clues["honest"].loc[[twins[shown]]], aside_clues["copycat"].iloc[[shown]]], ignore_index=True
)

raw_row = raw[(raw["user"] == twin["user"].iloc[0]) & (raw["time"] == twin["time"].iloc[0])].iloc[0]
save(
    pd.DataFrame(
        {
            "honest, raw": raw_row[["time", "user", "ip", *VALUES]],
            "honest, cleaned": twin.iloc[0][["time", "user", "ip", *VALUES]],
            "copycat (simulated)": thief.iloc[0][["time", "user", "ip", *VALUES]],
        }
    ),
    "07_rows",
)

# %% [markdown]
# *The simulated copycat has the same country and kind of device as the person. Its network and address differ.*

# %%
before = logins[(logins["user"] == twin["user"].iloc[0]) & (logins["time"] < twin["time"].iloc[0])]
print(f"{len(before)} earlier logins. Networks used: {before['network'].value_counts().to_dict()}")
scaled = (pair_clues[MODEL_CLUES] - regression[0].mean_) / regression[0].scale_
points = (scaled * regression[-1].coef_[0]).T.set_axis(["honest login", "copycat (simulated)"], axis=1)
steps = pd.concat(
    [
        pair_clues[MODEL_CLUES].T.set_axis(["honest: clue", "copycat: clue"], axis=1),
        points.add_suffix(": points"),
    ],
    axis=1,
)
save(steps.round(2), "07_clues_and_points")
totals = points.sum() + regression[-1].intercept_[0]
assert np.allclose(totals, regression_score(pair_clues))
for name, total in totals.items():
    print(f"{name}: score {total:.2f}, alarm line {LINE:.2f}: {'ALARM' if total > LINE else 'let in'}")

# %% [markdown]
# *Each clue is put on one scale and multiplied by its weight. That gives its points. All points, plus one fixed number from training,
# make the score. Above the alarm line, the person is asked for more proof.*

# %%
figure, axis = plt.subplots(figsize=(8, 5))
points.plot.barh(ax=axis, color=["#4f81bd", "#c0504d"], width=0.8)
axis.axvline(0, color="black", linewidth=0.8)
axis.set(xlabel="points towards 'thief'", ylabel="", title="Why one login passes and the other raises an alarm")
save(figure, "07_points")

# %% [markdown]
# *The bars show which clues make the difference between the honest login (blue) and the simulated copycat (red). "rare country" pushes both
# towards "thief", although Norway is common, because that weight is negative. Read it together with "surprise country", which pushes both back.*
#
# **The same simulated copycat, down the decision tree in words:**

# %%
def follow_tree(tree, clues):
    """Prints every question the tree asks about one login, with the answer."""
    nodes, at = tree.tree_, 0
    while nodes.children_left[at] != -1:
        clue, limit = tree.feature_names_in_[nodes.feature[at]], nodes.threshold[at]
        yes = clues[clue].iloc[0] <= limit
        print(f"Is {clue} at most {limit:.2f}? It is {clues[clue].iloc[0]:.2f}: {'yes' if yes else 'no'}")
        at = nodes.children_left[at] if yes else nodes.children_right[at]
    share = nodes.value[at][0][1]
    print(f"This leaf holds {share:.0%} simulated thieves")
    return share


assert np.isclose(follow_tree(tree, pair_clues.iloc[[1]]), tree_score(tree, pair_clues.iloc[[1]])[0])
