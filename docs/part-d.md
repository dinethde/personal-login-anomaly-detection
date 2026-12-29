# Part D: Testing and evaluation

## Test methods

I tested two things: whether the code does what I say, and whether my idea works.

**Correctness tests.** The notebook runs 16 small tests, each with the expected answer written next to the actual one. Some use made-up logins, where I can work out the answer by hand. All 16 passed. Table 1 shows the main ones.

*Table 1. Correctness tests: expected against actual.*

| Test | Expected | Actual |
|---|---|---|
| 1. New value against a usual one (made up) | Usual -0.560, new 1.386, rare or popular | -0.560, 1.386 |
| 2. User with no past (made up) | 0 personal clues differ from 0 | 0 |
| 3. Later logins and attacks (made up, and 500 logins from the file) | Earlier clues do not change | Unchanged |
| 5. Group ratio (made up) | Usual -2.350, popular elsewhere 8.047 | -2.350, 8.047 |
| 6. Freeman score (made up) | -3.961 | -3.961 |
| 7. A very odd login (made up) | Scores higher than a familiar one | Version C: 46.66 against 0.30 |
| 9. Alarm lines on their own logins | 4% to 6% raise an alarm | 5.0% |
| 10. Catch rate (made-up scores) | 0.50 | 0.50 |
| 11. Simulated attackers | No network above 5% of naive attacks | Largest 1.0% |
| 12. Kept-aside users | 0 users on both sides | 0 |
| 14. Missing and never-seen values (made up) | A score, not a crash | 4 of 4 logins scored |
| 16. Row order (200 logins) | Same clues in any order | Same |

Tests 4, 8, 13 and 15 check logins at the same moment, repeatable seeds, the closed test months and raw input at its edges. I also recounted the clues, groups and Freeman score of 100 to 200 logins with a slow, separate method, and they matched.

**Does the autoencoder learn?** I shuffled each clue among kept-aside logins, so that the clues of one login no longer belong together. The copying mistake rose from 0.352 to 0.570 for version A, from 0.126 to 0.433 for B and from 0.263 to 0.681 for C. So the networks learned how clues go together, not only their usual sizes.

**Testing the idea.** I trained on the early months and judged on the later ones (8 September to 30 November). The test set for regular users has 51,368 normal logins. Each run adds 514 **simulated** attacks of each type (naive, VPN and targeted), and I also judge 34 **marked takeovers**.

The main measure is the share of attacks caught when 5% of normal logins raise an alarm, so every model has the same false-alarm budget. I ran five seeds (starting numbers for the random choices). Each seed retrains the models and draws new attacks. The success rule was fixed before any training: on VPN and on targeted attacks, the worst of the five runs of B or C must beat the best of the five runs of its rival. On naive attacks its average must not fall below the rival's by more than the rival's spread.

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

A share of logins is not a share of people. With seed 1, B asked for more proof at 6.8% of regular users' logins, but 15.3% of those users were asked at least once. For C it was 6.1% of logins and 17.4% of users.

**What-if checks (seed 1 only).** With m (how strongly a user's share is pulled towards everyone's) set to 1, 5 or 10 instead of 2, neither B nor C reached A's 0.414 on targeted attacks. I also moved every login time by up to one hour, because the published times contain randomness (das-group, 2022). The simpler rivals moved by 0.003 or less, but C on VPN attacks fell from 0.407 to 0.319. This check retrains the networks and moves the attacks together, so I cannot say which caused the fall.

**Is the reason for an alarm any good?** The system names the clue it copied worst. With C and seed 1, false alarms were most often blamed on the device ratio (21%) and the length of the past (20%). For targeted attacks, which copy the victim's most used device, the device ratio was still named in 18%. So the named clue is not yet a reason I would show to a user.

## What the results mean

**The answer to my question is no.** Knowing the user, or similar users, did not make the autoencoder better at the harder attacks. Similar users did help compared with knowing the user alone: C was above B on average on all three simulated types and on marked takeovers (0.576 against 0.312), but not reliably enough to pass the rule.

It did help against simulated naive attackers, who know only the password. C caught 0.904 against A's 0.473. For a login service, that is the case where a stolen password list is tried from elsewhere. On targeted attacks, where the thief also copies the country and device, B and C were clearly worse than A. On VPN attacks B was worse and C about the same. Weighed to all users, B and C averaged more than A on VPN (0.458 and 0.457 against 0.397), but still less on targeted.

**Personal knowledge is still useful.** The network ratio asks only how unusual this network is for this user. With no model, on average it beat all three autoencoders on every simulated type. So the information was there, and my autoencoder did not use it well.

**Why?** After seeing the results, I looked inside the finished models (no setting was changed). I found two reasons. The first holds in every seed, and the second is an average over the five.

- **The warning sign is copied.** Take the simulated targeted attacks from a network the victim never used. On the scale the network sees, the "new network" flag goes in as 3.56 and comes out between 3.24 and 3.83 in all ten trainings of B and C. A clue that is copied this well adds little to the score. Autoencoders are known to rebuild some anomalies well (Bouman and Heskes, 2025, p. 1).
- **Honest changes set the alarm point.** In B, the browser, system and device clues make up about two thirds of the score of a false alarm (1.15 of 1.70 in Figure 3). A targeted attacker copies the victim's browser and device, so these clues add almost nothing (0.04).

![What the score is made of](../outputs/11_score_by_kind_test.png)

*Figure 3. The average score by kind of clue, five seeds. 1 is the alarm point.*

A targeted attack therefore reaches on average 0.40 of the alarm point in B, 0.72 in C and 1.05 in A. This explains my models. It does not prove that another design would do better.

**The rivals need care.** Logistic regression learned from simulated attacks built like the test ones, so its lead is flattering. My Freeman score is only part of the published one (Freeman et al., 2016, pp. 3-4) and caught no marked takeovers. Beating it says little about a full commercial system. On marked takeovers, C averaged 0.576 and logistic regression caught 0.559, but 34 cases are too few to separate them.

**For login security**, I would draw three lessons:

- Compare the network with the user's own history. In my simulations this was a cheap and strong signal. But the simulated attacker keeps their own network, and on marked takeovers the clue caught only 0.235, so I would test it on real attacks first.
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

- **Targeted attacks fell from 0.412 to 0.069 with B.** The network copies the warning sign, so I would try a score that also looks at the clue values themselves, not only at the copying mistake.
- **One network clue beat the autoencoders.** I would try a score that adds it to the autoencoder's score.
- **C stopped at the round limit.** I would raise the limit and save the number of rounds for every seed.
- **34 marked takeovers could not separate the best models.** I would look for data with more confirmed takeovers, from real accounts.
- **The simpler rivals catch no new-user takeovers.** I would test attacks on users with no past separately.
- **The key could overflow.** I would number each user and value pair without multiplying large numbers.

## References (Part D)

Page numbers in the citations refer to the PDF copies read, which are sometimes preprints, so they may differ from the published page numbers.

- Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864. Available at: https://arxiv.org/abs/2501.13864 (Accessed: 28 December 2026).
- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.
