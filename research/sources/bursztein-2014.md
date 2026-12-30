# Bursztein et al. (2014): people who steal Google accounts by hand

**Full reference:** Bursztein, E., Benko, B., Margolis, D., Pietraszek, T., Archer, A., Aquino, A., Pitsillidis, A. and Savage, S. (2014) 'Handcrafted Fraud and Extortion: Manual Account Hijacking in the Wild', *Proceedings of the 2014 Internet Measurement Conference (IMC '14)*. doi: [10.1145/2663716.2663749](https://doi.org/10.1145/2663716.2663749). Open copy: https://dl.acm.org/doi/pdf/10.1145/2663716.2663749
**Opened:** 30 December 2026, the free PDF on the ACM site (12 pages). Pages below are pages of that PDF
**Read:** about half of 1, 2, 3, 7 and 8; the parts of 5, 6, 9, 10 and 11 on speed of use, hiding, working hours, places and defence. Not read: 4, the recovery part of 9 and 10 in full, the end of 11, and 12
**Used by card:** R6, R4, R3

## In short
Google studied thieves who work by hand, not with robots. They are rare: about 9 cases a day for each million active users.
They are fast: half of the bait passwords were tried within 7 hours. They look at an account for about 3 minutes before deciding if it is worth using.
They try to look normal, for example by using each address for only about ten accounts, and one group kept office hours.

## What they did
- **Data:** 14 sets of Google logs and samples, 2011 to 2014 (p.2, 3, Table 1). Real. Some cover only a few weeks, because login logs are deleted quickly.
- **Thefts:** real. For example 575 hijacked accounts of November 2012, chosen from the victims' own recovery claims (p.3); 300 hijacker addresses a day for two weeks (p.3, 6); 3,000 cases of January 2014 for the places (p.10).
- **Method:** describing and counting. They also put 200 bait passwords into phishing pages and waited (p.3, 5).
- **Test:** no detector is tested. The authors talk about their own defence in words only (p.11).

## What the source says

| Finding | Number | Page |
|---|---|---|
| How rare: hijacks by hand | about 9 a day per million active users | p.1, 2, 11 |
| Bait accounts tried within 30 minutes / within 7 hours after the password was typed into a phishing page | 20% / 50% of 200 | p.5 |
| Different accounts tried from one hijacker address | 9.6 on average, always under 10 attempts a day | p.6 |
| The thief had the right password (small changes included) | 75% of the time | p.6 |
| Time to judge an account | 3 minutes on average; then 15 to 20 minutes to use it | p.6 |
| Working pattern of five watched thieves | same start each day, a shared one-hour lunch, "largely inactive over the weekends" | p.9 |
| Same five thieves | different addresses and victims, but the same tools | p.9 |
| Where the logins came from (3,000 cases) | mostly China and Malaysia; may be proxies | p.10 |
| Some thieves stay hidden while the owner keeps using the account; the scam needs at least one or two days | words only | p.8 |
| Skill | "average technical ability", plus knowledge of services that hide the address and of browser add-ons | p.11 |
| Learning from so few cases | makes "any large statistical model at best very difficult" | p.11 |

The authors leave out thieves who know the victim, or who can touch the victim's own device (p.2).

## How far can we trust it?
**Limits the authors name**
- Some sets are small and cover a few weeks (p.2).
- They cannot tell a proxy from the thief's true place (p.10).
- The office-hours finding is "circumstantial evidence" from five people, watched for a short time (p.9).

**Limits we see**
- Data from 2011 to 2014, for one very large mail service.
- Cases come from recovery claims and Google's own finds. Thieves who stayed fully hidden are missing.
- The logins per address are an average, so some addresses may be used much more.

## What we learn for version 3
- **Use (time of day):** real thieves may work in office hours of *their own* country, and less at weekends. So the hour can be a clue, but a weak one. A simulated thief at a random hour of the day is not realistic; a thief at the victim's own login moment is only the *best hidden* case. Say which one was chosen.
- **Use (address):** a thief's address may touch only a few accounts. "Many accounts on one address" cannot be the main clue. This fits our own version 2 count.
- **Use (few thefts):** a source from Google that says large models are hard to train on so few cases. This supports a small final model and few clues.
- **Against our plan:** the thieves on their own victims' devices are outside this study, and also outside most others. So there is no published support here for the "same device" thief as a common kind.
- **Against our plan:** half of the thieves are fast. The slow and patient thief is one kind among several, not the usual one here.
- **Still open:** how often browser and device are copied. Not said in the parts read.

This part is our own thinking, not the source's.

## Added for card R3 (waiting time)
Read for this part, as text: pages 1 to 11.

| Finding | Number | Page |
|---|---|---|
| Time until owners started to take back a stolen account (5,000 returned accounts, November 2012) | 22% within 1 hour, 50% in less than 13 hours | p.9 |
| How it was measured | from the moment Google's risk system flagged the theft to the moment the owner started the recovery | p.9 |
| Best defence at login, in the authors' view | ask for a second proof when a login looks suspicious; the cost for a few honest people is "marginal" | p.11 |

- **Limit we see:** only accounts that **were** returned are counted, at a company that warns its users by itself. The time starts at the flag, not at the theft. So a real delay is longer, and other services may be slower.
- **Use:** many thefts are known within a day, so a wait of 7 days is not too short for these. But [Thomas et al. (2017)](thomas-2017.md) found a very slow half (168 days).
