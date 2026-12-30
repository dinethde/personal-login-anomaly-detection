# Thomas et al. (2017): how passwords are stolen, and what else is stolen with them

**Full reference:** Thomas, K., Li, F., Zand, A., Barrett, J., Ranieri, J., Invernizzi, L., Markov, Y., Comanescu, O., Eranti, V., Moscicki, A., Margolis, D., Paxson, V. and Bursztein, E. (2017) 'Data Breaches, Phishing, or Malware? Understanding the Risks of Stolen Credentials', *Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security (CCS '17)*, pp. 1421-1434. doi: [10.1145/3133956.3134067](https://doi.org/10.1145/3133956.3134067). Open copy: https://acmccs.github.io/papers/p1421-thomasAembCC.pdf
**Opened:** 30 December 2026, the open copy on the conference site. Pages below are pages of that PDF (page 1 is printed page 1421)
**Read:** pages 1, 2, 8, 10, 11 and 12 in full; most of 9 and 13; parts of 3, 5, 6 and 7 (data sources, limits, extra information stolen). Not read: page 4, most of 5 to 7, the references
**Used by card:** R6, R4, R3

## In short
Google and two research groups watched for one year how passwords get into criminal hands: leaks from other companies, fake login pages (phishing) and programs that record typing (keyloggers).
Leaks give the most passwords, but phishing is the most dangerous for the victim. Many phishing kits also ask for the victim's place, and some for the browser and device.
That is the information a thief needs to look like the victim. The authors say that checking place and device still helps a lot, but that a thief can copy both.

## What they did
- **Data:** March 2016 to March 2017. 1.9 billion leaked usernames and passwords, 12.4 million possible phishing victims, 788,000 possible keylogger victims (p.1); 10,037 phishing kits and 15,579 keylogger samples (p.3). Real criminal data, found with Google Search and Gmail.
- **Thefts:** real hijacks (takeovers) of Google accounts, found by Google's own systems that watch what an account does after login (p.9, 10). The number of hijacked accounts is not said in the source.
- **Method:** they checked which stolen passwords still opened the Google account, then compared how often those accounts were hijacked with a random group of accounts. The result is an *odds ratio*: how many times higher the odds of being hijacked are. They also searched the text of the kits for words such as address, phone and device (p.7).
- **Test:** this is a measuring study. There is no detector to train and test, and no false alarm rate. Google did use a risk check at login during the study: it blocked or questioned logins outside the person's usual places and devices (p.9).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Phishing kits that collect the victim's place (geolocation: a postal address or an IP address) | 82.9% of kits | p.8, Table 8 |
| Phishing kits that collect device information (the introduction calls it User-Agent data, the browser's name text) | 16.2% of kits | p.2; p.8, Table 8 |
| Keylogger types that report place / device | 73.6% / 67.9% | p.8, Table 8 |
| Leaked password lists that hold browser information | about 0.000009% of leaks | p.7 |
| Stolen password still opened the Google account | leaks 6.9%, keyloggers 11.9%, phishing 24.8% of matched Google users | p.9 |
| Odds of being hijacked, against a random account, when the password was valid | leaks 11.6 times, keyloggers 38.5 times, phishing 463.4 times | p.9, Table 9; text p.10 |
| Why phishing is so much worse: "in part" because kits also collect login place, browser text and recovery questions | words only | p.10 |
| Accounts with 10 or more failed logins in one week, against random accounts | only 1.4 to 1.7 times higher odds; no strong evidence that thieves guess variations | p.9, Table 9; p.10 |
| Password valid after half a year or more: match rate in the first 6 months against the last 6 | 23.1% against 24.1% (phishing), within the error margin | p.9 |
| Half of the locked victims needed longer than this to get the account back | 168 days | p.10 |
| Hijacked again within the year, among accounts that were recovered | 2% | p.10 |
| Where people who **collect** the passwords last logged in | 41.5% Nigeria, 11.4% United States (phishing kits) | p.12, Table 12 |
| Thieves can copy place and device; for place this means "selecting a network proxy in the vicinity" of the victim | words only | p.13 |
| Phishing comes in waves: the second most used kit had 2,500 possible victims in a quiet week and 40,000 to 69,000 in a busy one | per week | p.12 |

The authors also compare two older studies: in one the hijackers logged in mostly from China, in the other mostly from places close to the victim's own, or through Tor (p.12).

## How far can we trust it?
**Limits the authors name**
- They see only part of the market, so the volumes are a lower bound (p.6).
- The victims are not a random sample: leaks lean towards large US services, and phishing towards the kits they could see (p.6).
- Google misses an unknown number of hijacks. That is why they give odds ratios and not plain shares (p.10).
- Proxies can hide the true place of the criminals (p.12).

**Limits we see**
- It is nine years old. Tools that copy the browser may be more common now.
- Table 8 shows what kits **collect**. It does not show how many thieves really **use** it at login.
- The 463 times is for accounts that Google already protected with a risk check, so it speaks about thieves who got past it.
- The 82.9% mixes a postal address and an IP address. A postal address gives the city, not the network.
- "Google" is one very large service. Ours is a Norwegian online service.

## What we learn for version 3
- **Use:** decision 8. It supports the order of the thieves by what they know: only the password (leaks), also the place (most kits), also the device (some kits). A thief with the right country is well supported. A thief with the right device is supported, but as the less common one.
- **Use:** report each kind apart. One average would hide that they are not equally common.
- **Avoid:** saying "83% of thieves copy the location". The source says 83% of **kits collect** it.
- **Avoid:** building the simulated thief with many failed logins before the success. The evidence here for that is weak (p.10).
- **Against our plan:** a copied device is found in only 16% of kits, so a specialist judged mainly on copycats is judged on a less common thief.
- **Against our plan:** the study says nothing about a thief on the victim's own home network. It speaks only of a proxy near the victim.
- **Still open:** how many thieves really copy the browser, at which hour they log in, and how long they wait. None of the three is in the source.

This part is our own thinking, not the source's.
