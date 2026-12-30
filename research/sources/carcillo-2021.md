# Carcillo et al. (2021): do scores for "odd" payments help a fraud model?

**Full reference:** Carcillo, F., Le Borgne, Y.-A., Caelen, O., Kessaci, Y., Oblé, F. and Bontempi, G. (2021) 'Combining unsupervised and supervised learning in credit card fraud detection', *Information Sciences*, 557, pp. 317-331. doi: 10.1016/j.ins.2019.05.042. Journal page: https://www.sciencedirect.com/science/article/pii/S0020025519304451. Volume and pages from the publisher's record at Crossref (30 December 2026), because the copy we read does not show them
**Opened:** 30 December 2026, the authors' preprint of 13 April 2019 on ResearchGate (27 pages)
**Read:** pages 1 to 23 as text. The bar charts (Figures 2 to 5, 7, 8) were read only through the text around them. Not read: the references
**Used by card:** R2, R3, R1, R5

## In short
A card company's model learns from marked frauds. The authors asked: does it get better if we add scores that say how odd a payment is, made without marks? They tried three views: odd for everybody, odd for this card, and odd for a group of similar cards made with k-means. The first two did not help. The group view helped a little on one measure, but not for the 100 riskiest cards a day. The strongest clue of all was the earlier risk of the shop.

## What they did
- **Data:** 76 million real card payments of 2016 from the company Worldline (p.11).
- **Thefts:** real, 0.36% of the payments (p.11). Marked after customers complained or after an investigation (p.2).
- **Method:** five kinds of oddness score, among them a distance from the average, a copying error with one component (a very simple cousin of an autoencoder) and isolation forest (p.5). k-means puts **cards** into 10 to 5,000 groups by their spending in the last 24 hours (p.8). The scores are added as clues to a random forest.
- **Test:** training until 30 September, one week left out because marks arrive late, then 54 days of testing (p.11). Only cards with at least 10 earlier payments; cards not in the training set were left out (p.11).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Odd for everybody, added to the model | no significant gain; alone: a strong loss | p.13 |
| Odd for this card | makes the model **worse**; the authors think each card has too few payments | p.14 |
| Odd for the k-means group, all scores together | not better than without; 10 groups better than more groups | p.14 |
| Odd for the group, one good score only | significant gain in AUC-PR (precision and catch rate over all alarm levels); **no gain in the 100 riskiest cards a day** | p.18 |
| At very few alarms the model without the group score is often better | catch rate of 0 to 0.01 | p.21 |
| Most important clues in the model | risk of the shop, then risk of the shop of the previous payment | p.14, 18 |
| Nationality was turned into a number: the share of fraud for it in the **training set** | not a number | p.8, footnote |
| Waiting time before marks are used | one week | p.11 |
| Too many oddness scores at once hurt | not a number | p.21, 22 |

The bars were not read as numbers, so no sizes are given here.

## How far can we trust it?
- **Limits the authors name:** choosing the groups and their number is not simple; leaving out cards with short histories may hide some frauds (p.21).
- **Limits we see:** k-means was used to group people, not to find odd payments directly. How the "shop risk" was made is not said in the source. No full autoencoder, no hand-made rule. We read the preprint, not the printed version.

## What we learn for version 3
- **Use (specialist 2):** real evidence that a risk number for the *other side* (shop there, network here) can be the strongest clue.
- **Use:** a gap of one week between training and testing.
- **Use:** judge at the few alarms we can afford. A gain over all alarm levels can vanish at 1%.
- **Avoid:** adding many oddness scores.
- **Against our plan:** at few alarms, scores made without marks added nothing to a model that already had good clues. Specialist 1 must show that it adds something to the other two.
- **Still open:** what these scores do for people with fewer than 10 earlier events: they were left out.

This part is our own thinking, not the source's.

## Added for cards R1 and R5
Read again for this part: PDF pages 11, 13, 14, 18, 21 and 22, as text.

| Finding | Number | Page |
|---|---|---|
| A score of oddness for one card needs history. With fewer than 10 payments it "would inevitably be affected by large variance" (large random swings) | 10 payments | 11 |
| Cards that were new in the test months were left out | not a number | 11 |
| The authors' reading: "everybody" is too coarse, "this card" is too small; a group in between was the most promising | | 14, 21 |
| Adding scores that bring no new information raises the risk of learning by heart | | 13 |
| Whether joining helps depends on the measure: better over all alarm levels, not better in the first 100 cards | | 18, 22 |

- **Use (R5):** a middle level between person and everybody, for example people of the same country or network. Freeman et al. (2016) do this with levels.
- **Use (R1):** judge every way of joining at our 1%, not only over all alarm levels.
- **Against our plan (R1):** here joining oddness scores with a trained model gave no gain where few alarms are allowed.
- **Still open (R5):** new cards. This study, like Freeman's, left them out.
