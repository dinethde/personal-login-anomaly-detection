# S2.8: Tuning on the training months

29 Dec 2026. No login or attack of the test months was used. Every try is in `tuning.csv`; `tune.py` makes it again.

## How
- **Tries:** 12 for each version: middle layer of 2, 4 or 8, learning rate 0.001 or 0.003, patience 5 or 15. Three seeds each (11, 12,
  13), so 108 trainings. Batch 256, at most 120 rounds. Logistic regression: 4 strengths.
- **Judged on:** the normal logins of the "tune" users and simulated attacks on the same users. The number is the share caught at 5%
  false alarms, averaged over the three types of attack and the three seeds.
- **Rule, written before the first try:** take the best average. If others are within 0.02 of it, take the simplest one.

## Result
| Version | Middle layer | Learning rate | Patience | Average | Starting setting | Best try |
|---|---|---|---|---|---|---|
| A | 2 | 0.001 | 5 | 0.377 | 0.262 | 0.390 |
| B | 8 | 0.003 | 5 | 0.425 | 0.379 | 0.425 |
| C | 4 | 0.001 | 5 | 0.522 | 0.437 | 0.522 |

The starting setting was a middle layer of 8, learning rate 0.001 and patience 5. For logistic regression all four strengths gave
0.800 to 0.802, so the strongest pull towards small weights, 0.01, was taken.

## What to remember
- These averages are a little too good, because the same logins were used to choose and to measure. The test months give the real answer.
- Tuning raised every version, by 0.05 to 0.12. On average C is ahead of B, and B of A. On targeted attacks alone B (0.12) is behind
  A (0.36) and C (0.26).
- The seed still matters: with the chosen settings A ranged from 0.29 to 0.43, B from 0.38 to 0.48, C from 0.49 to 0.55.
- 40 of the 108 trainings were still running at round 120. With the chosen settings it was one of three for A and one of three for
  C, so those two may not have been finished.
- The "tune" logins also decide when training stops. Both uses are choices made before the test.

## Time
The run of all 112 tries took 268 s on 29 December, with several trainings side by side.

## Tries before this list
On the same day I looked for the reason why B misses targeted attacks: 18 combinations of layout, activation and way of adding up
the mistakes for each version, then two layouts with three seeds. That was before the code review corrected the group clue. The
results led to this list of layer sizes, but no setting was taken from them.

## Locked
From here on `settings.json` does not change. After the test months are opened, only a real fault may be corrected, with a full new
run, and Part D would say so.
