# Mishra et al. (2020): how long people keep the same internet address

**Full reference:** Mishra, V., Laperdrix, P., Vastel, A., Rudametkin, W., Rouvoy, R. and Lopatka, M. (2020) 'Don't Count Me Out: On the Relevance of IP Address in the Tracking Ecosystem', *Proceedings of The Web Conference 2020 (WWW '20)*. doi: [10.1145/3366423.3380161](https://doi.org/10.1145/3366423.3380161). Open copy: https://dl.acm.org/doi/pdf/10.1145/3366423.3380161
**Opened:** 30 December 2026, the free PDF on the ACM site (8 pages). Pages below are pages of that PDF
**Read:** abstract on 1, pages 4 and 5 in full, 6 and 7 up to the limits section. Only short passages found by search on 2 and 3. Not read: the end of 7 and the references
**Used by card:** R4

## In short
The authors watched which public internet addresses 2,230 people used over 111 days.
Nearly everyone has both kinds: many addresses that last a few days, and one or a few that last for weeks or months, probably home and work.
How long an address lasts depends a lot on the country and the internet provider.
So "a new address" means much for one person and nothing for another.

## What they did
- **Data:** real, from a browser add-on that people installed: 2,230 users, 34,488 different addresses, 111 days. People seen for less than 60 days were removed (p.4).
- **Thefts:** none. The study is about privacy, not theft.
- **Method:** *retention period*: the time between the first and the last day an address was seen for a person (p.4).
- **Test:** no detector. They count, and compare pairs of people.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Average life of one address | 9.3 days | p.4 |
| Addresses that last less than a week / more than 2 months | 77.3% / 7.1% of all addresses | p.4, Figure 5 |
| People with at least one address kept for more than a month / 2 months | about 87% / 70% of people | p.5 |
| Countries: average life in Germany / USA | 5.42 / 18.93 days | p.5, Figure 6 (numbers matched to names by their order in the text of the figure: check the picture before citing) |
| Lowest and highest country in the same figure | 3.95 and 36.96 days | p.5, Figure 6 |
| Average life when the last part of the address is ignored | 19.51 days instead of 9.3 | p.6 |
| People whose set of long-lived addresses is unique | about 93% | p.6 |
| People with a weekly rhythm between the same few long-lived addresses, for more than a month | 443 users (of 2,230) | p.6 |

## How far can we trust it?
**Limits the authors name**
- Desktop users who chose to install a privacy add-on: "inevitably biased". Mobile devices still have to be studied (p.7); the add-on does not run in mobile browsers (p.3).

**Limits we see**
- People with short use were removed, so new users are not described.
- Norway is not among the ten countries shown (p.3, 5).
- **Phones on mobile networks change address often. Our dataset has many mobile logins,** and this study has none.
- In our public file the addresses are artificial. The dataset's authors say they reproduced their results for the address clue ([wiefling-2022.md](wiefling-2022.md)), but "ignore the last part" will probably not work there.

## What we learn for version 3
- **Use (clue):** this is the reason behind "a new address for someone who rarely changes it". Make the clue personal: out of this person's earlier logins, how often did the address change from one login to the next? New address times "rarely changes" is a strong sign; new address times "always changes" is none.
- **Use:** one long-lived address is normal for most people. "Share of earlier logins from the most used address" is a simple form.
- **Avoid:** a plain yes-or-no "new address" for all. 77% of addresses live less than a week.
- **Avoid:** using the clue for people with few logins. With one or two earlier logins, "rarely changes" cannot be known.
- **Against our plan:** 29 of our 34 later victims had fewer than 10 earlier logins. So this clue will be empty or unsure for most of the marked victims.
- **Still open:** nobody in this study tested the clue against thieves. Our own single test (20% of simulated copycats at 1% false alarms) stands alone.

This part is our own thinking, not the source's.
