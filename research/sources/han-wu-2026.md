# Han and Wu (2026): average beats a trained top model on card fraud

**Full reference:** Han, X. and Wu, C. (2026) *Validation-Stage Combinatorial Fusion Analysis for Imbalanced Credit-Card Fraud Detection*. arXiv preprint 2606.10393. Available at: https://arxiv.org/abs/2606.10393
**Opened:** 30 December 2026, the arXiv PDF (version 1, 6 pages)
**Read:** all 6 pages, as text; the figures were not measured
**Used by card:** R1

## In short
Seven fraud models are joined in 480 ways. A simple average of the three best models beat the best single model by a little, and a weighted average was about the same as the plain one. A trained top model ("stacking") did *worse* than the best single model. Adding weaker but "different" models did not help.

## What they did
- **Data:** the public IEEE-CIS card payment set: 590,540 payments (p. 1).
- **Thefts:** 20,663 fraud marks, 3.50% of payments (p. 3). Marked fraud from a public competition; how it was marked is not said in the source. A side test adds made-up frauds.
- **Method:** 60% to train, 20% to choose the best mix, 20% for the final test (p. 2). Joining by average or weighted average, of scores or of ranks (p. 3).
- **Test:** random split, not by time (p. 6). 1,000 resamples show how sure the gain is (p. 3).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Best single model (LightGBM) | AUPRC 0.6480 (precision and catch rate over all alarm levels; 1 is perfect) | 3 |
| Plain average of the best three | AUPRC 0.6694 | 5 (Table VIII) |
| Weighted average of the best three | AUPRC 0.6699 | 5 |
| Trained top model on the same three | AUPRC 0.6287: below the best single model | 4, 5 |
| At 70% right alarms | weighted average catches 58.4% of fraud, the single model 54.7% | 5 (Table IX) |
| Scores were better to join than ranks | not a number | 3, 4 |
| The most "different" model was left out, because it was too weak | | 3, 5 |
| With few frauds in training (0.5%), the weighted average did *worse* than the best single model; from 1% on it was as good or better | only in a chart | 5, 6 |
| Adding made-up frauds hurt every retrained model | AUPRC of the best mix 0.6694 down to 0.6120 | 5 |

## How far can we trust it?
**The authors say:** the split is random, not by time; the other ways of joining were not fully tuned (p. 6).

**We see:**
- A preprint, not yet checked by reviewers.
- How the top model was trained is not said: maybe it was simply done badly.
- Over 12,000 frauds in training. We have about 100.
- The three models learn the same task. Ours look for different thieves.

## What we learn for version 3
- **Use:** put a plain average of scores in the competition of decision 6. It costs no thefts to train.
- **Use:** drop a specialist that is only "different" but weak.
- **Avoid:** made-up thefts in training.
- **Against our plan:** the trained top model lost here, even with far more frauds than we have. And weights chosen from few frauds failed too.
- **Still open:** the same comparison with a split by time and at 1% false alarms.
