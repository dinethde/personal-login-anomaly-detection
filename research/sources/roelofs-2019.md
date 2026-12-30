# Roelofs et al. (2019): is using a test set again really harmful?

**Full reference:** Roelofs, R., Fridovich-Keil, S., Miller, J., Shankar, V., Hardt, M., Recht, B. and Schmidt, L. (2019) 'A Meta-Analysis of Overfitting in Machine Learning', *Advances in Neural Information Processing Systems 32 (NeurIPS 2019)*. Available at: https://proceedings.neurips.cc/paper/2019/file/ee39e503b6bedf0c98c388b7e8589aca-Paper.pdf (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from NeurIPS, as extracted text
**Read:** pp. 1 to 9. Not read: the references (pp. 10 to 11) and the separate appendix. The figures were read only through their captions and the text.
**Used by card:** R7

## In short
In Kaggle contests people send in answers again and again and see a score each time. The final winner is decided on a second part of the data that nobody saw. The authors compared both scores for 120 contests. They found little sign that looking many times made the first score misleading. The exceptions mostly had very small test sets, or two parts that were not alike.

## What they did
- **Data:** 120 classification contests, each with at least 1,000 entries (pp. 2, 3).
- **Thefts:** none; mixed subjects.
- **Method:** compare the score on the part that was seen often with the score on the part used once (p. 3).
- **Test:** plots for all entries and for the best 10%, plus a check whether a gap is larger than luck (pp. 4 to 6).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Little or no sign of harm from repeated looks | 120 contests; one had up to 35,000 entries | pp. 2, 8, 9 |
| Size of the effect among the best entries, where it could exist | typically less than 1 point of accuracy | pp. 2, 5 |
| Exceptions: a contest with 90 public test cases, one built from only 7 people, others with 100 or 209 final test cases | gaps larger than usual. The authors call them outliers and do **not** count them as examples of harm from repeated looks (p. 7) | pp. 5, 7 |
| Suggested smallest test set to be safe from this harm | at least 10,000 cases, "reasonable", but not yet a firm rule | p. 7 |
| Data that change between learning and test may be a bigger danger than looking twice | no number | p. 9 |

## How far can we trust it?
**Limits the authors name:** they cannot rule out every form of the problem (p. 8). For measures other than accuracy they had no measure of luck (p. 8).
**Limits we see:** peer-reviewed. In these contests both parts were mostly drawn at random from the same data, so nothing changed over time. Accuracy is not our measure: we count catches of a very rare event. Our test holds 34 thefts, much closer to their exceptions than to their normal case.

## What we learn for version 3
- **Use:** as the honest other side. Having seen September to November does not make those numbers worthless. With few, simple choices the harm may be small.
- **Use:** its last point: the way thieves change between months may matter more than our second look. So show each month.
- **Avoid:** quoting it to call our seen months "fresh". The safe size it names is about 10,000 cases, and we have 34 thefts.
- **Against our plan:** if repeated looks do little harm, then locking everything away is worth less than having more thefts to test on. This speaks for using all months, clearly labelled as seen.
- **Still open:** no study of rare events with this few cases was found in it.
