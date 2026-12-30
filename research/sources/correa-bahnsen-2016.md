# Correa Bahnsen et al. (2016): clues made from a customer's recent payments

**Full reference:** Correa Bahnsen, A., Aouada, D., Stojanovic, A. and Ottersten, B. (2016) 'Feature engineering strategies for credit card fraud detection', *Expert Systems with Applications*, 51, pp. 134-142. doi: [10.1016/j.eswa.2015.12.030](https://doi.org/10.1016/j.eswa.2015.12.030)
**Opened:** 30 December 2026, our PDF copy (9 pages)
**Read:** the text of all 9 pages, with the appendix. The bar charts (Figures 4 to 7) were read only through their captions and the text
**Used by card:** R3

## In short
One payment on its own says little. The authors count what the same customer did in the last hours, and ask whether the time of day is usual for that customer. They tested these clues with real card fraud. Adding counts of recent behaviour saved much more money than the raw details alone. The paper counts **payments**, not earlier **frauds**: it is a source for time windows, not for a fraud share of a network.

## What they did
- **Data:** a large European card company, January 2012 to June 2013. The full set has 120,000,000 payments. The tests use a chosen part of 236,735 payments, picked because most fraud happens there (p.6).
- **Thefts:** real, marked by the card company. 40,000 in the full set (the paper gives 0.025%; by our own sum it is about 0.033%), and 1.50% of the chosen part (p.6).
- **Method:** for each payment, take the same customer's payments of the last *t* hours, then use their number and their total amount as clues (p.4). A second set counts only past payments that share something with the new one, such as the same country and type. Time windows: 1, 3, 6, 12, 18, 24, 72 and 168 hours (p.4). A third set asks if the time of day fits a range learned from the customer's past, on a clock-shaped curve (the von Mises distribution) (p.5).
- **Test:** 50% training, 25% validation, 25% testing (p.6). The paper does not say whether the split was by date. Compared: one tree, logistic regression, a random forest, and versions of these that take money into account. The measure is **savings**: money saved compared with using no model.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Raw details plus simple counts, against raw details alone | savings doubled on average | p.6 |
| Adding the richer counts (same country and same type, for example) | 16.4% more savings | p.7 |
| Adding the time-of-day clues | 13% more savings in the text and abstract; the caption of Figure 6 says 16.4% | p.1, 7, 8 |
| Richer counts without the simple ones | worse than the simple ones | p.7 |
| Old information loses value: customers' habits are "not expected to remain constant over the years" | not a number | p.4 |
| Windows used earlier by Whitrow et al. | 24, 60 or 168 hours | p.4 |
| Shortest history they advise for a usual-hours clue | the previous 7 days | p.6 |
| Average of 2:00, 3:00, 22:00 and 23:00 is 12:30, when nobody paid: hours need a circle, not a normal average | an example | p.4 |

## How far can we trust it?
- **Limits the authors name:** they could not discuss the exact clues or what each one adds, because of the company's data (p.8). Counting many clues for each payment may be too slow for a live system (p.8).
- **Limits we see:** the tested part has far more fraud than reality (1.50%). "Savings" depends on the amounts, so it says nothing about our 1% limit. No ranges for luck are given. If the split was not by date, the results may be too good.

## What we learn for version 3
- **Use:** a time window is a normal, simple way to forget old events. Always count only what came **before** the login.
- **Use:** a count for a group (country and network together) can add something to the plain counts, but keep the plain ones too.
- **Avoid:** the time-of-day clue: our file's times were partly randomised by its makers.
- **Against our plan:** windows here are 1 hour to 7 days, about habits. With 141 thefts in a year, such short windows would leave almost every network empty. The paper gives **no** support for a longer window for thefts.
- **Still open:** how to count confirmed frauds of a shop or network, and how to treat small groups. The paper does neither.

This part is our own thinking, not the source's.
