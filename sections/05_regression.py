# %% [markdown]
# # 5. The main method: logistic regression
# Logistic regression gives each clue a **weight**, multiplies, and adds everything up. A high total means "looks like a thief".
# Training finds the weights with the lowest log loss, which punishes confident wrong answers most, plus a penalty on large weights.
#
# $$p = \frac{1}{1 + e^{-(b + w_1 x_1 + \dots + w_{16} x_{16})}}$$
#
# Each $x$ is one clue, each $w$ its weight, and $b$ one fixed number. The answer $p$ lies between 0 (honest) and 1 (thief).
#
# * **Training data:** the honest training logins, and as many simulated thieves: a third each of easy, same country and copycat.
# * **One scale:** each clue is first turned into "how far from the average", so that the weights can be compared.
# * **Two settings are tried:** the strength $C$ (a small $C$ keeps the weights small, which protects against learning by heart), and
#   with or without the IP clue. The choice is made on the people kept aside, by copycats caught at 1% false alarms.

# %%
import warnings

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# scikit-learn 1.10 renames C to alpha. C still works there, and it is the only name older versions know
warnings.filterwarnings("ignore", message=".*'?C'? was deprecated", category=FutureWarning)
WITH_IP = [*CLUES, "new_ip"]


def training_data(seed):
    """Clues of honest training logins and of as many simulated thieves, and which of them are thieves."""
    honest = pick_training_logins(seed)
    thieves = [make_thieves(kind, honest, len(honest) // 3, seed) for kind in TRAINING_KINDS]
    clues = build_clues(pd.concat([honest, *thieves], ignore_index=True), history, everyone)
    return clues, np.arange(len(clues)) >= len(honest)


def train_regression(clues, is_thief, names, strength):
    model = make_pipeline(StandardScaler(), LogisticRegression(C=strength, max_iter=2_000))
    return model.fit(clues[names], is_thief)


train_clues, train_is_thief = training_data(SEED)
print(f"{(~train_is_thief).sum():,} honest logins and {train_is_thief.sum():,} simulated thieves to learn from")

tried = {}
for label, names in {"15 clues": CLUES, "15 clues + new IP": WITH_IP}.items():
    for strength in (0.001, 0.01, 0.1, 1, 10):
        model = train_regression(train_clues, train_is_thief, names, strength)
        tried[label, strength] = catches_on_aside(lambda clues: model.decision_function(clues[names]))
tried = pd.DataFrame(tried).T.rename_axis(["clues", "strength C"])
save(tried.round(3), "05_settings")
best_clues, STRENGTH = tried["copycat (simulated)"].idxmax()
MODEL_CLUES = WITH_IP if "IP" in best_clues else CLUES
print(f"chosen: {best_clues}, C = {STRENGTH}")

# %% [markdown]
# *Caught at 1% false alarms, learning months, people kept aside. The row with the most simulated copycats is chosen.*
#
# ## What did it learn?
# The chart shows the weight of each clue. Towards "thief" push: a new address, a country that is unusual for the person and a
# network that is unusual for the person. "Rare for everyone" pushes the other way. The reason: a rare value that this person *always* uses, such as a
# foreigner's home country, is no sign of a thief. So the two work against each other. For the network, one more point of surprise adds 0.59 and one more point of rarity takes away 0.27.
# For the country they nearly cancel: +1.00 and -1.18. That is a weakness, and Part D shows what it costs.
#
# Two cautions. Related clues share their weight, so one weight should not be read on its own. And two of the three kinds of simulated thief used in
# training only target people from Norway, which probably makes rare countries look safer than they are.

# %%
regression = train_regression(train_clues, train_is_thief, MODEL_CLUES, STRENGTH)
weights = pd.Series(regression[-1].coef_[0], index=MODEL_CLUES).sort_values()
figure, axis = plt.subplots(figsize=(7, 5))
axis.barh(weights.index, weights, color=np.where(weights > 0, "#c0504d", "#4f81bd"))
axis.axvline(0, color="black", linewidth=0.8)
axis.set(
    xlabel="weight (clues on one scale)",
    title="Logistic regression: what pushes towards 'thief' (red) or 'honest' (blue)",
)
save(figure, "05_weights")
save(weights.sort_values(key=abs, ascending=False).round(2).to_frame("weight"), "05_weights")

# %% [markdown]
# *The same weights as numbers. A weight near 0 means that the clue adds little beyond the others. The new address has the largest weight, but it
# adds little at the 1% line, because about a quarter of honest logins also have a new one.*

# %%
assert not set(training_logins["user"]) & set(aside_people)
assert training_logins["time"].max() < pd.Timestamp("2020-09-01")
again = train_regression(*training_data(SEED), MODEL_CLUES, STRENGTH)
assert np.allclose(again[-1].coef_, regression[-1].coef_)  # the same seed gives the same weights
first = train_clues[MODEL_CLUES].iloc[[0]]
on_one_scale = (first.iloc[0] - regression[0].mean_) / regression[0].scale_
by_hand = (on_one_scale * regression[-1].coef_[0]).sum() + regression[-1].intercept_[0]
assert np.isclose(by_hand, regression.decision_function(first)[0])  # the score is only: scale, multiply, add up
