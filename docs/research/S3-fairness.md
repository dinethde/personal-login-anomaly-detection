# S3.3 Are some users asked to prove themselves more often than others?

**Answer: yes.** In the test months, logins from outside Norway and logins from tablets raise a false alarm more often than
logins from Norway and from desktops, in all three autoencoders and under both alarm rules. Version C has the smallest gap
between Norway and other countries and the largest between tablet and desktop. I report this and do not fix it.

All figures are VERIFIED in the sense that my code printed them (`run_all.py --open-test`, 29 Dec, locked settings, one seed,
`sections/10_fairness.py`). They are results on an artificial data set (Wiefling et al., 2022), not on real people.

## What was compared
- 55,081 normal logins of 13,897 random users in the test months, both regular and short users.
- A false alarm is one of these logins scoring above the line. Two rules: the **common line** (5% of regular users' logins go
  above it) and the **two alarm lines** (set on kept-aside logins, as a service would).
- Groups: earlier logins (0, 1-7, 8-19, 20+), regular or short user, device type, Norway or elsewhere, and the five largest
  other countries by name.
- Shares are weighed to the full file's mix of regular and short users. Intervals are 95%, from redrawing whole users 1,000
  times. No share is given under 100 logins.

## Main numbers (two alarm lines, share of normal logins with a false alarm)
From `outputs/10_false_alarms_two_test.csv`.

| Group | Logins / users | A | B | C |
|---|---|---|---|---|
| Norway | 49,566 / 12,277 | 2.1% | 4.1% | 4.6% |
| All other countries | 5,515 / 1,850 | 11.6% | 17.1% | 8.4% |
| Desktop | 28,727 / 7,986 | 3.8% | 5.3% | 3.8% |
| Mobile | 23,345 / 9,099 | 4.3% | 7.8% | 5.5% |
| Tablet | 2,956 / 1,545 | 10.3% | 16.1% | 20.2% |
| 0 earlier logins | 1,056 / 1,056 | 7.1% | 15.6% | 5.5% |
| 1 to 7 | 10,609 / 6,501 | 3.8% | 4.1% | 5.4% |
| 8 to 19 | 24,301 / 7,674 | 4.0% | 5.4% | 4.9% |
| 20 or more | 19,115 / 2,036 | 3.2% | 9.1% | 6.6% |
| Regular users | 51,368 / 11,893 | 3.3% | 6.8% | 6.1% |
| Short users | 3,713 / 2,004 | 5.0% | 7.4% | 5.1% |
| Brazil | 796 / 278 | 14.4% | 25.2% | 8.1% |
| Poland | 544 / 127 | 24.9% | 28.7% | 8.8% |

Worst group over best, from `outputs/10_worst_against_best_test.csv`:

| Grouping | Common line: A, B, C | Two lines: A, B, C |
|---|---|---|
| Other countries over Norway | 5.3, 3.7, 2.0 | 5.5, 4.2, 1.8 |
| Tablet over desktop | 2.7, 3.7, 5.1 | 2.7, 3.1, 5.2 |
| Earlier logins | 2.4, 3.9, 1.7 | 2.2, 3.8, 1.4 |
| Regular or short (either may be the worse) | 1.6, 1.3, 1.4 | 1.5, 1.1, 1.2 |

The pair of length bands behind "earlier logins" differs from cell to cell; the file names it. The common-line shares are in
`outputs/10_false_alarms_common_test.csv`, and the chart is `outputs/10_false_alarms_test.png`.

## What this means for a user
- Someone logging in from abroad, or who lives outside the main country, is asked for more proof more often. With version C
  that is about 8 in 100 normal logins against about 5 in 100 in Norway; with B about 17 against 4.
- A tablet user meets the most extra checks: with version C about 1 login in 5. I have not investigated why.
- With version B a user's very first login is challenged in about 16 of 100 cases, so newcomers would meet friction early.
- A second step (a code by phone or email) is a mild cost for most, but a real one for someone without a second device or
  with poor access. This data cannot say who those people are.

## Limits, and what counts against the reading
- **Age, gender and disability are not in the data**, so fairness for them cannot be checked. Country and device are only
  stand-ins: a country is where the login came from, not a nationality.
- **One seed.** Another training can move these shares, above all between B and C.
- **Small named countries are unsteady.** Poland's interval for A runs from 6.7% to 41.7% (127 users). India is near zero for
  A, so "Poland over India" gives a huge ratio that means little. I quote no ratio by name.
- **Worst over best is biased upwards**, because the two groups are picked after seeing the shares.
- **The groups overlap.** A tablet gap could partly be a country or history gap; I did not separate them.
- **Weighting leans on the short users.** They are 3,713 of the 55,081 logins but are weighed up to their 64% of the full
  file's normal test logins (`docs/decisions.md`, decision 4), so weighed figures for mixed groups depend heavily on them.
- **"Normal" means unmarked.** Some alarms counted as false could be attacks that the data does not mark.
- A lower false alarm share is not better protection: catch rates are in section 7, and this note does not compare them by
  group.

## Source
The data set, reference as in `docs/sources.md`:

- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.
