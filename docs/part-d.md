# Part D: Testing and evaluation

## Test methods

I tested two things: whether the code does what I say, and whether my idea works.

**Correctness tests.** The notebook runs 16 small tests, each with the expected answer written next to the actual one. Some use made-up logins, where I can work out the answer by hand. All 16 passed (Table 1).

*Table 1. Correctness tests, grouped.*

| Tests | What was expected | Actual result |
|---|---|---|
| 1, 2: new value, user with no past | A new value scores above a usual one; a first login has no personal clues | As expected |
| 3, 4: looking ahead | Later logins, attacks and same-moment logins do not change a clue | As expected |
| 5, 6: group ratio, Freeman score | Match my hand calculations (Freeman: -3.961) | As expected (-3.961) |
| 7, 8: autoencoder | A very odd made-up login scores higher; a seed repeats a run | For C, 46.66 against 0.30; repeated |
| 9, 10: alarm line, catch rate | 4% to 6% of the line's own logins alarm; made-up catch rate 0.50 | 5.0%; 0.50 |
| 11: simulated attackers | Built as described | As described; largest naive network 1.0% |
| 12, 13: split | Kept-aside users do not overlap; test months can be kept closed | 0 overlaps; 0 test logins judged |
| 14-16: odd input, row order | No crash; Namibia (`NA`) is kept; order does not matter | As expected |

**Testing the idea.** I trained on the early months and judged on the later ones (8 September to 30 November). The test set for regular users has 51,368 normal logins. Each run adds 514 **simulated** attacks of each type (naive, VPN and targeted), and I also judge 34 **marked takeovers**.

The main measure is the share of attacks caught when 5% of normal logins raise an alarm, so every model has the same false-alarm budget. I ran five seeds (starting numbers for the random choices). Each seed retrains the models and draws new attacks. The success rule was fixed before any training: on VPN and on targeted attacks, the worst of the five runs of B or C must beat the best of the five runs of its rival, without losing on naive attacks.

## Results: expected against actual

I expected B (this user) to beat A (everyone), and C (similar users) to add more, especially for short pasts.

*Table 2. Share caught for regular users: average of five seeds (lowest to highest).*

| Model | Naive (simulated) | VPN (simulated) | Targeted (simulated) | Marked takeovers |
|---|---|---|---|---|
| A: everyone | 0.473 (0.424-0.506) | 0.418 (0.393-0.436) | 0.412 (0.389-0.428) | 0.388 (0.206-0.529) |
| B: + this user | 0.771 (0.607-0.887) | 0.361 (0.335-0.405) | 0.069 (0.002-0.191) | 0.312 (0.206-0.500) |
| C: + similar users | 0.904 (0.858-0.946) | 0.419 (0.397-0.436) | 0.222 (0.103-0.325) | 0.576 (0.471-0.735) |
| Freeman score | 0.028 (0.021-0.043) | 0.197 (0.189-0.204) | 0.002 (0.002-0.004) | 0.000 |
| Logistic regression | 0.991 (0.988-0.996) | 0.734 (0.714-0.743) | 0.664 (0.652-0.679) | 0.559 |
| Network ratio only | 0.991 (0.986-0.996) | 0.696 (0.679-0.713) | 0.675 (0.661-0.695) | 0.235 |

![Simulated attacks caught, five seeds](../outputs/09_seeds_test.png)

*Figure 1. Each dot is one seed. The dotted line is what guessing would catch (0.05).*

*Table 3. The verdicts of the success rule.*

| Comparison | Passes? | What decided it |
|---|---|---|
| B against A | No | Targeted: worst B 0.002, best A 0.428 |
| C against A | No | Targeted: worst C 0.103, best A 0.428 |
| C against B | No | VPN: worst C 0.397, best B 0.405 |
| B against Freeman score | No | Targeted: worst B 0.002, best Freeman 0.004 |
| C against Freeman score | **Yes** | Better on VPN and targeted |
| B or C against logistic regression or network ratio | No | Behind on every simulated type |

**Short pasts.** For victims with fewer than 8 earlier logins (about 100 attacks of each type per seed), C was above B on average but did not pass the rule, and both stayed below A on two types.

*Table 4. Share of simulated attacks caught, short pasts.*

| Model | Naive | VPN | Targeted |
|---|---|---|---|
| A | 0.482 | 0.443 | 0.395 |
| B | 0.678 | 0.196 | 0.045 |
| C | 0.872 | 0.312 | 0.189 |

**Marked takeovers** varied a lot between seeds, although they are the same 34 logins each time: A caught 7 to 18, B 7 to 17 and C 16 to 25. Of the 8 with no past, A caught 2 to 4, B 0 to 7 and C 1 to 7. Logistic regression and the network ratio caught none of those 8. Without the 19 from Romania, C caught 3 to 10 of the other 15, against 7 for logistic regression.

