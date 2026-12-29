# Decisions, locked before the exam

Written on 30 December 2026, after the practice run and before any method was scored on December to February.

## The exam rules
- **Main group:** people with 10 or more logins in the learning months. Newer people are shown separately.
- **Settings** are chosen on 20% of the main people, who never train a model, using the learning months only.
- **The rival** is the better of two network scores on those same people: version 1's, and the new "surprise" clue.
- **The measure:** the share of copycats caught when exactly 1% of honest logins raise an alarm. 5% is a second view. Ties are shared out.
- **Five repeats,** each with new thieves and new training.
- **The win rule:** logistic regression wins only if it catches more copycats than the rival at 1% in **all five** repeats. Anything else is a tie or a loss.
- **Luck:** the repeats share the same honest logins, so one repeat is also redrawn 500 times by person, to show a range. It is not part of the win rule.

## What the rules chose on the people kept aside
| Setting | Chosen | Tried |
|---|---|---|
| Rival | the new network score (49.1% of copycats) | the old one (40.7%) |
| Clues | the 15 clues and "new IP address" | without it: 53.5% instead of 53.6%, so the gain is tiny |
| Logistic regression, C | 10 | 0.001 to 10. From 0.1 upwards all are within 0.2 points |
| Decision tree, depth | 5 | 2 to 5 |

## Small choices the plan left open
- P, the share among others, gets one pretend login with the value and one without it. So it is never exactly 0 or 1.
- A person's history holds all their successful logins, also bad ones: a real service would not know.
- Logistic regression's strength is given as `C`, not `alpha`, so that the notebook also runs on scikit-learn before 1.10.
- Up to 5,000 simulated thieves of each kind per repeat.
- The autoencoder was dropped by the owner: it is discussed in Part B but not built.

## What was already seen
- **September to November:** version 1's results on these months were known. They are the practice months, and nothing was chosen on them.
- **An early trial on 30 December** used the learning months only and was deleted. On people kept aside, copycats caught at 1% were: decision tree about 59%,
  logistic regression about 47%, network score about 42%, checklist 0%.
- **Practice run:** logistic regression beat the rival in all five repeats, but by less than 1.2 points each time. The tree beat both by 7 points or more. After it, only the layout of the code, charts and captions changed.
- **December to February:** rows were counted. No method was scored.
