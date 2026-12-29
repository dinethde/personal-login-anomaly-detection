# %% [markdown]
# # 9. The exam
# **The rules were fixed and saved before the exam months were opened:**
#
# * Only main people are judged: 10 or more honest logins in the learning months.
# * Five repeats, each with new training logins, new training thieves and new exam thieves.
# * The measure is the share of simulated copycats caught when exactly 1% of the honest logins raise an alarm. 5% is a second view.
# * **Logistic regression wins only if it catches more copycats than the rival, the better network score, in all five repeats.**
#   It loses if it catches fewer in all five. Anything else is a tie.
#
# The same code first ran on the practice months, September to November. Version 1 of this project already saw those months, so they are not
# a fresh test.

# %%
SEEDS = [1, 2, 3, 4, 5]
ALLOWANCES = [0.01, 0.05]
LABELS = {"practice": "practice months, already seen in version 1", "exam": "exam months"}
PERIODS = ["practice", "exam"] if OPEN_EXAM else ["practice"]


def train_methods(seed):
    clues, is_thief = training_data(seed)
    return methods_with(
        train_regression(clues, is_thief, MODEL_CLUES, STRENGTH),
        train_tree(clues, is_thief, MODEL_CLUES, DEPTH),
    )


def scores_of(methods, clues):
    return pd.DataFrame({name: score(clues) for name, score in methods.items()})


def sit_exam(period, seed):
    """One repeat: the scores of every method for the honest logins and for each kind of simulated thief."""
    honest = judged_logins(period, OPEN_EXAM)
    scores = {"honest": scores_of(trained[seed], clues_of_logins.loc[honest.index]).assign(user=honest["user"])}
    for kind in KINDS:
        thieves = make_thieves(kind, honest, 5_000, seed)
        scores[kind] = scores_of(
            trained[seed], build_clues(thieves, history, everyone)
        ).assign(user=thieves["user"])
    return scores


def catch_table(scores):
    """Catch rate for each allowance, method and simulated thief."""
    return pd.DataFrame(
        {
            (allowance, method): {
                f"{kind} (simulated)": catch_rate(scores["honest"][method], scores[kind][method], allowance)
                for kind in KINDS
            }
            for allowance in ALLOWANCES
            for method in METHODS
        }
    ).T.rename_axis(["false alarms", "method"])


def verdict(ours, rival):
    """The win rule, for the five catch rates of two methods."""
    more, fewer = np.asarray(ours) > np.asarray(rival), np.asarray(ours) < np.asarray(rival)
    return "win" if more.all() else "loss" if fewer.all() else "tie"


assert [
    verdict([2, 2], [1, 1]), verdict([1, 1], [2, 2]), verdict([2, 1], [1, 1]), verdict([2, 1], [1, 2])
] == ["win", "loss", "tie", "tie"]
trained = {seed: train_methods(seed) for seed in SEEDS}
exam_scores = {(period, seed): sit_exam(period, seed) for period in PERIODS for seed in SEEDS}
catches = pd.concat(
    {key: catch_table(scores) for key, scores in exam_scores.items()}, names=["period", "repeat"]
)
catches.to_csv(OUTPUTS / "09_every_repeat.csv")
for period in PERIODS:
    print(f"{period}:", ", ".join(f"{len(rows):,} {kind}" for kind, rows in exam_scores[period, 1].items()))

# %% [markdown]
# ## The main result: simulated copycats at 1% false alarms
# Each row is one repeat. The win rule compares the columns of logistic regression and the network score, row by row.

# %%
PAIRS = [("logistic regression", RIVAL), ("decision tree", RIVAL), ("logistic regression", "decision tree")]


def main_result(period):
    five = catches.xs((period, 0.01), level=["period", "false alarms"])["copycat (simulated)"]
    five = five.unstack("method")[list(METHODS)]
    print(LABELS[period])
    for ours, rival in PAIRS:
        print(f"   {ours} against {rival}: {verdict(five[ours], five[rival])}")
    save(five.round(4), f"09_copycats_{period}")