**Precision.** I also measured PR-AUC, the area under the precision-recall curve, where precision is the share of alarms that are attacks. There are 100 normal logins for each attack of one type.

![Precision-recall curves](../outputs/07_precision_recall_test.png)

*Figure 2. Precision against share caught, seed 1.*

Over five seeds, PR-AUC on naive attacks rose from 0.142 (A) to 0.249 (B) and 0.421 (C). On targeted attacks it fell from 0.094 to 0.016 and 0.031. Logistic regression reached 0.856 and 0.219.

**The alarm lines.** A real service has to set its line in advance. I aimed for 5% of normal logins and got the following.

*Table 5. False alarms with the two lines, lowest to highest of five seeds.*

| Users | A | B | C |
|---|---|---|---|
| Regular | 3.3-5.0% | 6.3-6.8% | 4.1-6.1% |
| All, weighed to the full file | 4.4-5.8% | 5.3-7.2% | 5.0-5.7% |

A share of logins is not a share of people. With seed 1, B asked 6.8% of regular users' logins for more proof, but 15.3% of those users were asked at least once.

**What-if checks (seed 1 only).** With m (how strongly a user's share is pulled towards everyone's) set to 1, 5 or 10 instead of 2, neither B nor C reached A's 0.414 on targeted attacks. I also moved every login time by up to one hour, because the published times contain randomness (das-group, 2022). The simpler rivals moved by 0.003 or less, but C on VPN attacks fell from 0.407 to 0.319. This check retrains the networks and moves the attacks together, so I cannot say which caused the fall.

## What the results mean

**The answer to my question is no.** Knowing the user, or similar users, did not make the autoencoder better at the harder attacks.

It did help against simulated naive attackers, who know only the password. C caught 0.904 against A's 0.473. For a login service, that is the case where a stolen password list is tried from elsewhere. On targeted attacks, where the thief also copies the country and device, B and C were clearly worse than A. On VPN attacks B was worse and C about the same. Weighed to all users, B and C averaged more than A on VPN (0.458 and 0.457 against 0.397), but still less on targeted.

**Personal knowledge is still useful.** The network ratio asks only how unusual this network is for this user. With no model, on average it beat all three autoencoders on every simulated type. So the information was there, and my autoencoder did not use it well. My guess, not tested, is that the network learns to copy clues such as a "new browser" flag, so a changed value adds little to the score. Autoencoders can copy anomalies well (Bouman and Heskes, 2025, p. 1), but I have not shown that this happened here.

**The rivals need care.** Logistic regression learned from simulated attacks built like the test ones, so its lead is flattering. My Freeman score is only part of the published one (Freeman et al., 2016, pp. 3-4) and caught no marked takeovers. Beating it says little about a full commercial system. On marked takeovers, C averaged 0.576 and logistic regression caught 0.559, but 34 cases are too few to separate them.

**For login security**, I would draw three lessons:

- Watch the network against the user's own history. It is cheap and was a strong signal.
- Do not rely on history for new users. Ask them for a second check in another way.
- Treat an alarm as a request for more proof, not a block, and count how many people are asked.

## Strengths and limitations

**Strengths.** The success rule was fixed first and is reported although my idea failed it. The split follows time. All models judge the same logins and attacks, with five seeds, and simpler rivals are included.

**Limitations.**

- The data is artificial (das-group, 2022), so nothing here shows what would happen to real accounts.
- Three attacker types are my simulations, based on Wiefling et al. (2022, p. 9). The attacker keeps their own network, which helps any network clue.
- The test users are the same regular users seen in the training months.
- Network settings were tuned with simulated attacks in the training months.
- With seed 1, C was still training at the 120-round limit, so it may be unfinished.
- The m and shaken-time checks use one seed.
- My code packs user and value into one whole number. By my calculation, it would overflow above roughly 95,000 user numbers with this many networks. My sample has 25,138 users.

After opening the test months, I found that my one-processor-core setting did not reach all of the maths library. I corrected it and reran everything from a fresh copy. The results were identical, apart from run times. I also replaced some earlier output files that had been saved before the settings were locked.

## What I would do next

These would need new test data, because I have now seen these test months.

- **Targeted attacks fell from 0.412 to 0.069 with B.** I would compare the mistake on each clue for attacks and normal logins, to test my copying guess.
- **One network clue beat the autoencoders.** I would try a score that adds it to the autoencoder's score.
- **C stopped at the round limit.** I would raise the limit and save the number of rounds for every seed.
- **34 marked takeovers could not separate the models.** I would look for data with more confirmed takeovers, from real accounts.
- **The simpler rivals catch no new-user takeovers.** I would test attacks on users with no past separately.
- **The key could overflow.** I would number each user and value pair without multiplying large numbers.

## References (Part D)

- Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864. Available at: https://arxiv.org/abs/2501.13864 (Accessed: 28 December 2026).
- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.
