# Raschka (2018): comparing two models on the same cases

**Full reference:** Raschka, S. (2018) *Model Evaluation, Model Selection, and Algorithm Selection in Machine Learning*. arXiv:1811.12808. Available at: https://arxiv.org/abs/1811.12808 (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from arXiv, as extracted text
**Read:** the abstract (p. 1), pp. 35 to 38 (up to "Multiple Hypotheses Testing") and most of p. 43. Not read: everything else, of 49 pages.
**Used by card:** R7

## In short
Two models tested on the same cases should be compared case by case. The cases that both get right or both get wrong say nothing about which is better. Only the cases where they differ count. The McNemar test asks whether that split could be luck. With few such cases one should calculate the exact chance instead of using the quick formula.

## What they did
- **Data:** invented examples with 10,000 test cases (p. 36).
- **Thefts:** none.
- **Method:** a teaching text that brings together earlier work, among it Dietterich (1998), which we could not open.
- **Test:** none of its own on these pages, only examples.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Comparing two percentages as if they came from different test sets is not right when the set is the same. McNemar is preferred | no number | p. 35 |
| Only the two "one right, the other wrong" counts matter | no number | p. 36 |
| Example: accuracies of 99.7% and 99.6%, and the split is 11 to 1 | chance (p-value) 0.0039: a real difference | p. 37 |
| Example: the same accuracies, but a split of 25 to 15 | 0.1138: could be luck | p. 37 |
| With small counts, use the exact calculation (like tossing a coin for each case where the models differ) | the quick formula is good when both counts are above 50 | pp. 37 to 38 |
| McNemar has few false "wins" and needs only one run of each model | no number | p. 43 |

## How far can we trust it?
**Limits the author names:** the quick formula is not reliable for small counts (p. 38). McNemar is a good choice "if the datasets are relatively large" or the models can only be trained once (p. 43).
**Limits we see:** not peer-reviewed as far as we can see; a review by one author. Our set is not large, so McNemar will often answer "cannot tell". The test treats the cases as independent, and ours partly are not.

## What we learn for version 3
- **Use:** for the same thefts, a small table: caught by both, only by the new model, only by the old model, by none. Add the exact chance.
- **Avoid:** comparing 26 of 34 with 21 of 34 from two different sets of thefts. That is not a paired comparison.
- **Against our plan:** "beats version 2's best" (decision 10) can hardly be shown. Our own sum: if v2 catches 29 of 34 and version 3 catches all 34, the split is 5 to 0 and the chance is 0.0625, still above the usual limit of 0.05.
- **Still open:** both models must stop the same share of honest logins for this to be fair. The text does not treat alarm lines.
