# Appendix 1: the extra look at the first repeat (shown, not run)

I made this look after the exam. It changed no setting and no result. The code of the notebook was locked before the exam, so this script is shown here and is not one of its cells. It runs after section 11. "Tie" means a login exactly on the alarm line: the main tables share ties out, this script leaves them out.

```python
# First repeat only. Uses the results that sections 1 to 11 already made
honest = judged_logins("exam", True)
copycats = build_clues(make_thieves("copycat", honest, 5_000, 1), history, everyone)
nothing_new = copycats[[f"new_{value}" for value in VALUES]].sum(axis=1) == 0
print(f"copycats with nothing new: {nothing_new.mean():.1%}")

scores = exam_scores["exam", 1]
on_new_network = (copycats["new_network"] == 1).to_numpy()
for name in ["network score, new", "logistic regression", "decision tree"]:
    line = alarm_line(scores["honest"][name], 0.01)
    above = np.asarray(scores["copycat"][name]) > line  # logins that tie at the line are not counted here
    asked = honest.loc[np.asarray(scores["honest"][name]) > line, "user"].nunique()
    print(
        f"{name}: caught {above.mean():.1%}, on a new network {above[on_new_network].mean():.1%},",
        f"honest people asked {asked} of {honest['user'].nunique()}",
    )

# How much does the score change when one clue rises by one point?
one_login = clues_of_logins.iloc[[0]]
score = trained[1]["logistic regression"]
for clue in ["surprise_country", "rare_country"]:
    raised = one_login.assign(**{clue: one_login[clue] + 1})
    print(f"one more point of {clue}: {np.ravel(score(raised))[0] - np.ravel(score(one_login))[0]:+.2f}")

# The marked thefts that the network score caught and logistic regression missed
thefts = logins[(logins["period"] == "practice") & logins["theft"]]
theft_scores = scores_of(trained[1], clues_of_logins.loc[thefts.index])
lines = {name: alarm_line(exam_scores["practice", 1]["honest"][name], 0.01) for name in theft_scores}
missed = (theft_scores["logistic regression"] <= lines["logistic regression"]) & (
    theft_scores["network score, new"] > lines["network score, new"]
)
table = thefts.loc[np.asarray(missed), ["earlier_logins"]].assign(
    new_country=clues_of_logins["new_country"], score=theft_scores["logistic regression"][np.asarray(missed)]
)
print(f"alarm line: {lines['logistic regression']:.2f}")
print(table.sort_values("score").round(2).to_string(index=False))
```

What it printed on 30 December 2026:

```text
copycats with nothing new: 37.8%
network score, new: caught 50.7%, on a new network 81.4%, honest people asked 368 of 6675
logistic regression: caught 54.2%, on a new network 87.1%, honest people asked 375 of 6675
decision tree: caught 54.0%, on a new network 86.8%, honest people asked 301 of 6675
one more point of surprise_country: +0.95
one more point of rare_country: -1.13
alarm line: 2.81
 earlier_logins  new_country  score
            3.0          0.0  -2.53
            3.0          0.0  -1.92
            3.0          1.0   2.27
            1.0          1.0   2.36
            2.0          1.0   2.39
            1.0          1.0   2.49
            2.0          1.0   2.53
            0.0          1.0   2.64
            2.0          1.0   2.76
```
