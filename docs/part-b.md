# Part B: Compare and evaluate AI techniques

## Goal

The goal is to catch a thief who logs in with a stolen password, while stopping at most 1% of honest logins. A technique for this job must rank logins from normal to suspicious, work with very few real thefts, and be fast enough to run at every login. It should also explain an alarm.

I compare the three techniques named in Part A: k-means, logistic regression and gradient boosting. A *clue* is one input number, such as how rare a network is. *Marked* thefts are logins that the company behind the data marked as account takeover. *Simulated* thieves are made up by me. The practice months are September to November 2020. Earlier versions of my project had already seen them, so they are not a fresh test.

## 1. K-means clustering

**How it works.** K-means is a clustering technique from Week 7 of the module. It is unsupervised, which means that it learns without marks. I choose a number of groups, *k*. The method places *k* centres, puts each login with its nearest centre, moves each centre to the middle of its group, and repeats until little changes. A login far from every centre is odd.

**Used elsewhere.** Yen et al. (2013, pp. 6-7) used a method close to k-means to find odd computers in a company. About a quarter of its 784 alarms were bad software or suspicious. Carcillo et al. (2021, pp. 8, 18) grouped payment cards with k-means. One score made from the groups helped a fraud model over all alarm levels, but not among the 100 riskiest cards a day.

**Input and output.** The input is two clues for each login: how rare its country is and how rare its network is, for everybody. The output is the distance to the nearest centre.

**Strengths and advantages.** It needs no marked thefts, which suits a problem where they are so few. It is simple, and has one main setting. It can find a kind of oddness that nobody described beforehand.

**Weaknesses and disadvantages.** I must choose *k*, and the random start can change the groups, although five starts gave me the same catch. Odd is not the same as stolen: an honest traveller is odd too. The distance also has no sense of direction. If rare logins form a group of their own, a rare login close to that centre looks normal.

**How it did here.** With 1% of honest logins stopped in the practice months, k-means caught 5 of 38 marked thefts. A simple rule that adds the same two clues caught 27 of 38. I then made up logins that become rarer in 99 small steps. The rule's score never fell, but the k-means score fell in 23 steps. So I kept the rule as the first specialist.

## 2. Logistic regression

**How it works.** Logistic regression belongs to regression, a module topic (Week 7). It is supervised: it learns from examples marked as honest or thief. Each clue gets a weight. The score is a start value plus every clue multiplied by its weight, and it can be turned into a chance between 0 and 1. Training looks for the weights that separate the two sides best, and a penalty keeps them small.

**Used elsewhere.** Freeman et al. (2016, p. 11) used it on LinkedIn logins to weight the parts of a login score. At 10% false alarms it caught 95% of a real botnet attack (many hijacked computers acting together) and 77% of confirmed stolen accounts. On real card fraud, it ranked payments almost as well as boosting (Hashemi et al., 2023, p. 8).

**Input and output.** The input is ten clues about one login, such as how unusual the network is for this person, plus a mark during training. My training thieves are simulated. The output is one score.

**Strengths and advantages.** Every alarm can be explained, because the score is a sum of points, one for each clue. The model is small (1.7 kilobytes here) and has one main setting.

**Weaknesses and disadvantages.** It needs examples of thieves. It only adds clues, so it cannot discover that two clues matter together. I had to build such a pair myself: "a new address, for someone who rarely changes it". Related clues share their weight, so one weight should not be read alone.

**How it did here.** At 1% in the practice months it caught 23 of 38 marked thefts and 44.6% of the simulated thieves, averaged over three kinds. It partly learns my simulated thieves by heart. When far-away thieves were left out of the training, its catch of them fell from 78.8% to 0.0%. I also keep it silent at a person's first login, because there are no habits to compare with.

## 3. Gradient boosting

**How it works.** Gradient boosting is not a module technique: the Week 7 slides name it once but do not explain it. I add it as a rival. It is supervised too. It builds many small decision trees, one after another. A tree asks yes-or-no questions about the clues, and each new tree repairs mistakes of the trees before it. The answers of all trees are added into one score.

**Used elsewhere.** On real account takeovers at a car marketplace, its alarms were often right (precision 0.86, later 0.85), but it caught 0.67 and later 0.59 of the thefts (Kawase et al., 2019, p. 7). On 492 real card frauds, one kind of boosting ranked payments a little better than regression, 0.766 against 0.736 (AUC-PR, a score for the order, where 1 is perfect), and another kind was about equal (Hashemi et al., 2023, pp. 3, 8).

**Input and output.** The input is the same ten clues, honest logins and simulated thieves as for regression. The output is again one score.

