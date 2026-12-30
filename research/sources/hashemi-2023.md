# Hashemi, Mirtaheri and Greco (2023): regression and boosting on real card fraud

**Full reference:** Hashemi, S.K., Mirtaheri, S.L. and Greco, S. (2023) 'Fraud Detection in Banking Data by Machine Learning Techniques', *IEEE Access*, 11, pp. 3034-3043. doi: [10.1109/ACCESS.2022.3232287](https://doi.org/10.1109/ACCESS.2022.3232287). Our PDF copy (page numbers as printed in it)
**Opened:** 30 December 2026, our own PDF copy
**Read:** pages 7 to 9 as text, page 8 also as a picture (Table 4, Figures 5 and 6); passages found by search on 3 and 5. Not read in full: 1 to 6
**Used by card:** R4

## In short
The authors compare logistic regression with three kinds of gradient boosting (many small trees) on a well-known file with 492 real card frauds.
Their table makes regression look terrible. But that is mostly because the models were given very different alarm levels.
When the order of the payments is judged, without an alarm level, regression is close behind: 0.736 against 0.766.

## What they did
- **Data:** "creditcard": 284,807 card payments of two days in September 2013 (p.3).
- **Thefts:** real, 492 frauds, 0.172% of the payments (p.3).
- **Method:** logistic regression, LightGBM, XGBoost, CatBoost, votes of these, and a neural network. Rare frauds are given more weight instead of adding made-up frauds (p.5).
- **Test:** 5-fold cross-validation, **random**, with equal shares of fraud (p.7). Not a split by time.

## What the source says

All from p.8. *Recall*: share of the frauds that is found. *Precision*: share of the alarms that is a fraud. *AUC-PR*: how good the order is over all alarm levels, strict with rare fraud; 1.0 is perfect.

| Model | Recall | Precision | F1 | ROC-AUC | AUC-PR (Figure 5) |
|---|---|---|---|---|---|
| Logistic regression | **0.873** | 0.062 | 0.114 | **0.958** | 0.7361 |
| LightGBM | 0.799 | 0.753 | 0.770 | 0.947 | 0.7657 |
| XGBoost | 0.795 | 0.786 | 0.783 | 0.952 | 0.7364 |
| CatBoost | 0.810 | 0.643 | 0.707 | 0.939 | 0.7637 |
| Vote of LightGBM and CatBoost (best AUC-PR) | 0.808 | 0.726 | 0.758 | 0.946 | 0.7672 |

**Our own sum from these numbers:** regression raised about 6,500 false alarms, 2.3% of the honest payments; LightGBM about 0.05%. So the F1 numbers compare two very different alarm levels.

## How far can we trust it?
**Limits the authors name**
- ROC-AUC hides errors when fraud is so rare; they prefer other measures (p.7).

**Limits we see**
- The models are not compared at the same number of false alarms. That is the main fault for our question.
- Random folds in a file of only two days. Nothing about change over time.
- The formulas printed for recall and precision (p.7) are not the usual ones; the table fits the usual meaning.
- Clues are hidden numbers without names. Card payments, not logins.

## What we learn for version 3
- **Use:** compare regression, one tree and many trees **at the same 1% false alarms**. Otherwise regression can look bad, or good, for a wrong reason.
- **Use:** on real rare fraud, boosting was a little better in order (0.766 against 0.736, and one kind of boosting no better at all, 0.7364).
- **Avoid:** F1 at each model's own limit.
- **Against our plan:** if this small lead is also true for logins, boosting may catch a few more thefts than regression.
- **Still open:** whether the lead holds in a later month. See [hand-2006.md](hand-2006.md).

This part is our own thinking, not the source's.
