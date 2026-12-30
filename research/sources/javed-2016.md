# Javed (2016): simple rules for stolen logins at a research laboratory

**Full reference:** Javed, M. (2016) *Detecting Credential Compromise in Enterprise Networks*. PhD thesis. University of California, Berkeley. https://escholarship.org/uc/item/0sh3b0tw
**Opened:** 30 December 2026, the free PDF (89 pages). Pages below are PDF pages; the printed number is 14 lower
**Read:** pages 4 and 5 (summary), 23 to 25 (related work), 72 and 73, 76 to 82. Not read: the part on password guessing (chapter 4) and most of the rest
**Used by card:** R2

## In short
A researcher built a detector from three plain yes/no signs: an address the site does not trust, a program the person never used, and a journey that is impossible in the time. Each sign alone rang far too often. Any **two together** gave 2 to 3 alarms a week for a site with thousands of users, and caught the one known theft. Almost all alarms were honest people: travelling, on a phone network, or behind a VPN (a service that hides the real place).

## What they did
- **Data:** real remote logins of the Lawrence Berkeley laboratory in 2015 (p.5, 79). 5 months to design the rules, then 7 other months to test (p.78, 80).
- **Thefts:** real, but only **one** known in the 7 test months (p.78).
- **Method:** rules only. The history is remembered for each person and for the whole site (p.77).
- **Test:** the author and the site's staff looked at the alarms one by one, and asked some users (p.79 to 81).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Impossible journeys that were new for the person, in five months | 955, of which 155 between countries; too many to use alone | p.73 |
| Two of three signs together, in seven test months | 89 alarms, about 3 a week | p.79, 80 |
| Most common pair | untrusted address + impossible journey: 53 of 89 | p.79 |
| Known theft | 1 of 1 caught (new program + untrusted address) | p.82 |
| Alarms explained by phone networks / by travel | 16 / 7 of 89 | p.80 |
| Wrong place in the address database | 12 more false alarms | p.80 |
| No explanation found in the data; users were asked | 10: in 4 of them the person was travelling, in 2 a VPN was used | p.80, 81 |
| The site's older alarm for every foreign login | needed heavy exceptions for partner countries | p.78 |
| Other work, as told in the thesis (we did not open it): a login model on data with put-in thefts | 59% caught at 1% false alarms (of users per week) | p.24 |

## How far can we trust it?
- **Limits the author names:** the truth is only partly known (p.78). Places of phone addresses are often wrong (p.80).
- **Limits we see:** one theft says nothing about the share of thefts caught. The share of honest logins stopped in the test months is not in the pages we read. Laboratory staff use special programs; our people use browsers.

## What we learn for version 3
- **Use (specialist 1):** real support for the *form* of the simple rule: two rare things **together**, not one alone.
- **Use:** show how the false alarms split: abroad, phone networks, new device.
- **Avoid:** impossible journeys. Our places are not real, so we cannot build this sign.
- **Against our plan:** it does not show that a rule beats a learned method. No other method was tried.
- **Against our plan:** nearly all alarms were honest people away from their usual place. The same will happen to us.
- **Still open:** how a rule compares with k-means or an autoencoder on the same logins.

This part is our own thinking, not the source's.
