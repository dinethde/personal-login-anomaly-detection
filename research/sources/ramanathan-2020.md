# Ramanathan et al. (2020): honest people hit by lists of bad addresses

**Full reference:** Ramanathan, S., Hossain, A., Mirkovic, J., Yu, M. and Afroz, S. (2020) 'Quantifying the Impact of Blocklisting in the Age of Address Reuse', *ACM Internet Measurement Conference (IMC '20)*, pp. 360-369. doi: [10.1145/3419394.3423657](https://doi.org/10.1145/3419394.3423657)
**Opened:** 30 December 2026, the PDF on the ACM site (10 pages)
**Read:** pages 1 to 6 and the top of 7 as text. Curves in the figures were not measured. Not read: the references and the appendix with the survey questions
**Used by card:** R3

## In short
Lists of bad internet addresses are used to block attackers. But one address can belong to many people: at the same time (behind a shared router or a mobile provider), or one after the other (when the provider hands out new addresses). The authors measured how often such shared addresses stand on 151 public lists. More than half of the lists had them, so honest people were at risk of being blocked for something a stranger did.

## What they did
- **Data:** 151 public lists, watched for 39 days in 2019 and 44 days in 2020; 2.2 million bad addresses (p.4). Real data.
- **Thefts:** none. The lists are about spam, attacks, malware and general reputation (p.4).
- **Method:** two ways to find shared addresses. (1) Ask computers in the BitTorrent file-sharing network; two active users on one address means it is shared (p.2, 3). (2) Watch small measuring devices in people's homes; if their address changes every day, the whole block of 256 addresses counts as changing (p.3, 4). They also asked 65 network managers how they use lists (p.6).
- **Test:** a measuring study; there is no detector.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Lists with at least one shared address / one changing address | about 60% / about 53% of 151 lists | p.2 |
| Time until a bad address leaves a list, on average | all addresses 9 days; shared 10 days; changing 3 days | p.6 |
| Already gone after 2 days | 42% of all, 60% of shared, 77.5% of changing addresses | p.6 |
| Longest | the whole 44 days of watching | p.6 |
| People behind one listed shared address (lowest estimate) | 2 in 68.5% of cases; fewer than 10 in 97.8%; at most 78 | p.6 |
| Bad addresses are spread unevenly: the ten networks with the most | 27.7% of all listed addresses | p.5 |
| Network managers who block directly from such lists | 59% of 65 | p.6, Table 1 |
| Managers who say changing / shared addresses make the lists wrong | 76% / 56% of the 34 who answered | p.6, Table 1 |
| Advice: use a middle way ("greylisting") for shared addresses where accuracy matters | not a number | p.6 |

## How far can we trust it?
- **Limits the authors name:** only BitTorrent users are seen, so the number of people behind an address is probably far too low (p.3). The home devices are mostly in Europe and North America (p.4). Blocks of 256 addresses may be too large or too small (p.4).
- **Limits we see:** "leaves the list" is not the same as "is clean again". Nobody counted how many honest people were really refused. It is about single addresses, not whole networks, and not about logins.

## What we learn for version 3
- **Use:** single addresses turn over in days. So count thefts for the **network** (a much larger group), not for the address, and let the count fade.
- **Use:** answer with a second proof, not with a block. That is our "greylist".
- **Use:** always divide by the honest logins on that network, so that a large shared network is not called bad after one theft.
- **Against our plan:** a whole network holds far more honest people than one address. The harm described here can only be larger for us, if one theft weighs too much.
- **Against our plan:** 9 days on average for an address does not support counting a theft for a year.
- **Still open:** how long a bad **network** stays bad.

This part is our own thinking, not the source's.
