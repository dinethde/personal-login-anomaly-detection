# Micci-Barreca (2001): trust a small group a little, a big group a lot

**Full reference:** Micci-Barreca, D. (2001) 'A Preprocessing Scheme for High-Cardinality Categorical Attributes in Classification and Prediction Problems', *ACM SIGKDD Explorations Newsletter*, 3(1), pp. 27-32. doi: 10.1145/507533.507538. https://dl.acm.org/doi/pdf/10.1145/507533.507538
**Opened:** 30 December 2026, the PDF on the publisher's site (6 pages)
**Read:** all 6 pages, as text; some formulas were damaged in the text copy. Page numbers below are the printed ones: 27 is the first page of the PDF
**Used by card:** R5, R3

## In short
How risky is a postcode with only two customers? The share of bad cases there means little. The author blends two numbers: the share in this small group, and the share in the whole population. The more cases the group has, the more its own number counts. With no cases, only the population counts. The idea is called *empirical Bayes* or *shrinkage*. The author worked on internet fraud detection.

## What they did
- **Data:** none tested. The paper explains a method.
- **Thefts:** none in this source. The author's job was fraud detection for internet shops (p. 32).
- **Method:** blended value = w x (own share) + (1 - w) x (share of everybody). The weight w grows from 0 to 1 with the number of cases (pp. 28, 29).
- **Test:** none. The author says a comparison of the weights is still needed (p. 32).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Large group: trust its own number. Small group: use the number of everybody | w near 1, w near 0 | 28 |
| A simple weight with one setting m: w = n / (n + m), where n is the number of cases | with n = m, both count half (our reading of the formula) | 29 |
| An S-shaped weight has a second setting that says how fast trust grows | half at n = k | 29 |
| How to choose m from the data: compare the spread *inside* a group with the spread *between* groups. More noise inside means a larger m | formula | 29 |
| Several levels: a postcode falls back on its larger area, and that on the whole country. IP addresses are named as another example of such levels | formula | 31 |
| An unseen or missing value gets the number of everybody | | 28-30 |
| Learn these tables on the training part only | | 28, 30 |

## How far can we trust it?
**The author says:** which weight is best was not tested (pp. 31, 32).

**We see:**
- No result at all, only a method, but the statistics behind it are old and well known.
- Written for "how risky is this postcode", not for "how normal is this login for this person". The blending is the same; the use for persons is our step. Freeman et al. (2016) do nearly this for logins.

## What we learn for version 3
- **Use (decision 7):** "normal for this person" = w x person + (1 - w) x everybody, with w = n / (n + m) and n = earlier logins. At a first login w = 0, so only everybody counts. There is one setting, m, which can be explained in one sentence.
- **Use (specialist 2):** the same formula for the share of thefts on a network: one theft among two logins must not look like 50%.
- **Avoid:** a hard switch ("from 10 logins on, use the person"). It is the extreme case of the S-shaped weight (p. 29) and makes scores jump.
- **Against our plan:** none found.
- **Still open:** the best m for our data: [TO FILL: chosen on earlier months].
