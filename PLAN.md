# Plan: find the patterns

**Question:** which clues, together, separate thefts from honest logins?
**Status:** set up. Waiting for the owner's answers in section 2. Nothing is built before that.

Status signs: ⬜ to do · 🔄 in progress · ✅ done and checked · ❌ needs fixing · ⏸ waiting for the owner

## 1. Already decided (30 December 2026)
- Group **logins, people and networks**.
- **k-means** finds the groups. **Isolation Forest** is the second check, because rare thefts can hide inside a large group.
- No autoencoder in this study.
- The study has its own branch.

## 2. Decisions for the owner

| # | Decision | Suggestion | Your choice |
|---|---|---|---|
| 1 | Which months? | Find patterns in February to August. Check them in September to November. Do not open December to February | |
| 2 | Who is kept out? | A random 1 in 5 people, never used here, so that a later version has new people to be tested on | |
| 3 | Which clues go in? | The lists in section 3 | |
| 4 | How many groups? | Try 10, 30 and 100 and show all three | |
| 5 | When is a pattern worth keeping? | Its groups hold at least 1 in 4 marked thefts and at most 1% of honest logins, in both periods | |

## 3. Suggested clues

| What is grouped | Clues |
|---|---|
| **Logins** | New, unusual and rare values for country, network, browser, system and device; new address; how often this person's address changes; number of earlier logins; days since the last login; failed tries just before |
| **People** | Number of logins; how many countries, networks, addresses and devices they use; how often these change; how regularly they log in |
| **Networks** | Number of logins and accounts; share of failed tries; accounts per address; share of first-time visitors; how long the network has been seen |

**Never a clue:** the theft mark and the attack-address mark. They are the answer key, used only after the groups are made.

## 4. Tasks

| # | Task | How to check it | Status |
|---|---|---|---|
| 1 | Set up the branch, rules, package list and plan | Files are there, the git hooks work, `dev-v2` is unchanged | ✅ |
| 2 | Answer section 2 | Every row has a choice | ⏸ |
| 3 | Read the full file, clean it with version 2's rules, keep out the people of decision 2 | Row and theft counts agree with a separate count of the file | ⬜ |
| 4 | Build the clues from earlier logins only | Tiny examples with known answers; 200 logins counted again the slow way | ⬜ |
| 5 | Group networks, then people, then logins | Same seed gives the same groups; other seeds give similar ones; the marks are not among the inputs | ⬜ |
| 6 | Run Isolation Forest on the logins | Same seed, same scores | ⬜ |
| 7 | Bring in the answer key: thefts and honest logins in each group | Totals equal the counts of task 3 | ⬜ |
| 8 | Check the kept patterns in September to November | The rule of decision 5, with groups fixed before looking | ⬜ |
| 9 | One page of findings: which clues and methods to use next | Every number comes from a saved table; the owner can explain it | ⬜ |

Simulated copycats are placed into the finished groups separately in task 7. They never help to make the groups, because their
pattern may only show how we made them.

**Time:** code changes for the coursework stop on 2 January 2027. If this study is not finished by then, version 2 is handed in as it is.

## 5. Honest limits
- Grouping finds **unusual** logins, not thieves. Most unusual logins are honest.
- There are only 141 marked thefts from February to November, so one group may look good by luck.
- September to November was already looked at in versions 1 and 2, and some patterns were tested on both periods on 30 December.
  That check is therefore not a fresh exam, for the kept-out people either.
- The service's own team marked the thefts. A pattern may partly show how they searched.
