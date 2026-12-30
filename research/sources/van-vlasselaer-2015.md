# Van Vlasselaer et al. (2015): fraud risk that spreads from cards to shops and fades with time

**Full reference:** Van Vlasselaer, V., Bravo, C., Caelen, O., Eliassi-Rad, T., Akoglu, L., Snoeck, M. and Baesens, B. (2015) 'APATE: A novel approach for automated credit card transaction fraud detection using network-based extensions', *Decision Support Systems*, 75, pp. 38-48. doi: 10.1016/j.dss.2015.04.013. Open copy: https://www.eliassi.org/papers/vanvlasselaer_dss2015.pdf
**Opened:** 30 December 2026, the PDF on the page of one of the authors (11 pages). Pages below are PDF pages; the printed number is 37 higher
**Read:** pages 3 to 9 and the figure on 10, as text; the abstract and part of page 2; Figure 6 also as a picture. The formulas were followed only in outline. Not read: the references
**Used by card:** R3

## In short
Here a "network" is a web of cards and shops, not an internet provider. Each known fraud gives a little suspicion to the card and the shop it touched, and it spreads from there. Old frauds count less. This suspicion score of the shop is close to our specialist 2. Together with clues about the customer's habits it found more fraud than the habits alone.

## What they did
- **Data:** about 3.3 million real card payments over five weeks from one Belgian card company (p.7).
- **Thefts:** real frauds, marked by the company after an investigation, "after two weeks at most" (p.7). The paper gives 48,000 frauds, which is about 1.5% of the payments, but Table 2 says 0.78% (p.5, 7). This does not fit together.
- **Method:** a fraud starts with the weight e^(-γh), where h is the time since it was marked (p.7). Three speeds of fading: close to zero after one day, one week or one month (p.6). A shop or card that was not seen gets **zero** (p.7). Scores are made new each night (p.7).
- **Test:** by time: weeks 1 and 2 build the clues, weeks 3 and 4 train, the last week tests, about 500,000 payments (p.7).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Random forest, habits only / suspicion scores only / all (AUC, 1 is perfect) | 0.953 / 0.920 / 0.986 | p.9, Table 5 |
| Fraud found when at most 1% of honest payments are stopped: random forest / neural network / logistic regression, all clues | 87.4% / 76.8% / 75.7% (the table calls this "specificity") | p.8, Table 4 |
| Most important clue in the figure | the shop's suspicion over the longest time (one month) | p.10, Fig. 6 |
| The same clue in logistic regression | has a **minus** sign: more shop suspicion lowers the risk there | p.9, 10 |
| How late frauds become known | some at once; the others, after a later check or a call of the customer, "can take up to one week" | p.3 |

The text on p.9 names other clues as the top two than Figure 6 shows. We used the figure.

## How far can we trust it?
- **Limits the authors name:** only one month of history was available (p.4). Groups of fraudsters are future work (p.10).
- **Limits we see:** five weeks only. The score spreads through a web of cards and shops, so it is not a plain share. Small shops are not protected by shrinking. A waiting time before a mark is used is not described in the pages we read, so scores may use marks that were not known yet. The three fading speeds were set, not compared with other values. The units given for them do not fit "close to zero" for two of the three; with minutes for all, the slowest halves in about 5 days (our sum). The 1.5% fraud is far more than ours.

## What we learn for version 3
- **Use:** a fading risk of the "other side" (shop there, network here) adds to habits, tested by time. This is the best support we have for joining specialist 2 with the others, but for cards.
- **Use:** several fading speeds side by side; the slowest was the most useful here.
- **Avoid:** zero for a place never seen. That says "safe". The average of everybody says "we do not know".
- **Against our plan:** the minus sign in logistic regression. When clues overlap, a regression can give the network risk the wrong direction. Check the sign of each weight.
- **Against our plan:** a trained forest caught clearly more at 1% than logistic regression (87.4% against 75.7%), with 48,000 frauds. We have 141.
- **Still open:** months instead of weeks. Its longest memory is one month, so it does not support 90 or 180 days.

This part is our own thinking, not the source's.
