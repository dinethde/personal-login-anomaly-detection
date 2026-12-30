# AL-Smadi (2026): near-perfect scores on injected account hijacks

**Full reference:** AL-Smadi, M. (2026) 'Multi-Axis Trust Modeling for Interpretable Account Hijacking Detection', arXiv:2603.13246. https://arxiv.org/abs/2603.13246 (a preprint; whether it was peer reviewed is not known to us)
**Opened:** 30 December 2026, the arXiv PDF (19 pages)
**Read:** the abstract on 1, the parts on the injected hijacks on 4 and 5, the list of models on 8, the end of 10, most of 11; short passages found by search on 2, 7 and 9. Not read: 3, 6, 12 to 19
**Used by card:** R4, R6

## In short
The author puts simulated hijacks into real cloud storage logs and finds nearly all of them. The score is close to perfect.
The same way of working on another, harder dataset drops to a weak score.
The author also says that made-up hijacks can make a detector look better than it is.

## What they did
- **Data 1:** CLUE-LDS, real cloud activity. **Up to 30 simulated hijacks** in the busiest users, giving 23,094 windows of 50 events; 2,664 windows (11.5%) are marked hijacked (p.4, 5).
- **How the hijacks are made** (p.5): a random start; 8 hours long; 3 to 7 failed logins from unusual addresses just before; a burst of suspicious actions, "often at a typical hours" (so printed; probably "atypical"); changed addresses, also impossibly fast jumps.
- **Data 2:** CERT r6.2, a known test dataset with insiders at a company (made up too, from our own background knowledge, not from the pages we read).
- **Method:** mainly a random forest with 100 trees on 26 clues about the person's own past (p.1, 8).

## What the source says

*ROC-AUC*: how well suspicious and normal are put in order; 0.5 is guessing, 1.0 is perfect. *PR-AUC*: the same idea, stricter when attacks are rare. Neither names a number of false alarms.

| Finding | Number | Page |
|---|---|---|
| Injected hijacks, forest with trust clues | both about 1.0 | p.1 |
| Injected hijacks, forest on plain event counts | ROC-AUC about 0.986, PR-AUC about 0.917 | p.9 |
| CERT, 4,000 users, without / with clues about change over time | ROC-AUC 0.627 / 0.715; PR-AUC 0.072 / 0.264 | p.1 |
| Injected hijacks without the address clues | PR-AUC still 0.961 | p.10 |
| "synthetic hijacks can overstate achievable accuracy" | the author's own words | p.11 |
| The first dataset shows an "upper bound under strong compromise signals" | | p.11 |

## How far can we trust it?
**Limits the author names**
- The result depends strongly on the data and on how the attack is imagined (p.11).

**Limits we see**
- The hijacks are made of the same signs that the clues measure: failed logins, new addresses, strange hours. A near-perfect score then says little.
- A few dozen hijacks give thousands of marked windows, and the windows overlap by half. The split is random over windows, 70% and 30%, only keeping the share of hijacks equal (p.7). So windows of the same hijack, even overlapping ones, can be on both sides. That makes the test too easy.
- One author, a very new preprint.

## What we learn for version 3
- **Use (R6, question 3):** a list of what gives simulated thieves away: failed logins put in front, odd hours, impossible jumps, bursts. Version 2 already avoids hour and history; keep that.
- **Use:** the sentence on p.11 in our limits section, with our own results beside it.
- **Use:** a score near 100% on simulated thieves is a warning, not a success.
- **Avoid:** building the thief out of the clue. Our "new address" is at risk of this: every simulated copycat gets another person's address, so it is new nearly by design.
- **Against our plan:** if simulated thieves decide how the final model weighs the specialists, the weights follow our imagination.
- **Still open:** how far off our own simulated copycats are. Nobody can tell without real copycats that are marked.

This part is our own thinking, not the source's.
