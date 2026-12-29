# S3.2: Full run on the test months

29 Dec 2026. **The answer is no.** By the rule I fixed before any model was trained, neither B (this user) nor C (similar users)
beats A (everyone). All three autoencoders also catch fewer simulated attacks of each type, on average, than logistic regression
or the network ratio alone, with one point to remember: logistic regression has seen attacks built like the test attacks.

## What was run
- `python run_all.py --open-test`, once, with `settings.json` unchanged since `b280800` (checked with `git diff`, empty). Python
  3.14.11, torch 2.10.0, scikit-learn 1.10.0, on an aarch64 Linux machine limited to 4 cores. The 16 tests of section 8 passed.
- Judged: test months (8 September to 30 November). 51,368 normal logins of regular users and 3,713 of short users; for each
  seed 514 naive, 514 VPN and 514 targeted **simulated** attacks; 34 **marked takeovers** (not simulated by me).
- Seeds 1 to 5: each trains again and draws new attacks. The m check and the shaken times use seed 1 only.
- Section 9 took 336 s in the corrected run (see the end of this note).

All files named below are in `outputs/`.

## Main table: regular users, 5% false alarms
Average (lowest to highest) of five seeds, from `09_catch_rate_seeds_test.csv`.

| Model | Naive (simulated) | VPN (simulated) | Targeted (simulated) | Marked takeovers |
|---|---|---|---|---|
| A: everyone | 0.473 (0.424-0.506) | 0.418 (0.393-0.436) | 0.412 (0.389-0.428) | 0.388 (0.206-0.529) |
| B: + this user | 0.771 (0.607-0.887) | 0.361 (0.335-0.405) | 0.069 (0.002-0.191) | 0.312 (0.206-0.500) |
| C: + similar users | 0.904 (0.858-0.946) | 0.419 (0.397-0.436) | 0.222 (0.103-0.325) | 0.576 (0.471-0.735) |
| Freeman score | 0.028 (0.021-0.043) | 0.197 (0.189-0.204) | 0.002 (0.002-0.004) | 0.000 |
| Logistic regression | 0.991 (0.988-0.996) | 0.734 (0.714-0.743) | 0.664 (0.652-0.679) | 0.559 |
| One clue: network ratio | 0.991 (0.986-0.996) | 0.696 (0.679-0.713) | 0.675 (0.661-0.695) | 0.235 |

A guess would catch 0.05. The chart `09_seeds_test.png` shows every seed.

**All users, weighed by their size in the full file** (`09_catch_rate_seeds_all_users_test.csv`), averages:

| Model | Naive | VPN | Targeted | Marked takeovers |
|---|---|---|---|---|
| A | 0.406 | 0.397 | 0.393 | 0.312 |
| B | 0.829 | 0.458 | 0.107 | 0.406 |
| C | 0.920 | 0.457 | 0.247 | 0.629 |
| Freeman | 0.031 | 0.219 | 0.003 | 0.000 |
| Logistic regression | 0.992 | 0.740 | 0.668 | 0.559 |
| Network ratio | 0.991 | 0.709 | 0.688 | 0.446 |

## The success rule
Computed by the code (`09_success_rule_test.csv`, `09_verdicts_test.csv`). "Worst > best" means the worst of the first model's
five runs against the best of the rival's five.

| Comparison | VPN: worst > best | Targeted: worst > best | Naive: average not below floor | Passes |
|---|---|---|---|---|
| B against A | 0.335 > 0.436: no | 0.002 > 0.428: no | 0.771 ≥ 0.391: yes | **no** |
| C against A | 0.397 > 0.436: no | 0.103 > 0.428: no | 0.904 ≥ 0.391: yes | **no** |
| C against B | 0.397 > 0.405: no | 0.103 > 0.191: no | 0.904 ≥ 0.491: yes | **no** |
| B against Freeman | 0.335 > 0.204: yes | 0.002 > 0.004: no | yes | no |
| C against Freeman | 0.397 > 0.204: yes | 0.103 > 0.004: yes | yes | **yes** |
| B against logistic regression | no | no | no | no |
| C against logistic regression | no | no | no | no |
| B against network ratio | no | no | no | no |
| C against network ratio | no | no | no | no |

In plain words:
- Knowing the user did **not** catch more VPN or targeted attacks than knowing everyone. On targeted attacks it caught far
  fewer. It did catch more naive attacks.
- Adding similar users raised the average over B on all three simulated types, but not by enough to pass the rule.
- The only pass is C against the Freeman score (without attack data).