**Strengths and advantages.** Trees can find by themselves that clues matter together, for example a new address *and* a rare network. The clues need no common scale. I can also tell the model that a value stranger for this person may never lower the score.

**Weaknesses and disadvantages.** It needs examples of thieves as well. It has more settings, such as the size and the number of trees. A score from many trees, 200 in my model, is hard to explain to a person who was stopped. A flexible model can also learn details that do not last.

**How it did here.** On the learning months, with people kept aside, boosting was far ahead: it caught 57.6% of the simulated thieves on average, against 38.2% for regression. In the later practice months the lead was gone: 41.9% against 44.6%. It also caught fewer marked thefts, 18 of 38 against 23. My reading is that it had partly learned the earlier months and the few networks of my simulated thieves.

## Comparison

*Table B1. The three techniques compared.*

| | K-means | Logistic regression | Gradient boosting |
|---|---|---|---|
| **Input** | 2 clues, no marks | 10 clues, with marks in training | The same 10 clues and marks |
| **Data availability** | Good: ordinary logins are plentiful | Weak: marked thefts are few, so I simulate thieves | Weak: the same |
| **Time to set up** (my judgement) | Low: choose *k* and scale the clues | Medium: simulated thieves are needed, then one setting | Medium to high: the same, with more settings |
| **Time to produce results: training** | about 0.07 s | about 0.05 s | about 0.65 s |
| **Time to produce results: scoring 10,000 logins** | about 0.001 s | about 0.001 s | about 0.04 s |
| **Output** | Distance to the nearest group | One score, a sum of points | One score, a sum over many trees |
| **Main strength** | Learns without thefts | Easy to explain | Finds clues that matter together |
| **Main weakness** | Odd is not the same as stolen | Only adds clues | Can learn details that do not last |
| **Can it explain an alarm?** | Partly: how far, and from which group | Yes: points for each clue | Hardly: many trees share the decision |
| **Marked thefts caught at 1%, practice months** | 5 of 38 | 23 of 38 | 18 of 38 |

The times are the middle of three runs on one processor core (section 6). Making the clues is not included. K-means had another job and only two clues, so its last row should not be compared directly with the other two. After the final tests I also ran k-means on all ten clues, only as a check: it caught 19 of 38 marked thefts and 22% to 23% of the simulated thieves. That is still behind regression. Regression and boosting had the same clues, the same training logins and four settings each.

## Choice for Part C

**I choose logistic regression as the main technique**, for three reasons:

1. **It did better on later months.** I had fixed the rule before the contest: boosting had to catch at least 2 percentage points more simulated thieves and no fewer marked thefts. It did neither.
2. **It can explain an alarm.** A person who is stopped deserves a reason.
3. **It belongs to a module topic and has been used on real stolen logins** (Freeman et al., 2016, p. 11).

K-means, also from the module, was built and tested as well. It lost to the simple rule, and I show that result. The finished prototype joins regression with two counting scores: the rule for rare countries and networks, and the share of earlier logins on a network that were thefts.

**Why I still tried boosting.** Regression cannot find clues that matter together, and trees can. Without this test, I could not know whether my choice costs catches. Research does not answer it for me. Grinsztajn et al. (2022, pp. 1, 3) find that trees beat neural networks on ordinary tables, but they removed datasets where logistic regression came close, and data that changes over time. Hand (2006, pp. 8-9) followed real bank loans and saw a tree's early lead over a simple model fade. My result has a similar shape.

**Evidence against my choice.** The picture is not one-sided:

- **The gap is small and moves.** I ran the contest again with two more seeds, after the final tests, as a check. Regression caught 23 of 38 marked thefts each time, boosting 18 to 20. But on simulated thieves boosting won one of the three runs, by 47.8% against 44.3%. By my rule regression would still win all three, because boosting caught fewer marked thefts each time.
- **Boosting was ahead at a stricter limit, on simulated thieves.** With 0.3% of honest logins stopped, it caught 32.1% on average against 29.9%. On marked thefts it was behind, 9 of 38 against 16.
- **Boosting coped better with two unseen kinds.** With same-country thieves left out of the training, it caught 18.2% of them and regression 11.5%. For copycats it was 14.9% against 7.6%. Both caught none of the far-away thieves when these were left out.
- **A plain count did better on marked thefts.** In the month-by-month practice test, the risky-network specialist alone caught 34 of 38 and regression alone 23 of 38. Regression earns its place with simulated far-away thieves: without it, the prototype's catch of them fell from about 71% to about 23%.

The final tests ran regression only, so they say nothing about this contest. I do not claim that regression is always the better technique. It is the one that held up on later months here and that I can explain. A service with many real marked thefts should run the contest again.
