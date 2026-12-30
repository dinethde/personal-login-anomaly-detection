# Campobasso and Allodi (2020): a market that sells the victim's whole browser profile

**Full reference:** Campobasso, M. and Allodi, L. (2020) 'Impersonation-as-a-Service: Characterizing the Emerging Criminal Infrastructure for User Impersonation at Scale', *Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security (CCS '20)*. doi: [10.1145/3372297.3417892](https://doi.org/10.1145/3372297.3417892). Read as arXiv: https://arxiv.org/abs/2009.04344
**Opened:** 30 December 2026, the arXiv PDF (16 pages). Pages below are pages of that PDF
**Read:** most of 3, 4, 7, 8, 9 and 12; short passages of 1, 2, 5 and 6 found by searching for "SOCKS", "limitation" and "260". Not read: 10, 11 (what drives the price), 13 to 16
**Used by card:** R6

## In short
A Russian market sold more than 260,000 stolen "user profiles" from people all over the world.
Each one can hold passwords, cookies and the details that make a browser recognisable. A buyer gets a browser add-on that plays the victim's profile, and can send the traffic through a proxy near the victim.
So a thief without special skill can look like the victim in country, browser and device. This is exactly our copycat, and it was for sale for a few dollars.

## What they did
- **Data:** about 262,000 profiles listed between December 2017 and March 2020, and a random 13,512 of them in more detail (p.7). Real market pages.
- **Thefts:** real infected people, but the study sees the shop window only. No login of a buyer was seen.
- **Method:** the authors got accounts on the closed market and copied its pages slowly, to avoid being banned (p.7). They bought nothing, for ethical reasons (p.7).
- **Test:** none against a login check.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Profiles for sale | about 262,000, from 213 countries | p.7 |
| Price | 0.70 to 96 US dollars, 7.83 on average | p.7, Table 3 |
| Profiles without any browser data, so not usable for copying | about 12% | p.8 |
| Profiles with at least one *real* recorded fingerprint (the detailed technical look of the browser) | 4.3% of the remaining ones | p.8 |
| The rest | a *synthetic* fingerprint can be made from the collected data | p.6, 8 |
| Median time from infection to the last update of a profile | ten hours to four days; at the extreme several months | p.8 |
| Tool for the buyer | a browser add-on that loads the profile and can use a proxy to show the victim's place | p.5 |
| What buyers say in their chat | one says he emptied a bank account with a synthetic fingerprint and a proxy in the right place; another market sells proxies by postcode or by internet provider. The authors could not verify this | p.12 |
| Compared with other ways to steal | only this one gives all six abilities they list, such as copying the profile and keeping it up to date | p.4, Table 1 |

## How far can we trust it?
**Limits the authors name**
- Nothing was bought, so they "cannot ascertain in detail the quality" of the tool (p.7).
- Buyers' stories are only claims (p.12).

**Limits we see**
- One market, 2017 to 2020. We have not checked what became of it.
- It counts profiles **for sale**, not attacks. It does not say what share of real takeovers use such a profile.
- 4.3% real fingerprints means most copies are approximations. In our data only browser, system and device type are visible, and those are easy to copy exactly.

## What we learn for version 3
- **Use (copycat):** the best support for the copycat in decision 8: victim's country, browser, system and device type, on an address of someone else.
- **Use (home network):** a proxy chosen by internet provider makes even the *same network* possible. So a thief on the victim's own provider, with a new address, is believable, although the proof here is only a claim in a chat.
- **Use (definition):** copy the victim's usual browser **as it was before the attack**, perhaps some days old. A profile is a snapshot; the victim may have updated the browser since.
- **Avoid:** telling the reader that most thieves do this.
- **Against our plan:** cookies are sold too. With a stolen cookie the thief may not need to log in at all, and then our login records hold nothing. No detector on login records can catch that.
- **Still open:** the hour of the login, and how long a buyer waits. Not said in the parts read.

This part is our own thinking, not the source's.