**Short pasts** (victim with fewer than 8 earlier logins, about 100 attacks of each type per seed; `09_short_past_test.csv`,
`09_short_past_rule_test.csv`). GAP-13 names this as the test for the group clue.

| Model | Naive | VPN | Targeted |
|---|---|---|---|
| A | 0.482 | 0.443 | 0.395 |
| B | 0.678 | 0.196 | 0.045 |
| C | 0.872 | 0.312 | 0.189 |

C is above B on average on all three, but does not pass the rule against B (VPN 0.238 against 0.247, targeted 0.071 against
0.146). Both stay below A on VPN and targeted.

## Marked takeovers
Counts of 34 for seeds 1 to 5 (`09_marked_takeovers_seeds_test.csv`, which also splits by past and by Romania).

| Model | Seed 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| A | 18 | 7 | 10 | 13 | 18 |
| B | 17 | 7 | 10 | 9 | 10 |
| C | 17 | 25 | 16 | 18 | 22 |
| Freeman | 0 | 0 | 0 | 0 | 0 |
| Logistic regression | 19 | 19 | 19 | 19 | 19 |
| Network ratio | 8 | 8 | 8 | 8 | 8 |

## PR-AUC
Averages of five seeds (`09_pr_auc_seeds_test.csv`), with 100 normal logins for each attack of one type.

| Model | Naive | VPN | Targeted |
|---|---|---|---|
| A | 0.142 | 0.097 | 0.094 |
| B | 0.249 | 0.052 | 0.016 |
| C | 0.421 | 0.072 | 0.031 |
| Freeman | 0.006 | 0.025 | 0.007 |
| Logistic regression | 0.856 | 0.335 | 0.219 |
| Network ratio | 0.228 | 0.129 | 0.124 |

## The two alarm lines
Share of normal test logins that raise an alarm, lowest to highest over five seeds (`09_false_alarms_test.csv`). The aim was 5%.

| Version | Users | Short-past line | Long-past line | Both |
|---|---|---|---|---|
| A | regular | 2.6-3.9% | 3.5-5.2% | 3.3-5.0% |
| B | regular | 4.5-9.4% | 6.3-7.2% | 6.3-6.8% |
| C | regular | 3.7-7.7% | 4.2-6.1% | 4.1-6.1% |
| A | all, weighed | 4.7-6.5% | 3.7-5.4% | 4.4-5.8% |
| B | all, weighed | 4.8-7.3% | 5.9-6.9% | 5.3-7.2% |
| C | all, weighed | 5.3-5.8% | 4.4-5.6% | 5.0-5.7% |

## What if m had been 1, 5 or 10?
Seed 1 only (`09_m_check_test.csv`). The main result stays m = 2. A does not use m.

| m | B: naive, VPN, targeted, marked | C: naive, VPN, targeted, marked |
|---|---|---|
| 1 | 0.747, 0.424, 0.214, 0.500 | 0.889, 0.418, 0.245, 0.588 |
| 2 | 0.780, 0.405, 0.191, 0.500 | 0.874, 0.407, 0.140, 0.500 |
| 5 | 0.648, 0.366, 0.148, 0.412 | 0.879, 0.438, 0.243, 0.471 |
| 10 | 0.599, 0.255, 0.054, 0.441 | 0.883, 0.389, 0.290, 0.647 |

With seed 1, no value of m brings B or C up to A's 0.414 on targeted attacks. B's share of simulated attacks falls as m grows from 2. C on targeted moves
between 0.140 and 0.290, which is inside its spread between seeds at m = 2. Logistic regression hardly moves. The network ratio
alone catches fewer marked takeovers as m grows: 0.500, 0.235, 0.112, 0.088.

## Shaken times
Every login moved by up to one hour either way, then histories, groups, attacks and models made again. 18.1% of all logins
changed their place in their user's history. Seed 1 only (`09_shaken_times_test.csv`). The one hour is my own choice: GAP-09
asks for the check but gives no size, and the data's authors do not say how large their randomness is.

| Model | Naive | VPN | Targeted | Marked takeovers |
|---|---|---|---|---|
| A, published | 0.506 | 0.428 | 0.414 | 0.529 |
| A, shaken | 0.547 | 0.412 | 0.385 | 0.471 |
| B, published | 0.780 | 0.405 | 0.191 | 0.500 |
| B, shaken | 0.881 | 0.399 | 0.156 | 0.559 |
| C, published | 0.874 | 0.407 | 0.140 | 0.500 |
| C, shaken | 0.872 | 0.319 | 0.125 | 0.500 |

