# Grinsztajn et al. (2022): trees against neural networks on tables of data

**Full reference:** Grinsztajn, L., Oyallon, E. and Varoquaux, G. (2022) 'Why do tree-based models still outperform deep learning on tabular data?', *NeurIPS 2022 Datasets and Benchmarks Track* (published title: '... on typical tabular data?'). Read as arXiv: https://arxiv.org/abs/2207.08815
**Opened:** 30 December 2026, the arXiv PDF (33 pages)
**Read:** the abstract on 1, pages 3 and 4 (4 up to the list of models), the text of the first half of 5, the end of 8 (limits and conclusion). The curves in Figures 1 and 2 were not looked at. Not read: 2, 6, 7, 9 to 33
**Used by card:** R4

## In short
A careful comparison on 45 datasets: forests and gradient boosting beat neural networks on normal tables with about 10,000 rows, with far less computing.
It is often cited as "trees are best". But it does not test logistic regression, and it is built on balanced data without change over time. Our problem is neither.

## What they did
- **Data:** 45 public tables; at most 10,000 training rows in the main part (p.3).
- **Thefts:** not the topic.
- **Method:** random forest, gradient boosting and XGBoost against several neural networks. Each got about 400 rounds of random search for good settings on each dataset (p.4).
- **Test:** settings chosen on a validation part, score on a separate test part, measured by accuracy (p.4).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Tree-based models stay the best on medium-sized tables, also with little computing | words and curves | p.1, 8 |
| **Classes made equal:** half of the rows in each class | 50% and 50% | p.3 |
| **No data that changes over time** | "We remove stream-like datasets or time series" | p.3 |
| **Datasets where logistic regression comes close are removed** as "too easy" | within 5% of both a neural network and boosting | p.3 |
| Categories with more than 20 values removed | | p.3 |
| Very small and very large data, and many-valued categories | named as open questions | p.8 |

They cite an older study for the claim that trees beat logistic regression (Fernández-Delgado et al. 2014, p.3); we did not open it.

## How far can we trust it?
**Limits the authors name**
- They do not know how it looks on very small or very large data, or with many-valued categories (p.8).

**Limits we see, for our use**
- A rare class, change over time and the network number (a category with thousands of values) are exactly what was taken out.
- Because "close" datasets were removed, the benchmark cannot tell how often regression is good enough.
- Accuracy says nothing about 1% false alarms.

## What we learn for version 3
- **Use:** if we want a "many trees" rival, gradient boosting is a sensible choice, and there is no reason to add a neural network for the careful thief.
- **Use:** same number of tuning rounds for every model.
- **Avoid:** citing this paper as proof that boosting beats regression for rare thefts. It did not test that.
- **Against our plan:** if clues matter in combination, trees may have an advantage that regression cannot reach, also here.
- **Still open:** regression against trees on rare, changing data. [kawase-2019.md](kawase-2019.md) is closer.

This part is our own thinking, not the source's.
