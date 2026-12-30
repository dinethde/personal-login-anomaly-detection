# Bouman, Bukhsh and Heskes (2023): how many ways to find odd rows do we need?

**Full reference:** Bouman, R., Bukhsh, Z. and Heskes, T. (2023) 'Unsupervised anomaly detection algorithms on real-world data: how many do we need?', *arXiv*, 2305.00735 (version 1). Available at: https://arxiv.org/abs/2305.00735
**Opened:** 30 December 2026, the arXiv PDF (28 pages)
**Read:** pages 1 to 22 as text, up to the start of the references. Not read: the full result tables of the appendix (p.23 to 28)
**Used by card:** R2

## In short
The authors compared 32 ways of finding odd rows without marks on 52 real datasets. Simple methods, such as the distance to near neighbours and isolation forest (random trees that see how fast a row can be separated), came out on top. Plain autoencoders were about average. The authors conclude that a toolbox of three simple methods is enough.

## What they did
- **Data:** 52 public tables of numbers from medicine, networks, finance and more. One is the card fraud set with 473 frauds after repeated rows were removed (p.9).
- **Thefts:** no account theft. The odd rows are "real", often the smaller class of a public dataset.
- **Method:** each method ran with several sensible settings and the results were averaged, because without marks nobody could choose the best setting (p.6). Repeated rows were removed (p.8). The list has plain autoencoders (AE) and two methods on top of groups: CBLOF and u-CBLOF (distance to a group, where u- means group size is not used as a weight).
- **Test:** no training and test split; every row is scored once (p.10). Measure: AUC (0.5 is guessing, 1 is perfect), with a statistical test over all datasets. Three datasets where nearly all methods failed were left out (p.10).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Average AUC over all datasets | Isolation forest (extended) 0.773, k-th neighbour 0.769, u-CBLOF 0.741, one-class SVM 0.723, **autoencoder 0.720**, CBLOF 0.519 | p.12, Table 3 |
| Autoencoders | "perform about average"; other deep methods do badly. Reasons the authors suggest: made for pictures, and hard to set | p.13 |
| Odd rows far from everything ("global" sets) | Isolation forest (extended) 0.824, k-th neighbour 0.785, autoencoder 0.782, u-CBLOF 0.776 | p.19, Table 5 |
| Odd rows close to a normal group ("local" sets) | nearest neighbours 0.740, u-CBLOF 0.635, autoencoder 0.528 | p.17, Table 4 |
| A small detail can ruin the group idea | CBLOF is "by far the worst"; without the size weight it is normal again | p.13 |
| Advice | k-th neighbour if you do not know the kind; isolation forest for far-away rows | p.21 |

## How far can we trust it?
- **Limits the authors name:** no general guide exists for building a good network without marks, and their tables are small for deep learning (p.20). The split into "local" and "global" may be too simple (p.20, 21).
- **Limits we see:** only number columns, while a login is mostly categories. No time order, no false-alarm limit. This is version 1 on arXiv; a later journal version may have changed numbers. Nothing about logins.

## What we learn for version 3
- **Use:** for far-away rows the autoencoder and the group method are nearly equal (0.782 and 0.776). The simplest that works is the better choice.
- **Use:** k-means groups can give a score in more than one way. Use the plain distance to the nearest centre, not weighted by group size, and say so.
- **Avoid:** picking settings by looking at the thefts that are then used for scoring.
- **Against our plan:** isolation forest and near neighbours beat both k-means and autoencoders here, and they are not in our competition. But in our own pattern search isolation forest did poorly on the Norway logins, so this need not carry over.
- **Still open:** no hand-made rule was tested.

This part is our own thinking, not the source's.