for period in PERIODS:
    main_result(period)

# %% [markdown]
# *First the practice months, then the exam. In the exam, logistic regression caught more simulated copycats than the network score in
# all five repeats. The decision tree caught more than both.*
#
# ## All four simulated thieves
# The average of the five repeats. The home-network copycat was held back from training and from all choices.

# %%
for period in PERIODS:
    average = catches.loc[period].groupby(["false alarms", "method"], sort=False).mean()
    save(average.round(3), f"09_all_thieves_{period}")
    save(
        draw_catches(
            average.loc[0.01], f"Caught at 1% false alarms, average of five repeats\n({LABELS[period]})"
        ),
        f"09_all_thieves_{period}",
    )

# %% [markdown]
# *Every method finds almost all easy simulated thieves. On the held-back home-network copycat of the exam months, logistic regression
# caught the most at 1%, and the tree fell behind the network score. This thief always uses a network that is new for the victim, so its column cannot be
# compared directly with the ordinary copycat's.*
#
# ## More or fewer false alarms
# The choice of 1% is a choice. This chart shows the first repeat for every allowance up to 10%.

# %%
for period in PERIODS:
    figure, axis = plt.subplots(figsize=(7, 4))
    allowances, first = np.linspace(0.002, 0.10, 50), exam_scores[period, 1]
    for method in METHODS:
        axis.plot(
            allowances * 100,
            [catch_rate(first["honest"][method], first["copycat"][method], share) for share in allowances],
            label=method,
        )
    axis.axvline(1, color="black", linestyle=":", linewidth=1)
    axis.set(
        xlabel="honest logins that raise an alarm (%)",
        ylabel="simulated copycats caught",
        ylim=(0, 1),
        title=LABELS[period],
    )
    axis.legend(fontsize=8)
    save(figure, f"09_allowances_{period}")

# %% [markdown]
# *First the practice months, then the exam: the share of simulated copycats caught (upwards) for each share of honest logins that may raise
# an alarm (to the right). Higher is better. In the exam months the tree leads only up to about 1.6%. After that logistic regression stays ahead.*
#
# ## How much is luck?
# The five repeats share the same honest logins, so they show only part of the luck. Here the people of the first repeat are drawn again
# 500 times, each time with all their logins. The range holds the middle 95% of the results. It is not part of the win rule.


# %%
def redraw_people(scores, methods, draws=500):
    """Copycat catch rates at 1% when the people are drawn again, with replacement."""
    people = np.unique(scores["honest"]["user"])
    honest_at, thief_at = (np.searchsorted(people, scores[kind]["user"]) for kind in ("honest", "copycat"))
    rng, results = np.random.default_rng(SEED), []
    for _ in range(draws):
        times = np.bincount(rng.integers(len(people), size=len(people)), minlength=len(people))
        honest = np.repeat(np.arange(len(honest_at)), times[honest_at])
        thieves = np.repeat(np.arange(len(thief_at)), times[thief_at])
        results.append(
            {
                m: catch_rate(
                    scores["honest"][m].to_numpy()[honest], scores["copycat"][m].to_numpy()[thieves], 0.01
                )
                for m in methods
            }
        )
    return pd.DataFrame(results)


for period in PERIODS:
    redrawn = redraw_people(exam_scores[period, 1], [RIVAL, "logistic regression", "decision tree"])
    redrawn["logistic regression minus rival"] = redrawn["logistic regression"] - redrawn[RIVAL]
    redrawn["logistic regression minus tree"] = redrawn["logistic regression"] - redrawn["decision tree"]
    save(
        redrawn.quantile([0.025, 0.5, 0.975]).T.set_axis(["low", "middle", "high"], axis=1).round(3),
        f"09_luck_{period}",
    )


# %% [markdown]
# *Shares of simulated copycats caught, and differences between two methods. In the exam months, neither range of differences includes 0:
# logistic regression is above the rival, and below the tree. In the practice months, the first of these two ranges does include 0.*
