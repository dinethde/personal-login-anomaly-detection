# Part A: Application area review

The chosen domain is data mining for login security and fraud. The problem is account takeover: a thief logs in with a stolen password. The password is right, so the service must look for other signs.

## Simple scores on a person's own past

Freeman et al. (2016, p. 3) score how common a value, such as an IP address, is for everyone and for that person. On real LinkedIn logins, this caught 75% of attacks at a 10% false-alarm rate, without using labelled thefts (p. 11). A false alarm is an honest login flagged as odd.

Wiefling et al. (2022, p. 6) tested this type of score on a Norwegian login service. Their strongest attacker replayed 87 real takeovers (p. 9). One setting blocked 78.16%, with a median of six logins between extra checks for people with 12 past logins (p. 11). But people logged in only 3.8 times on average (p. 7), and with four past logins, blocking 82.76% or more meant a check at every login (p. 10).

Javed (2016, pp. 79-80) used fixed rules at a US research laboratory. They raised two or three alarms a week and found the one known break-in.

These methods are easy to explain and can work without labelled thefts, but they do not learn how much each sign matters.

## Learning from labelled thefts

**Logistic regression** learns a weight for each sign from past cases marked as theft or honest, and gives a probability. Freeman et al. (2016, p. 11) used it to weight the parts of their score. The share caught rose from 75% to 89% at the same false-alarm rate. Zhang et al. (2012, p. 6) used it at a US university. Of 126 flagged accounts, 124 were confirmed stolen. LinkedIn's defences had already blocked some attacks, so its labels may be unrepresentative (Freeman et al., 2016, p. 9).

A **decision tree** asks a chain of yes/no questions, so it can learn that two signs matter together. On simulated customers, one reached 99.86% accuracy (Manorom et al., 2024, pp. 3-4) but caught none of the eight test frauds. Nor did logistic regression, but eight frauds cannot rank methods.

Models that join many trees did better. On real game-account thefts, a random forest had 84% accuracy against 68% for logistic regression on 2010 data (Kim et al., 2017, p. 5). But it had only 23 confirmed cases (p. 2) and used clues from after login. For bank account takeover, a boosted-tree model (many small trees, each correcting the last) reached an AUC of 79.83% (Nayebi Kerdabadi et al., 2025, p. 6). AUC measures how well thefts are ranked above honest cases: 50% is guessing. This supports one small tree only indirectly.

## Learning what is normal

An **autoencoder** is a neural network that learns to rebuild its input. Trained mainly on normal records, it treats a badly rebuilt record as odd. It needs no labelled thefts.

Cain et al. (2024, p. 14) trained one autoencoder for each of 18 Adobe staff. For 13 of them, F1, which combines precision (the share of alarms that are right) and recall (the share of attacks caught), was 0.97 or more. But the odd logins were planted, and only odd locations showed clearly (p. 10). Fuentes et al. (2025, pp. 10-11) used real staff logs. Their models flagged about 5% of records, as planned, and caught nearly all of a few real attacks, too few to tell much. An autoencoder can also rebuild odd records perfectly (Bouman and Heskes, 2025, p. 1).

## How fair the tests are

High scores can come from easy tests:

- **Random splits.** Training may then include later records, or near-copies of test records. AL-Smadi (2026, pp. 5, 7-8) reports 99.6% recall for a random forest, but split overlapping time windows at random.
- **Planted attacks.** AL-Smadi (2026, p. 11) warns that synthetic hijacks "can overstate achievable accuracy". Split by time, with simulated attackers, boosted trees found only 18% to 42% of attack user-days (one person on one day) when the top 0.1% were checked (Abd et al., 2026, p. 11).
- **Accuracy on rare thefts.** The tree above looked almost perfect.

Sasikumar and Nagarajan (2026, pp. 1, 7) report 98.04% recall on the dataset I use, with a random split. Recall of 98.04%, precision of 99.41% (p. 13) and accuracy of 97.77% can only occur together if about 88% of test rows are "positive" (my calculation: 2.23% errors ÷ 2.54 errors per 100 positives). Marked thefts are far rarer, so this is probably not a theft catch rate.

