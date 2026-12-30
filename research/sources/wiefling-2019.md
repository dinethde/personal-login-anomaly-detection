# Wiefling, Lo Iacono and Dürmuth (2019): what big websites really do at an unusual login

**Full reference:** Wiefling, S., Lo Iacono, L. and Dürmuth, M. (2019) 'Is This Really You? An Empirical Study on Risk-Based Authentication Applied in the Wild', in *ICT Systems Security and Privacy Protection (IFIP SEC 2019)*, pp. 134-148. Springer. doi: 10.1007/978-3-030-22312-0_10. Open copy: https://arxiv.org/abs/2003.07622
**Opened:** 30 December 2026, the arXiv PDF (14 pages)
**Read:** all 14 pages, as text
**Used by card:** R5

## In short
The authors made fake users, let them log in normally for weeks at eight big websites, and then changed one thing at a time, for example the country. They saw which changes led to an extra check. The place (IP address) counted most. The study tells us little about brand-new users, because every account was trained first.

## What they did
- **Data:** 28 made-up identities, 224 accounts at Amazon, Facebook, GOG.com, Google, iCloud, LinkedIn, Steam and Twitch (p. 2); 204 were left for the tests (p. 4). December 2017 to March 2018.
- **Thefts:** none. The authors themselves logged in with changed settings.
- **Method:** 20 sessions per identity over 2 or 4 weeks as training (pp. 4, 5). Then tests with seven kinds of IP address and all 31 mixes of five clues (pp. 8, 9).
- **Test:** only what a user can see: extra check, warning mail, or nothing.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Google, Amazon and LinkedIn asked for a check when the login came from another country (Germany to France), not from a new provider in the same country | one identity per test | 8, 9 (Table 3) |
| LinkedIn asked when a new provider in the same country came *together* with one other change (browser, language, time or screen). Google asked when address, browser and time changed together | one or two logins per mix | 9, 10 (Tables 5, 6) |
| GOG.com asked at every new IP address, even in the same building | | 9, 12 |
| Steam, Twitch and iCloud never asked | | 9, 10 |
| Google used steps: a warning mail for small changes, a check for bigger ones | | 9, 10 |
| Facebook protected only some accounts; it could not be triggered on ordinary ones | "at least 50" friends: no reaction | 10, 12 |
| Usual check: a code by mail or text message | | 11 |
| Blocking completely is rare, because an honest person could not get back in | not a number | 2 |
| The login history of an account may change its score | named as a difficulty of the study | 4 |

## How far can we trust it?
**The authors say:** they see only visible reactions; other clues may be in use; the sites may have spotted the fake users (p. 12).

**We see:**
- Very few accounts per test, one home city, and the sites of 2018.
- The reaction to a first login was not studied.

## What we learn for version 3
- **Use:** real sites react in steps. "Stopped" in our project should mean "asked for a code", not "locked out". That makes a false alarm cheaper, also for new people.
- **Avoid:** an alarm at every new network (GOG.com). The authors do not consider it sensible for practice (p. 12).
- **Against our plan:** a new provider in the *same* country was not enough for Google, Amazon and LinkedIn. Our careful-thief specialist will look at just such small changes. In its favour: several small changes at once did lead to a check at Google and LinkedIn.
- **Still open:** how these sites treat a person with no history.
