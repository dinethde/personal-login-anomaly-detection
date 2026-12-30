# Carminati et al. (2015): BankSealer, three profiles for online banking fraud

**Full reference:** Carminati, M., Caron, R., Maggi, F., Epifani, I. and Zanero, S. (2015) 'BankSealer: A Decision Support System for Online Banking Fraud Analysis and Investigation', *Computers & Security*, 53, pp. 175-186. doi: 10.1016/j.cose.2015.04.002 (volume, pages and DOI from Crossref, not from our copy).
**Opened:** 30 December 2026, our PDF copy: the authors' preprint, 20 pages
**Read:** the text of all 20 pages; Table 4 (p. 17) also as a picture. Curves in the figures were not measured.
**Used by card:** R1, R5

## In short
A bank wants to find odd payments without fraud marks, and most customers make few payments. The authors build three profiles: the person's own past, groups of similar customers, and spending over time. A new customer is compared with everybody. On real payments with made-up frauds this worked well for obvious frauds, but for new customers it missed most frauds that look normal.

## What they did
- **Data:** a large Italian bank, December 2012 to August 2013: 718,927 bank transfers (92,653 people), 100,688 phone top-ups (29,298 people), 71,362 prepaid card top-ups (16,814 people) (p. 4). Real and private.
- **Thefts:** made up by the authors with bank experts and put into the last month. The data itself holds no known fraud (pp. 12, 13).
- **Method:**
  1. *Own past:* for each clue, how often this person used this value. Rare values add more to the score (pp. 9, 10).
  2. *Groups:* people with similar spending are grouped with DBSCAN, a method that finds dense groups (p. 11).
  3. *Over time:* daily totals above the person's average plus one standard deviation add to a second score (p. 12).
- **Values a person never used:** scored by how rare the value is in the person's group, or among everybody if there is no group (p. 10).
- **"Under-trained" people:** at most a few payments. The limit is a setting, T = 3, chosen because it removed "most of the false positives due to under-training". They are scored with their own profile **and** those of similar people. **New** people: everybody counts as similar (p. 11).
- **Test:** train on the first months, test on the last. Frauds were 1% of the test set. "Correctly ranked" = the share of the frauds found among the top *n* payments, where *n* is the number of frauds. Repeated 10 times (pp. 12, 14).

## What the source says

| Finding (bank transfers) | Number | Page |
|---|---|---|
| Obvious theft, foreign address and foreign account: well-trained / under-trained / new people | 96% / 99% / 93% | 17 (Table 4) |
| Same theft, but address and account from the home country | 84% / 93% / **42%** | 17 |
| Payment changed on the victim's own computer, home country | 17% / 61% / **3%** | 17 |
| Small repeated home-country frauds | 20% to 28% / 70% to 74% / **3% to 7%** | 17 |
| Prepaid cards, obvious theft with foreign address | 67% / 80% / **0%** | 17 |
| Why new people do badly | They are compared with the average of everybody, so a fraud with common values gets a low score | 16 |
| Why under-trained people sometimes do *better* | The authors call it "an artifact": with few past payments, almost anything different scores high | 15, 16 |
| Joining the two profiles | The own-past score ranks *payments*, the time score ranks *people*. They are kept as separate lists. "Depending on the specific scenario, a fraud may trigger either the local or temporal profile, or both" | 14 |
| Mixed frauds | "near 80%" found, between the good and the bad scenario | 15 |
| Older behaviour | Slowly forgotten with a falling weight over about a year | 12 |

## How far can we trust it?
**The authors say:** no public frauds exist, so theirs are synthetic (p. 18). A more precise number of payments to train a profile is future work (p. 19).

**We see:**
- Frauds were 1% of the test set, far more than in real life. Real precision would be much lower.
- The false alarms are not split between new and well-trained people. High catch rates for under-trained people may simply mean that they are flagged more often.
- Payments have amounts and receivers. Logins do not.
- T = 3 was chosen by trial for this bank.

## What we learn for version 3
- **Use:** three stages for a person: own past, similar people, everybody. For us "similar people" is optional; Freeman's network and country levels do a like job with less work.
- **Use:** show new, short-history and long-history people apart. Only this split revealed the weakness.
- **Avoid:** reading a high catch rate for short histories as success without their false alarm rate beside it.
- **Against our plan:** decision 7 says "rely on what is normal for everyone". For new people that finds far-away thieves but misses thieves who look like an average customer (3% to 42% here). Specialist 1 cannot repair this. Only a different kind of clue can, such as network risk.
- **Still open:** how to join the lists into one alarm limit; nothing is said about it.
