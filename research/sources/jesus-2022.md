# Jesus et al. (2022): Bank Account Fraud, a made-up dataset built from real fraud

**Full reference:** Jesus, S., Pombal, J., Alves, D., Cruz, A.F., Saleiro, P., Ribeiro, R.P., Gama, J. and Bizarro, P. (2022) 'Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation', *36th Conference on Neural Information Processing Systems (NeurIPS 2022), Datasets and Benchmarks Track*. Data and datasheet: https://github.com/feedzai/bank-account-fraud
**Opened:** 30 December 2026, our two PDFs: the paper (13 pages) and its datasheet (8 pages), as extracted text
**Read:** the paper, pp. 1 to 10 in full and the reference list pp. 10 to 13; the datasheet, pp. 1 to 8 in full. Not read: the paper's appendix (it is not in our copy). The values in Figure 2 were read from the text about it, not from the plot.
**Used by card:** R7

## In short
There are few open fraud datasets, because banks cannot share customer records. The authors, most of them at the fraud company Feedzai, trained a generator on real applications to open a bank account online and published 6 million made-up applications. Each row is one application, marked as fraud or not. The data keeps two real problems: fraud is rare, and it changes over the months. They show that the model that is best on one version of the data is not always best when the pattern changes later.

## What they did
- **Data:** six datasets of 1 million rows and 30 clues each, over eight months (paper p. 2; datasheet p. 1). The rows are **synthetic**: made by a CTGAN, a pair of neural networks that learns to produce rows that look like the real ones. Random noise was added to the real data first, to protect people (paper p. 5). The real data covers February to September; the year is not said (paper p. 4).
- **Thefts:** made-up rows that copy real, confirmed fraud. The fraud is **opening a new account** with a stolen or invented identity, not taking over an existing account (paper p. 4). Fraud is 0.85% to 1.5% of the rows, depending on the month, and higher in later months (paper pp. 4 to 5). The real marks were collected several months after each application (datasheet p. 3).
- **Method:** 100 LightGBM models (many small decision trees added together) with different settings were trained on each of the six datasets (paper p. 8).
- **Test:** a split by time: the first six months to learn, the last two to test (paper p. 6). The six versions differ in how the age groups are made unequal; two of them change after month six (paper pp. 7 to 8).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Size of the suite | 6 datasets of 1 million rows each, 30 clues, 8 months | Paper p. 2; datasheet p. 1 |
| Splitting by time is "common practice in the fraud domain", because recent data is closer to what a live model will meet | First 6 months to learn, last 2 to test | Paper p. 6 |
| How they score: fix the false alarms, then count the caught fraud. They say clients in fraud detection typically ask for this | Share of all fraud caught, at 5% of honest applications wrongly flagged | Paper p. 6 |
| When the pattern changes after training, models get worse. This is the case for Variant IV against II, and "much more pronounced" for V against III | No number in the text; shown in Figure 2 | Paper p. 9 |
| The best models on the base data were not always the best on the versions that change over time | No number in the text | Paper p. 9 |
| Honest older applicants (over 50) were flagged much more often than younger ones by the top models | The lower false alarm rate was about 0.3 of the higher one: more than three times as many flags | Paper p. 9 |
| Rows have no links to each other | "no relationships between individual instances" | Datasheet p. 4 |
| The clues hold no user number, country name or network number. Close ones: `foreign_request` (yes or no), `device_os`, `device_distinct_emails`, `month` | 30 clues, listed one by one | Datasheet pp. 2 to 3 |
| The authors themselves advise a separate part for choosing settings and thresholds, or a sliding window over the months | Advice, not tested | Paper pp. 9 to 10 |
| Licence | CC BY-NC-ND 4.0: name the authors, no commercial use, no changed copies shared | Datasheet p. 7 |

## How far can we trust it?
**Limits the authors name**
- The generator may make rows that do not look like real ones (datasheet p. 4).
- Marks exist only for applications that passed the first checks (paper pp. 2 to 3).
- Applicants filled in many fields themselves, so some are wrong (paper p. 9).
- Models trained on it should not be used on real fraud (paper p. 9; datasheet p. 7).

**Limits we see**
- Their split has no separate validation part: the 100 models are compared on the same two test months. "The best model" is therefore picked on the test.
- The paper comes from a company that sells fraud detection. The data was reviewed for a NeurIPS track, but the real data cannot be checked.
- 5% false alarms is five times more than our limit of 1%.

## What we learn for version 3
- **Use:** the way of scoring: fix false alarms first, then count catches. The split by time. Choosing settings on their own months, not on the test. Showing false alarms for each group of people.
- **Avoid:** using this data as a second test. It has no user number, so "different from this person's habits" cannot be computed, and no country or network number, so none of our three specialists can run on it. It is also another crime.
- **Against our plan:** the method that wins on earlier months may lose later when thieves change (paper p. 9). Our winner for each specialist is chosen on earlier months only, so the same can happen to us.
- **Still open:** how much a login model loses when the thief changes, and how to show luck with few thefts. With about 11,000 frauds in a million rows, luck was a small problem for them; with 34 thefts it is a large one for us.
