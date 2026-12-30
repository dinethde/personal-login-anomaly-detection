# Onaolapo et al. (2016): 100 bait accounts, and how real thieves logged in to them

**Full reference:** Onaolapo, J., Mariconti, E. and Stringhini, G. (2016) 'What Happens After You Are Pwnd: Understanding the Use of Leaked Webmail Credentials in the Wild', *Proceedings of the 2016 Internet Measurement Conference (IMC '16)*. doi: [10.1145/2987443.2987475](https://doi.org/10.1145/2987443.2987475). Open copy: https://dl.acm.org/doi/pdf/10.1145/2987443.2987475
**Opened:** 30 December 2026, the free PDF on the ACM site (15 pages). Page 5 of the PDF is printed page 69
**Read:** pages 5 to 10 in full; the first two thirds of 2 and 4; most of 12. Maps and curves in the figures were not measured. Not read: 1 (except the start of the abstract), 3, 11, 13 to 15
**Used by card:** R6

## In short
The researchers made 100 fake Gmail accounts and leaked the passwords in three ways: on open "paste" sites, on criminal forums and through malware.
Real criminals then logged in, and Google switched off its login checks for these accounts so that all could be seen.
When the leak said where the owner lived, thieves from paste sites logged in from closer by. Thieves who had the password from malware hid behind the Tor network and hid their browser.
Most visits were short, but some thieves kept coming back for days, and some first logged in months later.

## What they did
- **Data:** 100 bait accounts, 25 June 2015 to 16 February 2016 (p.5). 50 leaked on paste sites, 30 on forums, 20 through malware; 40 of them with the owner's city and birth date (p.4, Table 1).
- **Thefts:** real criminals, bait victims. 326 different visitors in 90 accounts (p.6). There is no honest use to compare with.
- **Method:** a hidden script recorded opened and sent mails; Google's own activity page gave the time, place, browser and system of each visit (p.2, 5). A visitor is one browser cookie, so one person can count twice.
- **Test:** a statistical test of the distance between the login and the place named in the leak (p.10). No detector was tested.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Visitors who came through Tor (a network that hides the address) | 132 of 326; for malware leaks 56 of 57 | p.8 |
| Countries seen among the others | 29 | p.9 |
| Median distance to London, paste sites: with / without the owner's place in the leak | 1,400 km / 1,784 km | p.9 |
| Median distance to the US midpoint, paste sites: with / without | 939 km / 7,900 km | p.9 |
| Is the difference more than luck? Paste sites | yes: p = 0.0017 (UK) and 0.0000007 (US) | p.10 |
| The same for criminal forums | no: p = 0.27 for both | p.10 |
| Visits from paste-site leaks with a browser that could not be read | about 50% | p.8 |
| Visits from malware leaks with a browser that could not be read | all | p.8 |
| Kinds of visitor (one can be several kinds) | 224 "curious" (only log in and look), 82 "gold diggers" (search for money details), 36 "hijackers" (change the password), 8 accounts with "spammers" | p.6 |
| Length of a visit | "vast majority" a few minutes; about 10% of gold diggers and hijackers come back for several days; most curious visitors return over many days | p.7 |
| Visits that came within 25 days of the leak | paste 80%, forums 60%, malware 40% | p.7 |
| Late waves after a malware leak | sudden rises about 30 days and more than 100 days after; perhaps the accounts had been sold | p.8 |
| Most careful group | malware thieves: they never changed the password and sent no spam | p.6, 12 |

## How far can we trust it?
**Limits the authors name**
- The bait mailboxes held old Enron mails and got no new mail, so some thieves may have noticed the trap (p.5, 6).
- Only open forums, paste sites and one malware set-up (p.5). No phishing.
- The end of a visit is a lower bound, because they lost sight of an account when its password was changed (p.7).

**Limits we see**
- 326 visitors is small, and 2015 is long ago.
- 939 to 1,400 km from the named city is "nearer", not "the same city". In Norway such a distance still often means another country. So this supports a weak copy of the place, not a perfect one.
- The checks at login were off. Thieves may try harder when a login is refused.

## What we learn for version 3
- **Use:** thieves do adapt when they know the place, and only some of them. The first two kinds of thief in decision 8, far-away and same country, are both supported.
- **Use:** a slow thief is real: several short logins over days, or a first login one to three months after the theft. Return visits by the same visitor keep the same browser cookie, so one device for the whole slow attack is sensible.
- **Use:** report the kinds of thief apart, because the way the password was stolen changes the behaviour.
- **Avoid:** a "same country" thief that always lands in the right city.
- **Against our plan:** the most careful thieves in this study did **not** copy the victim. They hid behind Tor and an unknown browser, which looks strange, not normal. "Careful" and "copies the person" are not the same thing. The copycat is not shown here at all.
- **Still open:** the hour of the logins (times were recorded, but no result by hour is given in the pages read), and what share copies browser and device.

This part is our own thinking, not the source's.
