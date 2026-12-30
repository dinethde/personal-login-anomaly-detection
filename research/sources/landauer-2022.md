# Landauer et al. (2022): CLUE, five years of real cloud users without thefts

**Full reference:** Landauer, M., Skopik, F., Höld, G. and Wurzenberger, M. (2022) *Cloud-based User Entity Behavior Analytics Log Data Set*, version v1. Zenodo. Available at: https://zenodo.org/records/7119953 (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the web page
**Read:** the description on the Zenodo page. Not read: the files (not downloaded) and the paper about them
**Used by card:** R7, R6

## In short
Real records of a cloud storage service in Austria, over more than five years. It holds only normal behaviour, so nobody was robbed in it. The makers advise a way to simulate a hijacked account: swap the records of two real users from some moment on.

## What they did
- **Data:** about 50 million events of more than 5,000 users, July 2017 to September 2022
- **Thefts:** none marked: "only normal user behavior"
- **Method:** real records, names replaced. To simulate a hijacking, pairs of similar users are switched
- **Test:** a sample detector is offered; no result is on the page

## What the source says

| Finding | Number | Page |
|---|---|---|
| Events and users | about 50 million; more than 5,000 | web page |
| Place | optional: country, region, city | web page |
| Browser, device, network number | not listed | web page |

## How far can we trust it?
**Limits the authors name:** 109 events are missing on three days because of a database failure.
**Limits we see:** One company's cloud storage. We cannot know that no account was ever stolen.

## What we learn for version 3
- **Use:** the swap idea supports how [R6](../notes/R6.md) builds the slow thief: give him a run of real logins from another person, so that the times are real.
- **Avoid:** using it as a second test: no thefts, no browser, no network number.
- **Against our plan:** none found.
- **Still open:** how well detectors do on swapped users; the paper was not read.

This part is our own thinking, not the source's.
