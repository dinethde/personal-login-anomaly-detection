# %% [markdown]
# # 6. Two simpler scores to compare with
#
# The autoencoder is only worth its trouble if it beats something simpler. I use two simpler scores.
#
# ## The Freeman score
# This is the score of Freeman et al. (2016). It only counts, so it learns nothing. For each of the five values of a login it asks
# how common the value is for everyone ($P$) and for this user ($s$), and adds up the results:
#
# $$\text{score} = \sum \ln\frac{P}{s} \qquad\qquad
# s = \begin{cases} \frac{c}{N} \left(1 - \frac{M}{N + M}\right) & \text{value seen before} \\ \frac{1}{N + M} & \text{new value} \end{cases}$$
#
# $N$ is the number of the user's earlier logins, $c$ is how many of them had this value, and $M = 2$. **A high score means
# surprising.** This is only a part of the full score (Freeman et al., 2016, p. 3), so it is weaker than theirs:
#
# * **How likely an attack is from each value.** They filled this with a reputation system that knows abusive addresses. I have none,
#   so I treat it as equal for every login.
# * **How likely each user is to be attacked.** Equal for all users, which they also call reasonable.
# * **How often each user logs in.** I left this out. In the training months, adding it caught fewer naive and VPN attacks and no
#   more targeted ones.

# %%
FREEMAN_M = 2  # Freeman's assumed number of unseen values; not the same thing as the m of my own blend


def freeman_share(count, total):
    """The user's smoothed share s of a value they used `count` times in `total` earlier logins."""
    seen = (count / np.maximum(total, 1)) * (1 - FREEMAN_M / (total + FREEMAN_M))
    return np.where(count > 0, seen, 1 / (total + FREEMAN_M))


def freeman_score(events):
    """The Freeman score of each login or attack, from the user's earlier logins only."""
    total = count_before(events, past_logins_all)
    score = np.zeros(len(events))
    for column in VALUES:
        count = count_before(events, past_logins_all, column)
        score += np.log(share_for_everyone(events, column) / freeman_share(count, total))
    return score


# %% [markdown]
# **Checks.** First a worked example with made-up numbers: 18 earlier logins, all on Firefox. Then real training logins against a
# slow recount.

# %%
assert np.isclose(0.09 / freeman_share(18, 18), 0.1)  # Firefox, the usual browser
assert np.isclose(0.40 / freeman_share(0, 18), 8)  # Chrome, new and common
assert np.isclose(0.01 / freeman_share(0, 18), 0.2)  # a rare new browser: the weak spot
assert np.isclose(freeman_share(0, 0), 1 / FREEMAN_M)  # no earlier login
assert np.isclose(freeman_share(1, 18), freeman_share(0, 18))  # used once counts the same as never


def slow_freeman(login):
    """The Freeman score of one login, written out the long way."""
    earlier = logins[(logins["user"] == login["user"]) & (logins["time"] < login["time"])]
    total, score = len(earlier), 0.0
    for column in VALUES:
        count = sum(value == login[column] for value in earlier[column])
        if count > 0:
            share = (count / total) * (1 - FREEMAN_M / (total + FREEMAN_M))
        else:
            share = 1 / (total + FREEMAN_M)
        score += np.log(share_for_everyone(login.to_frame().T, column)[0] / share)
    return score


checked = logins[logins["part"] != ""].sample(200, random_state=SETTINGS["seed"])
assert np.allclose(freeman_score(checked), [slow_freeman(login) for _, login in checked.iterrows()])
print("the Freeman score of 200 random training logins matches a slow recount")

# %% [markdown]
# **What the formula does at the edges.**
#
# * **The weak spot.** A new value gets $s = 1/(N+M)$ however rare it is. If it is also rare for everyone, $P$ is small and the
#   score is **low**: a rare new browser can look safer than a common new one.
# * **No earlier login.** Every $s$ is $1/M$, so the score is the sum of $\ln(M \cdot P)$. It then says nothing about the user, and
#   a login with rarer values scores *lower*. So it cannot be expected to flag a first login.
# * **Used once.** A value seen once has the same $s$ as a new one, $1/(N+M)$.

# %% [markdown]
# ## Logistic regression
# This one does learn from attacks. It gives each clue of version C a weight, adds them up, and is taught to give normal logins a
# low total and attacks a high one. There are far fewer attacks than normal logins, so both kinds are made to weigh the same.
#
# **This comparison is not fair to the autoencoder.** Logistic regression has seen attacks built the same way as the test attacks.
# The autoencoder has never seen an attack.

# %%
import warnings  # noqa: E402

from sklearn.linear_model import LogisticRegression  # noqa: E402 - imported where it is first used


class LogisticBaseline:
    """A trained logistic regression, with the scaling it was trained with."""

    def __init__(self, names, average, spread, model):
        self.names, self.average, self.spread, self.model = names, average, spread, model

    def scale(self, clues):
        return (clues[self.names] - self.average) / self.spread

    def score(self, clues):
        """High = looks like an attack. The total before it is squeezed into 0 to 1, so very sure cases do not all tie at 1."""
        return self.model.decision_function(self.scale(clues))

    @property
    def weights(self):
        """One row per clue, the largest first. Above 0 pushes towards "attack"."""
        table = pd.DataFrame({"weight": self.model.coef_[0]}, index=pd.Index(self.names, name="clue"))
        return table.sort_values("weight", key=abs, ascending=False)


def train_logistic(clues_normal, clues_attack, settings=None):
    settings = SETTINGS if settings is None else settings
    names = VERSIONS["C"]
    average = clues_normal[names].mean()
    spread = clues_normal[names].std().replace(0, 1)  # a clue that never varies must not divide by zero
    model = LogisticRegression(C=settings["logistic"]["strength"], class_weight="balanced", max_iter=1000)
    baseline = LogisticBaseline(names, average, spread, model)
    clues = pd.concat([clues_normal, clues_attack])
    is_attack = np.repeat([0, 1], [len(clues_normal), len(clues_attack)])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)  # the newest sklearn renames C, older ones only know C
        model.fit(baseline.scale(clues), is_attack)
    return baseline


# %% [markdown]
# It learns from the normal "fit" logins and from simulated attacks on the same users in the training months, all three types
# together. No test login or test attack is used. The table shows the weight of each clue. Related clues share their weight, so one weight should not be
# read on its own.

# %%
normal_fit = logins[logins["part"] == "fit"]
simulated = pd.concat([make_attacks(kind, "train", SETTINGS["seed"], users_of("fit")) for kind in KINDS], ignore_index=True)
logistic = train_logistic(all_clues(normal_fit), all_clues(simulated))
print(f"logistic regression learned from {len(normal_fit):,} normal logins and {len(simulated):,} simulated attacks")
save_table(logistic.weights.round(3), "06_logistic_weights")
