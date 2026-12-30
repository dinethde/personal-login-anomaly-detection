# Mayor Gallego et al. (2026): IAM-UEBA, three years of real sign-ins without theft marks

**Full reference:** Mayor Gallego, V.J., Estepa Alonso, R.M., Estepa Alonso, A.J. and Diaz-Verdejo, J.E. (2026) *IAM-UEBA Dataset*, version 1. Zenodo. doi: 10.5281/zenodo.22871318. Available at: https://zenodo.org/records/22871318 (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the Zenodo page
**Read:** the full description on the page. Not read: its README file (the column list) and the data (not downloaded).
**Used by card:** R7

## In short
A new open record of a sign-in service for companies, over 3.1 years. The people and places are real, but every value is replaced by a code. The same value always gets the same code, so "is this new for this person?" can still be asked. Nobody marked any attack in it. So it can show false alarms on real people, but it can never show how many thieves we catch.

## What they did
- **Data:** real events, with codes in place of names. 2,184,272 events from 8 September 2021 to 25 October 2024. Most come from programs: only 152,971 are from the page where people log in.
- **Thefts:** none marked: it "carries no ground-truth attack or incident labels".
- **Method:** no detector. It is only a dataset.
- **Test:** none.

## What the source says

| Finding | Number | Page |
|---|---|---|
| People who did at least one thing | 27,892 of 110,072 | https://zenodo.org/records/22871318 |
| Sessions | 74,483 | same page |
| Places | 74 countries and 2,090 cities, "coarse geolocation" | same page |
| Columns named on the page: who, what, to whom, time, session, channel, device, browser, place | No network number (ASN) is named on the page | same page |
| Size and licence | 228 MB, CC BY 4.0 | same page |

## How far can we trust it?
**Limits the authors name:** no attack marks; identifying anyone is not allowed.
**Limits we see:** very new (September 2026), so few others have checked it. 74,483 sessions for 27,892 people is about 2.7 each (our own division), so most people have almost no history.

## What we learn for version 3
- **Use:** only as "future work": counting false alarms on real, new users.
- **Avoid:** calling it a test of version 3. Without thefts there is no catch rate, and without a network number the first and second specialist cannot run as planned.
- **Against our plan:** another real service also has about 2.7 sessions for each person. So people with little history are normal, not an exception.
- **Still open:** how many people have 10 or more logins. The page does not say.
