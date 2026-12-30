# Corbett-Davies et al. (2017): what equal false alarm rates cost

**Full reference:** Corbett-Davies, S., Pierson, E., Feller, A., Goel, S. and Huq, A. (2017) 'Algorithmic Decision Making and the Cost of Fairness', *Proceedings of the 23rd ACM SIGKDD International Conference (KDD '17)*, pp. 797-806. doi: 10.1145/3097983.3098095. Open copy: https://arxiv.org/abs/1701.08230
**Opened:** 30 December 2026, the arXiv PDF (version 4, 10 pages)
**Read:** PDF pages 1-8 and part of 9, as text. The charts were not measured.
**Used by card:** R5

## In short
A risk score decides who is held in jail before trial. With one limit for everybody, one group gets many more false alarms than another. You can give each group its own limit so that the false alarm rates are equal, but then you catch fewer of the truly risky people. Both cannot be had at once: it is a choice, not a calculation.

## What they did
- **Data:** 3,377 real defendants from Broward County, Florida (p. 6).
- **Thefts:** none in this source. The event is a new arrest for violent crime within two years.
- **Method:** a mathematical proof of the best rule for each idea of fairness (pp. 3-6), then a count of the cost on the data.
- **Test:** always 30% of people held; 100 random splits (p. 6).

## What the source says

| Finding | Number | Page |
|---|---|---|
| To catch the most for a given number of people held: *one* limit on the true risk for everybody | proof | 4 |
| With one limit, false alarms are unequal | among people who did not offend again, 14% of white and 32% of black defendants were held | 6 |
| Why: the groups' scores are spread differently; this happens even with the same average risk | | 7 |
| To make false alarm rates equal: a separate limit for each group. This is the best rule of that kind | proof | 4 |
| Price of equal false alarm rates | an estimated 7% more violent crime by released people | 6 (Table 1) |
| The same reasoning holds if false alarm rates may differ by a fixed amount | | 5 |
| Ways out: get better information, raise the limit for all, or make a wrong decision less harmful | not a number | 8 |
| A single limit can also be unfair, if the score ignores useful information about one group | example | 8 |

## How far can we trust it?
**The authors say:** it is "ultimately unclear" which choice is best in a given case (p. 8). New arrests are an imperfect sign of crime (pp. 8, 9).

**We see:**
- Race and jail are not login history and a code by text message. Being new is no protected group, and it passes. We only borrow the reasoning.
- "One limit is best" holds for a *true* risk. Our score is not a true risk, and it is worst for new people. For a poor score, separate limits may even help. This is our own thinking.

## What we learn for version 3
- **Use:** report the false alarm rate for new and known people apart, always. One total hides the difference.
- **Use:** show the owner the price: thefts caught with one limit, and with equal limits.
- **Use:** "make a wrong alarm less harmful": ask for a code instead of blocking.
- **Avoid:** calling any choice "the fair one" without saying which idea of fairness is meant.
- **Against our plan:** equal limits for new and known people cost catches where the thieves are: 29 of our 34 later victims had fewer than 10 earlier logins.
- **Still open:** the size of that price in our data. [TO FILL: measured on earlier months]
