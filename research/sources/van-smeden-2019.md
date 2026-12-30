# van Smeden et al. (2019): how many examples does a small logistic regression need?

**Full reference:** van Smeden, M., Moons, K.G.M., de Groot, J.A.H., Collins, G.S., Altman, D.G., Eijkemans, M.J.C. and Reitsma, J.B. (2019) 'Sample size for binary logistic prediction models: Beyond events per variable criteria', *Statistical Methods in Medical Research*, 28(8), pp. 2455-2474. doi: 10.1177/0962280218784726. Open copy: https://pmc.ncbi.nlm.nih.gov/articles/PMC6710621/
**Opened:** 30 December 2026, the open web copy at PubMed Central. The publisher's page did not load.
**Read:** the whole article text (sections 1 to 6). It has no page numbers, so sections are cited. Formulas and charts were not visible in the text; the web appendix was not read.
**Used by card:** R1

## In short
A well-known rule says: have at least 10 events (for us: thefts) for each input of a logistic regression. The authors show by large simulations that this rule is a weak guide. What counts is the number of inputs, the total number of rows and how rare the event is. With few events, "shrinking" the weights (pulling them towards zero) usually helps, and picking inputs by p-value usually hurts.

## What they did
- **Data:** all made up by computer: 4,032 different situations, 5,000 runs each (section 3.2). The background is medicine.
- **Thefts:** none in this source. "Events" are made-up illnesses.
- **Method:** nine ways to fit a logistic regression with 4, 8 or 12 inputs, from 3 to 50 events for each input. Events were 1/2 to 1/16 of the rows (Table 1).
- **Test:** each model is tested on a large new set with about 5,000 events.

## What the source says

| Finding | Number | Section |
|---|---|---|
| The rule of 10 has no strong link with how good the model is later | alone it explains 28.5% to 43.2% of the differences in prediction error. Rows, rarity and number of inputs together explain 93.5% to 99.2% | 4.3 |
| Shrinking helps with few events | seen at 5 and 10 events per input; small difference at 50 | 4.1.1 |
| Best way of shrinking for ranking and for error | ridge (all weights pulled towards zero); only ridge was clearly better in ranking | 4.1.1, 5.1 |
| Price of ridge | it pulled a little too much: predictions too close to the middle | 4.1, 5.1 |
| Dropping inputs by p-value | generally made predictions worse, "even at" 50 events per input | 4.1.2, 5.1 |
| Firth's method (another way of shrinking) | its chances come out too high on average when events are rare | 4.1, 5.1 |
| No single minimum number should be used | "general single threshold values should be avoided" | 5.2 |

## How far can we trust it?
**The authors say:** do not carry the results far outside the tested situations. For very rare events their formulas may give models that are unacceptably poor (sections 5.1, 5.3).

**We see:**
- Rarest event here: 1 in 16. Our thefts are far rarer. So this paper supports the *direction* (few inputs, shrink), not a promise for our case.
- In the simulation the model has the right form and new data look like old data. Our thieves change over time.

## What we learn for version 3
- **Use:** three inputs and about 100 thefts is about 33 thefts per input. That is not hopeless for a small logistic regression. (The division is ours.)
- **Use:** ridge, which is the normal setting ("L2") of logistic regression in scikit-learn, and no picking of inputs by p-value.
- **Avoid:** writing "we have more than 10 per input, so it is fine". The paper says that is not a good reason.
- **Against our plan:** each extra input of the top model (number of earlier logins, products of scores) uses up part of our few thefts. And only thefts that the three specialists did *not* learn from may be counted.
- **Still open:** what happens with 100 events in millions of rows.
