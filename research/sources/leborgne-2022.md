# Le Borgne et al. (2022): a fraud handbook that counts frauds per shop terminal

**Full reference:** Le Borgne, Y.-A., Siblini, W., Lebichot, B. and Bontempi, G. (2022) *Reproducible Machine Learning for Credit Card Fraud Detection - Practical Handbook*. Université Libre de Bruxelles. https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook
**Opened:** 30 December 2026, the free web version
**Read:** chapter 3, section 3 "Baseline feature transformation", in full: https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_3_GettingStarted/BaselineFeatureTransformation.html . Parts only: section 2 (the three made-up kinds of fraud) and section 4 (how the test is split). Not read: all other chapters
**Used by card:** R3

## In short
University researchers who worked for years with a card company show how to build a fraud detector. One clue is almost our specialist 2: for each payment terminal, the share of frauds in the last 1, 7 and 30 days. They leave out the most recent week, because a fraud is only known after a complaint or an investigation.

## What they did
- **Data:** 1.75 million simulated payments, April to September 2018, 14,681 frauds.
- **Thefts:** simulated. In one kind, a terminal is bad for exactly 28 days (section 2).
- **Method:** share = frauds on the terminal / payments on the terminal, inside a window that ends one week before the payment. No payments in the window gives 0. The number of payments is given to the model as a second clue (section 3.4).
- **Test:** the test starts one week after the end of training (section 4).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Windows for the share per terminal | 1, 7 and 30 days | [section 3.4](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_3_GettingStarted/BaselineFeatureTransformation.html) |
| Waiting time before a fraud counts | 7 days, "to a first approximation" | section 3.4 |
| Why a week is reasonable | "from experience", most of the answers have come after one week | [section 4](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_3_GettingStarted/BaselineModeling.html) |
| When a week is wrong | shorter if customers report quickly, "much longer" if a fraud stays unseen for months | section 4 |
| The waiting time is a setting | it can be tuned like other settings | section 4 |
| Shrinking for terminals with few payments | not done | section 3.4 |

## How far can we trust it?
- **Limits the authors name:** one week is "simplistic" (section 4). The data is a simple simulation.
- **Limits we see:** the bad terminals are built to stay bad for 28 days, so counts over 30 days must work. That proves nothing about real networks. "From experience" is an experts' word about cards, not a measured number about logins.

## What we learn for version 3
- **Use:** the same clue, one level higher: network instead of terminal, with a wait of 7 days as a starting value.
- **Use:** try more than one wait, for example 0, 7 and 30 days, and show the result for each.
- **Use:** give the number of logins next to the share, or shrink the share. They do the first.
- **Avoid:** windows of only 1 or 7 days. With 141 thefts in a year they would be empty almost always.
- **Against our plan:** our dataset has a mark but, as far as we know, no date on which the theft was confirmed. So any waiting time is an assumption.
- **Still open:** how long the login service behind our data needed.

This part is our own thinking, not the source's.
