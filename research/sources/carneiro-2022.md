# Carneiro et al. (2022): using columns with very many values in card fraud

**Full reference:** Carneiro, E.M., Forster, C.H.Q., Mialaret, L.F.S., Dias, L.A.V. and da Cunha, A.M. (2022) 'High-Cardinality Categorical Attributes and Credit Card Fraud Detection', *Mathematics*, 10, 3808. doi: [10.3390/math10203808](https://doi.org/10.3390/math10203808)
**Opened:** 30 December 2026, the free PDF (copy on Semantic Scholar, 23 pages)
**Read:** pages 1 to 20 as text, up to the start of the conclusion. Not read: the rest of the conclusion, the references
**Used by card:** R3

## In short
Some columns have hundreds of values: postcodes, kinds of shop. Many people throw them away. The authors give each value its share of fraud and then put values with about the same share into one group. On real card data this was better than leaving the columns out. The paper also says how slowly frauds are found at a real bank.

## What they did
- **Data:** two small real sets from a Brazilian bank, December 2013 to April 2014: 11,829 and 27,569 payments (p.10, 11). A third set is simulated.
- **Thefts:** real, but few: 40 and 51 frauds. In the simulated set 2,145 (p.10, 11).
- **Method:** plain share = frauds with this value / payments with this value (p.6), then grouping. No shrinking. A small neural network decides.
- **Test:** 10 parts taken at random, not in time order (p.12). The share is worked out on the training part only (p.8, 12).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Frauds found within two months | around 80% (they cite another study for it) | p.2 |
| Customers can dispute a payment for | 180 days | p.2 |
| Real alarms among all alarms of the bank's rule system | roughly 10% | p.2 |
| Set 1 (40 frauds): with the many-value columns | better on all three measures; for example part 1: F-1 from 0.47 to 0.75 with the grouped shares, and 0.76 with one yes/no column for each value (F-1 joins "how many caught" and "how many alarms right"; 1 is perfect) | p.14 |
| Set 2 (51 frauds) | better on F-1, but **no significant gain** on the precision-recall area; with the grouped shares the AUC was significantly **lower** than without the columns | p.16, 18 |
| Values not seen before | go to a standard group | p.8 |
| Work out the shares on a part of the data only | advised, to avoid learning by heart | p.8 |

## How far can we trust it?
- **Limits the authors name:** names of the columns are secret (p.13).
- **Limits we see:** 40 and 51 frauds are very few, like our case. Random parts let the future help the past. The 80% comes from another paper that we did not open.

## What we learn for version 3
- **Use (waiting time):** a bank needed up to two months for about 80% of its frauds. So also test a wait of 30 or 60 days, not only 7.
- **Use:** shares worked out on earlier data only; new networks go to a standard value.
- **Avoid:** plain shares without a brake: they do not discuss that 1 of 2 looks worse than 10 of 1,000.
- **Against our plan:** on one of the two real sets the gain was not clear.
- **Still open:** the waiting time for logins instead of payments.

This part is our own thinking, not the source's.