## Comparison of approaches

*Table A1. How the main approaches compare.*

| Approach | Example study | Data | Notable result | Main weakness |
|---|---|---|---|---|
| Personal score | Freeman et al. (2016) | About 300,000 real LinkedIn logins; real and some simulated attacks (pp. 1, 9) | 75% caught at 10% false alarms, AUC 0.913 (p. 11) | People with no history left out (p. 9) |
| Personal score, large scale | Wiefling et al. (2022) | 31.3 million real login attempts (p. 7) | 78.16% of the strongest attackers blocked at one setting (p. 11) | Only 87 real cases; three of four attacker types simulated (p. 9) |
| Fixed rules | Javed (2016) | Real remote logins, seven test months (p. 78) | 89 alarms, including the known break-in (pp. 79-80) | One known break-in, so no catch rate (p. 80) |
| Logistic regression | Zhang et al. (2012) | Real logins at two US universities (pp. 4, 6) | 124 of 126 flagged accounts confirmed stolen (p. 6) | Only flagged accounts were confirmed, so missed thefts could stay unknown |
| One decision tree | Manorom et al. (2024) | 19,964 simulated transactions, 27 frauds (pp. 2-3) | 99.86% accuracy, 0 of 8 test frauds caught (pp. 3-4) | Far too few frauds, and accuracy hides the failure |
| Boosted trees | Nayebi Kerdabadi et al. (2025) | Tens of millions of real bank sessions, split by time (pp. 2, 5) | AUC 79.83% (p. 6) | Secret data; only sessions with a high-risk transaction (p. 2) |
| Autoencoder | Cain et al. (2024) | Logins of 18 staff, planted anomalies (pp. 10, 14) | F1 of 0.97 or more for 13 of 18 (p. 14) | Alarm line chosen on the same planted anomalies (p. 10) |

These results cannot be ranked: the data, attacks and false-alarm rates differ.

## What I take into my prototype

I take three techniques into Part B: **logistic regression**, a **decision tree** and an **autoencoder**. My main choice is logistic regression, for its evidence on real stolen logins and its readable weights. Two simple rivals test whether learning is worth it: a points checklist and a network score (how surprising the network is for that person). The autoencoder is discussed, not built.

I use the public version of the data of Wiefling et al. (2022). Its values were artificially rebuilt from real logins (das-group, 2022). Most of its attack examples cannot be used as thefts. I counted 3,096,977 rows from known attack addresses, but about 74% are failed logins, so nobody got in. Only 141 rows are marked as takeovers (140 successful), and 54 of those hit people with no earlier successful login. The paper reports 87 (p. 7); I found no explanation. I therefore simulate thieves.

Evidence against my choice:

- Its gain at LinkedIn came from real labelled thefts. Mine are simulated.
- A random forest beat it on game-account thefts.
- Wiefling et al. (2022, p. 5) rejected machine learning outlier methods, partly because login values are categories. My number clues may not fully answer this.
- In my practice months, it caught the fewest of 34 marked thefts: 20, against 29 for the network score (Part D).

## Use of large language models

I used Claude Code, an AI assistant made by Anthropic that runs Claude models, for most of the work on this coursework.

| Work | What the LLM did | My part |
|---|---|---|
| Sources (26 to 30 December 2026) | Found papers and datasets, took notes with page numbers, prepared the references | Chose the topic |
| Design (29 and 30 December) | Listed options, their weak points and a recommendation for each | Made the nine main decisions and approved the exam rules before any result |
| Code (30 December) | Wrote all the code and tests, worked out the expected test answers, and ran them | Approved the plan and task list for this version, and said when the exam could be opened |
| Report (30 December) | Wrote the first draft of Parts A to E, drew the diagram, and compared numbers and sources with the saved results and the papers | [STUDENT TO CONFIRM: what I changed and checked myself] |
| Marking (30 December) | Separate Claude agents scored the draft against the marking scheme, and faults in the text were corrected | Agreed to text corrections in advance |

An earlier version of this project (29 December) was written with the same help. Its log and code are kept in the project's repository. An LLM can be wrong, so Claude Code also tested the code and counted some results a second way (Part D).