Freeman, logistic regression and the network ratio move by 0.003 or less on every number. The order of A, B and C against the
simpler rivals stays. **C on VPN attacks falls to 0.319, below its lowest of five seeds (0.397).** A's naive (0.547) and
targeted (0.385) are also outside its five-seed ranges. This is one seed with one shake, and it retrains the networks and
moves the attack moments at once, so I cannot say which of these made the difference.

## Run times and energy
One core. Middle of five runs, with lowest and highest (`09_run_times_test.csv`). Training: k-means on 19,646 user profiles, the
others on 187,020 logins (logistic regression also on simulated attacks). Making clues and scoring: 55,081 logins. The five
autoencoder times are those of the five seeds, so they also differ by the number of rounds.

| Step | Middle, s | Average, s | Lowest to highest, s | Energy estimate, J |
|---|---|---|---|---|
| k-means training (chosen k only) | 0.054 | 0.053 | 0.053-0.054 | 0.54 |
| Autoencoder A training | 13.4 | 14.4 | 7.0-23.2 | 134 |
| Autoencoder B training | 9.2 | 9.1 | 6.3-11.1 | 92 |
| Autoencoder C training | 15.5 | 16.4 | 9.8-25.1 | 155 |
| Logistic regression training | 0.131 | 0.132 | 0.131-0.134 | 1.3 |
| Making the clues (needed by all) | 0.394 | 0.393 | 0.388-0.397 | 3.9 |
| k-means scoring (profile ready) | 0.0017 | 0.0017 | 0.0017-0.0018 | 0.017 |
| Autoencoder C scoring | 0.0044 | 0.0048 | 0.0044-0.0063 | 0.044 |
| Logistic regression scoring | 0.0017 | 0.0017 | 0.0016-0.0020 | 0.017 |

**The energy is an estimate, not a measurement:** seconds times an assumed 10 watts for one busy core with its memory. The 10
watts is my own round figure with no source behind it. The task cards mention an agreed energy estimate, but the gap list holds
no method for it, so this one is new.

## What surprised me
- B catches almost no targeted attacks in three of the five seeds (0.002 to 0.015), below what guessing would catch. S2-tuning
  already showed B behind A on this type on the training months.
- One clue with no model does about as well as logistic regression on simulated attacks, and better than every autoencoder.
- The marked takeovers depend strongly on the seed for the autoencoders (A: 7 to 18 of 34), although these are the same 34
  logins every time.
- The Freeman score catches none of the 34 marked takeovers.

## Limits
- The attacks are simulated by me, and the data itself is artificial. Logistic regression has seen attacks built the same way.
- 34 marked takeovers are too few to separate models, and they do not enter the rule.
- Five seeds change the training and the simulated attacks. They do not change the users, the split or the normal test logins.
- The m check and the shaken times rest on one seed and, for the shaking, one size.
- Settings were tuned on the training months. With the first seed, version C was still training when it reached the 120-round
  limit, so it may not have been finished. I did not save the round counts of the other seeds.
- Run times come from one virtual machine, and k-means does a different job from the other two, so compare them with care.
- The "why" was looked into only after the results were known: see the next section.

## Why (looked at after the results, section 11 of the code)
No setting was changed. Five seeds, regular users, simulated targeted attacks. Files: `11_new_network_copied_test.csv`,
`11_score_by_kind_test.csv` and the chart `11_score_by_kind_test.png`.

- For attacks from a network the victim never used (330 to 349 for each seed), the "new network" flag goes in as 3.56 and comes
  out as 3.24 to 3.83 in all ten trainings of B and C. The network copies the warning sign.
- Average score of a targeted attack, as a share of the alarm point: A 1.05, B 0.40, C 0.72.
- In B, browser, system and device clues make up 1.15 of the 1.70 of an average false alarm, but only 0.04 of a targeted attack,
  which copies the victim's own.
- This describes the finished models. It does not show that another design would do better.

## Checked again from a fresh copy
The same day I ran everything again from a fresh copy of the code. Every catch rate, verdict, what-if check and fairness share
came out the same. Two things were corrected:

- The one-core setting did not reach all of the maths library, and idle threads slowed the training. The times above come from
  the corrected run, which took 6 min 50 s in all. No result changed.
- The files `outputs/01` to `08` had been saved before the settings were locked. They now come from the locked settings.
