# Kapoor and Narayanan (2022): how leaks make results look too good

**Full reference:** Kapoor, S. and Narayanan, A. (2022) *Leakage and the Reproducibility Crisis in ML-based Science*. arXiv:2207.07048v1. Available at: https://arxiv.org/abs/2207.07048 (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from arXiv, version 1, as extracted text
**Read:** pp. 1 to 9 and the conclusion on p. 10. Not read: the references and appendices, up to p. 29.
**Used by card:** R7

## In short
A "leak" means that a model gets to know something it could not know in real life, for example about the test data. The authors found this problem in 17 fields, touching 329 papers. They list eight kinds of leak. They then checked papers that predict civil wars. Once the leaks were repaired, the complex models were hardly better than plain logistic regression.

## What they did
- **Data:** 20 earlier review papers from 17 fields (pp. 1, 2). For their own check: 12 papers on civil war that shared code and data (p. 8).
- **Thefts:** none; not about logins or fraud.
- **Method:** they sorted the errors into eight kinds and wrote a form ("model info sheet") in which a researcher must argue why there is no leak (pp. 5 to 7).
- **Test:** for the civil war papers, they repeated the study with the error corrected and compared the scores (pp. 3, 8).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Papers touched by errors, found in 20 review papers | 329 papers in 17 fields. The authors call this a lower limit | pp. 2, 4 |
| Leak kinds that matter for us: the same data for learning and testing; choosing clues with the test data; preparing the data (for example scaling) on learning and test data together | no number | p. 5 |
| Leak in time: learning on data later than the test | no number | p. 5 |
| Leak through people: the same people in learning and test, when the claim is about new people | no number | p. 5 |
| Leak through choice: a test set that is not like the real case, for example with the doubtful cases taken out | no number | p. 6 |
| Civil war: four of 12 papers had errors, exactly the four that said complex models beat logistic regression. One lead shrank after repair | AUC lead from 0.14 to 0.01 (AUC: how well a score ranks cases, 1 is perfect) | p. 8 |
| Most of the 12 papers gave no measure of luck when comparing models | 9 of 12 | p. 8 |
| Example of luck with few cases: a test with only 11 real events | AUC 0.85, but the range that luck allows is 0.66 to 0.95 | p. 9 |

## How far can we trust it?
**Limits the authors name:** the survey is not a complete, systematic one (p. 4). Their form cannot show that its own answers are true, and filling it in needs some knowledge (pp. 7 to 8).
**Limits we see:** we read the first arXiv version, not a journal version. The case study is one small field. It shows that leaks can be large, not how large ours are.

## What we learn for version 3
- **Use:** three questions for each clue and each step. Could we know this at the moment of the login? Did test months help to choose it? Is the test like real life?
- **Use:** a range for luck beside every result, as in the example with 11 events. We have 34 thefts, or 4 among the later kept-out people.
- **Use:** say clearly that a person can be in both the learning and the test months. That is fair for "the next month for the same service", but it is not a test on new people.
- **Avoid:** scaling numbers with averages that include later months. The pattern search did this for its own first months.
- **Against our plan:** where complex models seemed better than logistic regression, it was a leak each time in this study. If our combined model wins, look for a leak first.
- **Still open:** it gives no way to repair a test set that was already looked at.
