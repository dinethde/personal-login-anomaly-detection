# Džeroski and Ženko (2004): is a trained model on top better than the best single one?

**Full reference:** Džeroski, S. and Ženko, B. (2004) 'Is Combining Classifiers with Stacking Better than Selecting the Best One?', *Machine Learning*, 54(3), pp. 255-273. doi: 10.1023/B:MACH.0000015881.36452.6e. Open copy: https://sci2s.ugr.es/keel/pdf/specific/articulo/dzeroskizenko04.pdf
**Opened:** 30 December 2026, the PDF on a university site (19 pages)
**Read:** PDF pages 1-18, as text. Not used: the reference list.
**Used by card:** R1

## In short
Everybody compares a trained top model ("stacking") with a simple vote, and it wins. These authors ask a harder question: does it beat simply *picking the best single model*? On 30 public datasets, the usual ways of stacking did not. Only their own new version, with small trees on top, did.

## What they did
- **Data:** 30 public datasets, 102 to 5,000 rows (p. 8). No fraud or logins.
- **Thefts:** none in this source.
- **Method:** three or seven quite different models below; on top a vote, "pick the best one by cross-validation", or one of several trained top models, among them the weighted sum of [Ting and Witten (1999)](ting-1999.md) (pp. 7-9). The top models learn from scores that were made without the row in question (p. 3).
- **Test:** 10-fold cross-validation, repeated ten times. Measure: overall error rate. Tests for chance differences are chosen with care, because overlapping test sets make small differences look real (p. 10).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Main result: the usual trained top models "perform (at best) comparably to selecting the best classifier" | with three models: error 2% lower on average for the weighted sum; significantly better on 2 datasets, worse on 1 (of 30) | 1, 11 (Table 2) |
| Same with seven models | 2 better, 2 worse | 11 (Table 3) |
| A plain vote was the worst of all | "pick the best" had 17% fewer errors (three models) | 11 |
| More inputs for the top model did not clearly help | the version with extra inputs was not clearly better than the best single model | 12 |
| Their new top model (trees with a small regression in each leaf) | 13% fewer errors than the best single model with three models below; 4 better, 0 worse. With seven: 12%, 3 better, 2 worse | 11, 14-16 |
| Where it won | most of the gain comes from a few datasets (Balance, Car, Tic-tac-toe, Waveform) | 14, 15 (Table 4) |
| When it is meant to be used | models below that are different *and* each "relatively well in its own right" | 14 |

## How far can we trust it?
**The authors say:** other papers disagree, "most likely" because of weaker tests or other datasets (p. 14).

**We see:**
- Overall error rate on mostly balanced data. This does not measure thefts caught at 1% false alarms.
- All models below learn the *same* task on the same rows. Our specialists look for different thieves, which gives joining more to gain than here.
- Random folds, no time order.

## What we learn for version 3
- **Use:** always put "the best single specialist, at the same 1%" in the table beside every way of joining. The final model must beat *that*, not only a vote.
- **Use:** keep the inputs of the top model few: three scores, no extras.
- **Avoid:** copying their winning trees-on-top: these were hundreds or thousands of rows with many examples of each class, not about 100 thefts.
- **Against our plan:** direct evidence that a trained top model often adds nothing over the best single method. Our own numbers warn of the same: the network score alone found 29 of 34 thefts.
- **Still open:** the same comparison for rare events at a fixed false alarm limit.
