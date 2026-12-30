# What we already know (30 December 2026)

From versions 1 and 2 and the pattern search. "Marked" thefts were marked by the company's own security team. "Simulated" thieves were made by us.
The pattern search is on the branch `feat/find-patterns`, which is only on the owner's computer for now.

## Version 2 (tables on `dev-v2`: `outputs/11_real_thefts.csv`, `09_copycats_exam.csv`)
Every method was tried alone. The alarm line gives 1% false alarms for people with 10 or more earlier logins.

| Method | Marked thefts, Sep to Nov | Simulated copycats, Dec to Feb (five repeats) |
|---|---|---|
| Logistic regression (main) | 20 of 34 | 53% to 56% |
| Decision tree | 26 to 28 of 34 | 57% to 58% |
| Network score (one clue) | **29 of 34** | 50% to 52% |
| Checklist | 26 of 34 | 0% |

- On a new kind of simulated thief (home network), regression caught 68.5% and the tree 43.7%.
- **29 of the 34 victims had fewer than 10 earlier logins,** and 8 had none. For honest first logins in the exam months, regression gave 15.6% false alarms and the tree 41.5%.

## The pattern search (no marks used to make the groups)

| Pattern | Marked thefts, Feb to Aug | Marked thefts, Sep to Nov | Honest logins inside, Sep to Nov |
|---|---|---|---|
| 1,000 login groups: rare country and rare network | 68 of 87 | 21 of 34 | 0.87% |
| 100 network groups: networks that few honest logins use | 44 of 87 | 19 of 34 | 0.84% |
| Groups of people | at most 6 of 87 | at most 1 of 34 | up to 1.03% |
| 1% oddest logins (Isolation Forest) | 15 to 20 of 87 | 9 to 16 of 34 | 1.6% to 1.9% |

- The first two together caught 26 of the 34, with 1.56% of honest logins inside. This count was made once, after the study.
- The login groups caught only 0.5% of simulated copycats.
- About half of the thefts come from one country code (44 of 87, later 20 of 34). Elsewhere the login groups caught 28 of 43, later 6 of 14.
- One exact browser string marked 61 of 87 thefts, but later only 13 of 34. Do not build on it.

## Two ideas tested once, without a second check
- **Networks with earlier thefts** (at least 0.1% of their successful logins): 25 of 34, with 0.04% of honest logins flagged.
- **A new address for someone who rarely changes address:** 20% of simulated copycats at 1% false alarms.

## Read these numbers with care (added after research card R8)
- **The two "34 thefts" are different sets.** Version 2 counts everybody from 8 September. The pattern search counts from 1 September, without the 1 in 5 kept-out people. Do not compare 29 of 34 with 21 of 34.
- **"1%" has two meanings.** In version 2 it holds for people with a long history. Among all honest logins about 3.2% (network score), 4.3% (regression) and 7.0% (tree) were stopped, September to November. This is a rough sum.
- **No saved table** holds "26 of the 34 with 1.56%" or the two ideas tested once. Count them again before using them.

## What is no longer a fresh test
- **September to November:** seen by versions 1 and 2 and the pattern search.
- **December to February:** opened once by version 2, with simulated thieves. They hold no marked theft.
- **1 in 5 people** were kept out of the pattern search, with 19 of the file's 141 marks: 15 from February to August and only 4 later. But versions 1 and 2 did not keep them out, and the browser string was counted over everybody.

So the current file has **no untouched marked thefts**. Card R7 looks for the best answer to this.

## What is not known yet
- Whether specialists **together** beat the best single method at the same false alarms. This was never tested.
- Whether a plain rule, "rare country and rare network", does as well as 1,000 groups.
