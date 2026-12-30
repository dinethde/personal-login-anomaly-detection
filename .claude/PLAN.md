# Plan: find the patterns

**Question:** which clues, together, separate thefts from honest logins?
**Status:** set up and decided. The research R1 to R3 is done and the owner accepted its changes (30 December 2026). Card 3 starts when the owner says so.

Status signs: ⬜ to do · 🔄 in progress · ✅ done and checked · ❌ needs fixing · ⏸ waiting for the owner

## 1. Already decided (30 December 2026)

- Group **logins, people and networks**.
- **k-means** finds the groups. **Isolation Forest** is the second check, because rare thefts can hide inside a large group.
- No autoencoder in this study.
- The study has its own branch.
- A short research step comes first, and another one after the results, before anything is written. Both use the `/ego-browser` skill.

## 2. Decisions of the owner

| # | Decision | Choice | Status |
| --- | --- | --- | --- |
| 1 | Which months? | Find patterns in February to August. Check them in September to November. Do not open December to February | Accepted, 30 Dec |
| 2 | Who is kept out? | A random 1 in 5 people, never used here, so that a later version has new people to be tested on | Accepted, 30 Dec |
| 3 | Which clues go in? | Every column of the file, as in section 3 | Accepted, 30 Dec |
| 4 | How many groups? | Logins: 10, 100 and 1,000. People and networks: 10, 30 and 100. Show all | Changed after R1, accepted 30 Dec |
| 5 | When is a pattern worth keeping? | Its groups hold at least 1 in 4 marked thefts and at most 1% of honest logins, in both periods. Next to it, show what section 3a lists | Rule accepted, 30 Dec; the extra numbers added after R3 |

## 3. Clues

Version 2 cut the version numbers off and dropped several columns. This study keeps every detail.

| Column | How it is used |
| --- | --- |
| Full browser string, browser with version, system with version | Yes, next to the short names of version 2 |
| Address, country, network, device | Yes |
| Login success | Yes, to count failed tries before a login |
| Time | Yes, with care: the makers of the data say the times contain randomness |
| Region, city | Tried, not trusted: they come from generated addresses and are blank for 34% of honest logins |
| Round-trip time | Looked at only: blank for 92.5% of honest logins, and assigned at random |
| User ID | Only to link the logins of one person. One ID stands for all failed tries with an unknown name: it counts for networks, never as a person |
| Theft mark, attack-address mark | **Never a clue.** They are the answer key, used after the groups are made |

k-means needs numbers, so each value becomes: is it new for this person, how rare is it among everybody, and how suddenly did it appear?

**The values are stand-ins** (R2): the makers replaced each real value by a random one, and equal values stayed equal. So we use only "same" and "how often",
never the age of a version or the owner of a network. Times contain noise, so "suddenly" and "failed tries just before" are counted over days or weeks.

| What is grouped | Clues |
| --- | --- |
| **Logins** | The three numbers above for each column; how often this person's address changes; number of earlier logins; days since the last login; failed tries just before; how rare this browser string is on this network |
| **People** | Number of logins; how many countries, networks, addresses and devices they use; how often these change; how regularly they log in |
| **Networks** | Number of logins and accounts; share of failed tries; accounts per address; share of first-time visitors; how long the network has been seen; browser strings per address; share of logins with its most common browser string |

**When people and networks are described:** at the start of each month, from the 90 days before it. So a theft never helps to describe its own victim or network.
February has no days before it, and people without a login in those 90 days have no description. Both are counted as "not in a group".

### 3a. Added after the research (30 December 2026)

- For each pattern, show how many different **victims** and **networks** its thefts have. If all come from one network, call it "one attacker", not a general pattern.
- Show September, October and November separately, next to the total.
- Show each result with and without the known browser string. That string was found before this study, so it is not a discovery of the groups.
- Repeat the grouping on a random 80% of the rows. Stable groups are called "stable", never "proven".
- Isolation Forest: 100 trees, 256 rows for each tree, three seeds, no tuning.
- Say in the findings that September to November was used before, and that the browser string was counted over everybody, the kept-out people too.

## 4. Tasks

The steps and the full check of each task are in its card.

| # | Task | How to check it | Status |
| --- | --- | --- | --- |
| 1 | Set up the branch, rules, package list and plan | Files are there, the git hooks work, `dev-v2` is unchanged | ✅ |
| 2 | Answer section 2 | Every row has a choice | ✅ |
| [R1](tasks/R1.md) | Research: grouping logins with k-means. Use `/ego-browser` | Every source opened, then compared again with the note | ✅ |
| [R2](tasks/R2.md) | Research: signs of thief networks and tools. Use `/ego-browser` | Same as R1 | ✅ |
| [R3](tasks/R3.md) | Research: checking patterns fairly. Use `/ego-browser` | Same as R1 | ✅ |
| | **Stop:** show the owner what the research suggests. They decide if section 2 or 3 changes | Their answer is in the plan | ✅ all accepted, 30 Dec |
| [3](tasks/3.md) | Read the full file, keep the exact values and add version 2's short names, keep out the people of decision 2 | Row and theft counts agree with a separate count of the file | ✅ |
| [4](tasks/4.md) | Build the clues from earlier logins only | Tiny examples with known answers; 200 logins counted again the slow way | ✅ |
| [5](tasks/5.md) | Group networks, then people, then logins | Same seed gives the same groups; other seeds give similar ones; the marks are not among the inputs | ✅ |
| [6](tasks/6.md) | Run Isolation Forest on the logins | Same seed, same scores | ✅ |
| [7](tasks/7.md) | Bring in the answer key: thefts and honest logins in each group | Totals equal the counts of task 3 | ✅ |
| [8](tasks/8.md) | Check the kept patterns in September to November | The rule of decision 5, with groups fixed before looking | 🔄 |
| [9](tasks/9.md) | Research the findings: who saw the same, who saw the opposite, and why. Use `/ego-browser` | Same as R1, and the results did not change | ✅ |
| [10](tasks/10.md) | Only then write one page of findings: which clues and methods to use next | Every number comes from a saved table; the owner can explain it | 🔄 |

Simulated copycats are placed into the finished groups separately in task 7. They never help to make the groups, because their
pattern may only show how we made them.

**Time:** code changes for the coursework stop on 2 January 2027. If this study is not finished by then, version 2 is handed in as it is.
