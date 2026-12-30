# Dal Pozzolo et al. (2015): learning when the answers about fraud arrive late

**Full reference:** Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C. and Bontempi, G. (2015) 'Credit Card Fraud Detection and Concept-Drift Adaptation with Delayed Supervised Information', *International Joint Conference on Neural Networks (IJCNN)*. doi: [10.1109/IJCNN.2015.7280527](https://doi.org/10.1109/IJCNN.2015.7280527). Our copy does not name the conference.
**Opened:** 30 December 2026, our PDF copy (8 pages)
**Read:** the text of all 8 pages. Figures 1 to 6 were read only through their captions and the text around them
**Used by card:** R3, R1, R7

## In short
A fraud system does not learn the truth about every payment at once. Investigators check a few alerts straight away. For all other payments the answer is known only days later, when customers have had time to complain. The authors built a test that copies this delay, with real card payments. Training one model on the quick answers and another on the late answers, then averaging their scores, gave more correct alerts than putting all answers in one pile.

## What they did
- **Data:** real card payments of European cardholders. Set "2013": 21,830,330 payments over 136 days (5 September 2013 to 18 January 2014), 0.19% fraud. Set "2014": 7,619,452 payments over 44 days, 0.22% fraud; it starts on 5 August 2014 (Table I ends it on 9 October, the text on 9 September) (p.5).
- **Thefts:** real frauds, about 304 a day in 2013 and 380 a day in 2014 (p.5). A payment counts as honest if nobody has reported it after the waiting time (p.3).
- **Method:** each day the model ranks the payments and passes on the *k* riskiest. Investigators call those customers. The answers are the **feedback**. The rest are **delayed samples**: their answers come δ (delta) days later (p.3). Two random forests (many decision trees that vote) are trained, one for each group, and their scores are averaged (p.4, 5).
- **Test:** the model is retrained every day on past days only. The authors **assume** δ = 7 days and k = 100 alerts a day. They train on 16 days of delayed samples (chosen after trying 1, 8, 16 and 24) and repeat each run 10 times (p.5). The measure is the share of the top 100 alerts that are fraud, averaged over the days.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Assumed time until all answers are known | 7 days, a setting of the experiment | p.5 |
| Where that idea comes from: missed frauds are reported by customers, for example after they check their card balance, "within a maximum time-interval of δ days" | no measured number | p.3, footnote 1 |
| Most published systems assume instant and correct answers; the authors call this "oversimplifying" | not a number | p.1 |
| Share of the 100 daily alerts that were fraud, 2013, sliding window: separate models / one pile / late answers only / feedback only | 0.697 / 0.563 / 0.540 / 0.609 | p.6, Table II |
| Same, 2014 | 0.657 / 0.559 / 0.549 / 0.596 | p.6, Table II |
| Same with an ensemble (one model for each past day): separate / one pile, 2013 and 2014 | 0.683 / 0.555 and 0.634 / 0.516 | p.6, Table III |
| Feedback is not a random sample: the model itself chose those payments, so a model trained only on them may be imprecise on most honest payments | not a number | p.4 |
| Recent answers deserve more weight than old ones: "a golden rule" when behaviour changes | not a number | p.7 |
| Before Christmas the results dropped clearly, probably because customers behave differently | only in a figure | p.6 |
| Future idea: join the scores with weights that adapt, or with stacking (a small model that learns the weights) | not tested | p.7 |

## How far can we trust it?
- **Limits the authors name:** the daily process is simplified; in reality alerts go out at once and late answers arrive bit by bit (p.3). There is no known truth about when behaviour really changed, so they also made artificial changes (p.5).
- **Limits we see:** the 7 days are assumed, not measured, and no other delay was tried. The data are private. A fraud nobody reports is counted as honest. The result is precision at 100 alerts a day, not a catch rate at 1% false alarms, so it cannot be compared with ours. Card payments are not logins.

## What we learn for version 3
- **Use:** a waiting time between a theft and its use as a clue, for the risky network (decision 4). Seven days has a published example, but call it an assumption. Let old thefts lose weight.
- **Use:** the simple average of two scores as one more plain way to join specialists (decision 6).
- **Avoid:** learning about a network only from logins we stopped ourselves: those are a biased sample.
- **Against our plan:** a fixed waiting time treats all thefts alike, while the paper describes two speeds, quick answers for alerts and slow ones for the rest. Our file has no date of confirmation, so we cannot copy that.
- **Still open:** the true waiting time for stolen accounts, and what happens with 14 or 30 days.

This part is our own thinking, not the source's.

### Added for card R1 (joining several detectors)
Read for this card: the text of all 8 pages, 30 December 2026.

| Finding | Number | Page |
|---|---|---|
| Joining rule: the plain average of the two fraud probabilities, equal weights, called "the most straightforward combination approach" | (a + b) / 2 | p.4 |
| Both parts had the same kind of output (random forest probabilities), so they could be averaged directly | not a number | p.4, 5 |
| Average of the two against the **best single** model, 2013: 0.697 against 0.609. 2014: 0.657 against 0.596 (share of the 100 daily alerts that were fraud) | +0.088 and +0.061 | p.6, Table II |
| Same with the ensemble version: 0.683 against 0.603, and 0.634 against 0.596 | +0.080 and +0.038 | p.6, Table III |
| Why separate models help: in one pile, the small group of feedback has "little influence". The two groups are "two different classification problems" | not a number | p.4, 7 |
| The alert budget is shared: 100 alerts a day in total, whatever the number of models | k = 100 | p.5 |

**What we learn for decision 6:** a plain average of only two models beat the best single one on real fraud, under one shared budget. The gain came from models that learned from *different* data, which fits our three specialists.
**Caution:** both models were trained on hundreds of real frauds a day. Our three scores are of different kinds (a rarity, a theft count, a probability), so they must first be put on one scale. Averaging does not work well when a part is only sometimes useful: our own thinking, not tested in this paper.

### Added for card R7 (testing over time)
Read for this card: pp. 5 and 6, 30 December 2026.

| Finding | Number | Page |
|---|---|---|
| Every day is its own small test: train on earlier days, rank today's payments, count the frauds among the top 100 | 136 and 44 days | p.5 |
| The result swings a lot from day to day | best method, 2013: mean 0.697, standard deviation (usual distance from the mean) 0.212 | p.6, Table II |
| Models are compared **paired**: ranked against each other on each day, then a paired t-test on the ranks | not a number | p.5 |
| The same method in the month before an artificial change, in three set-ups | 0.598, 0.788 and 0.768 | p.6, Table V(a) |

**What we learn for the final test:** learn on the past, test on the next slot, compare on the same slots. They had about 300 frauds a day. We have 34 in almost three months, so we compare theft by theft and not month by month.
