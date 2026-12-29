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
# surprising.** The full score also asks how likely an attack is from each value and against each user. I have no attack history to
# fill those parts, so I treat them as equal for every login.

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
