# Van Calster et al. (2020): shrinking the weights does not repair a lack of examples

**Full reference:** Van Calster, B., van Smeden, M., De Cock, B. and Steyerberg, E.W. (2020) 'Regression shrinkage methods for clinical prediction models do not guarantee improved performance: Simulation study', *Statistical Methods in Medical Research*, 29(11), pp. 3166-3178. doi: 10.1177/0962280220921415.
**Opened:** 30 December 2026, the authors' accepted manuscript (198 pages, most of them extra tables). Volume, pages and DOI come from the publisher's listing, not from this copy; confirmed on Crossref. An earlier version with other page numbers is open at https://arxiv.org/abs/1907.11493 (138 pages).
**Read:** PDF pages 1-28 (all of the main text), as text. Of the tables only one line of Table 1 (p. 38: the event rates 0.1 and 0.5). Not read: references, the other tables, charts and supplement.
**Used by card:** R1

## In short
Shrinking pulls the weights of a small model towards zero, so that it does not trust its few examples too much. On average this helps. But for one single dataset it can go wrong, and most often when data is scarce, so exactly when we need it. Shrinking is no excuse for too few examples.

## What they did
- **Data:** made up by computer: 60 situations, 1,000 runs each (pp. 15, 17). Events were 1 in 10 or 1 in 2 rows (p. 38). Medical background.
- **Thefts:** none in this source.
- **Method:** normal logistic regression against six ways of shrinking, among them ridge, LASSO and Firth's correction (pp. 9-15).
- **Test:** on 1,000,000 new made-up people. Main measure: calibration slope, which shows whether predicted chances are too extreme (below 1) or too careful (above 1) (pp. 16, 18).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Shrinking improves the predicted chances on average | only in charts | 20, 24 |
| But the result differs more from one dataset to the next than without shrinking (except Firth) | only in charts | 21, 24 |
| The amount of shrinking chosen usually goes *against* the amount needed: it "often does least when it is needed most" | negative correlation in most situations | 22, 24 |
| Ridge with a strength chosen by cross-validation tends to shrink too much | only in charts | 20, 24 |
| Ridge ranked people best when the inputs were correlated | only in charts | 20-21 |
| Firth's correction: small but steady improvement, no strength to choose | only in charts | 25 |
| Advice for few examples: do not build the model, collect more, or cut the number of inputs beforehand | not a number | 25, 28 |

## How far can we trust it?
**The authors say:** the study was not made to name one best way of shrinking (p. 26). Settings with very low event rates need more work (p. 28).

**We see:**
- They judge the predicted *chances*. We mainly need the *order* of logins (the top 1%).
- All events come from one stable world; ours change over the months.

## What we learn for version 3
- **Use:** fix the few inputs beforehand (three scores), and show how much the weights move when the top model is trained again on other samples of the thefts.
- **Use:** a fixed, plain strength of shrinking instead of a long search on about 100 thefts.
- **Avoid:** "we used regularisation, so 100 thefts are enough".
- **Against our plan:** the advice for scarce data is "a simpler model or no model". For us that means a rule without training (an average, a maximum) must be a serious candidate for decision 6.
- **Still open:** the same test for very rare events, judged at 1% false alarms.
