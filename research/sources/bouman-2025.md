# Bouman and Heskes (2025): autoencoders can miss very odd rows

**Full reference:** Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864 (version 1). Available at: https://arxiv.org/abs/2501.13864
**Opened:** 30 December 2026, the arXiv PDF (14 pages)
**Read:** pages 1 to 10 as text, up to the conclusion. The formulas were followed only in outline. Not read: the references and the appendix (p.11 to 14)
**Used by card:** R2

## In short
An autoencoder is a network that learns to copy normal rows. The usual idea: a row that is copied badly must be odd. The authors show that this idea can fail. A row can lie far away from all normal rows and still be copied almost perfectly, so no alarm goes off.

## What they did
- **Data:** small made-up tables with two columns, and MNIST (pictures of handwritten digits) (p.6, 8).
- **Thefts:** none. The odd rows are made up on purpose.
- **Method:** a proof for simple (linear) autoencoders; then tests with real networks and two kinds of building block, ReLU and sigmoid (p.4 to 9).
- **Test:** the authors searched for odd points with a tiny copying error.

## What the source says

| Finding | Number | Page |
|---|---|---|
| For linear autoencoders, points as far away as you like can have a copying error of zero | proof | p.4, 5 |
| ReLU networks trained on two-column tables also copy points far outside the training rows | shown in Fig. 1 | p.6 |
| Sigmoid networks fail this way less often, but can fail between two groups of normal rows | shown in Fig. 1 | p.6, 7 |
| Digits: a strange made-up picture had an error of 0.014; the best-copied normal picture had 8.47 | one example | p.8 |
| It does not happen each time. It depends on the random start and the data, and without marks you cannot tell beforehand | not a number | p.9 |
| Advice: at least check whether the trained network copies far-away points | not a number | p.10 |

## How far can we trust it?
- **Limits the authors name:** the problem does "not seem to arise in every case" (p.9).
- **Limits we see:** the odd points were searched for on purpose; the paper does not say how often real odd rows are missed. No login or fraud data. A preprint in the copy we read.

## What we learn for version 3
- **Use:** if the autoencoder competes, add a small test: give it made-up logins with a very rare country and a very rare network, and check that rarer always gives a higher score. A rule passes this test by its design.
- **Avoid:** showing a low copying error as proof that a login is safe.
- **Against our plan:** a far-away thief is exactly the kind of point an autoencoder may copy well by accident. That is an argument against it for specialist 1.
- **Still open:** how often this happens on login clues.

This part is our own thinking, not the source's.
