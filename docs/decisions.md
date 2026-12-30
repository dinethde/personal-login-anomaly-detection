# Decisions, locked before the final test

Written on 30 December 2026, after the practice test and before the file `final_test` (December and January) was opened. February stays closed.

## The settings
| Part | Setting | Chosen on |
|---|---|---|
| Clues | m = 0.5, usual rate of changing address 0.307 | learning months, honest logins only; February for the rate |
| Far-away thief | the simple rule, not k-means (5 groups) | people kept aside, then the practice months |
| Risky network | plain share, no fading, a theft counts after 7 full days | marked thefts of March to August |
| Careful thief | logistic regression, alpha = 100, 10 clues, 8,000 simulated thieves of each training kind | people kept aside, then the practice months |
| Joining | the highest of three scores on one scale, one line at 1% of all honest logins | nothing to choose |
| New people | at most 3% false alarms with 0, and with 1 to 9, earlier logins. The line keeps this by itself | the owner's number |

The code of sections 1 to 9 at this commit is the code of the test. Everything is learned again by the same recipe: learn from 1 March to 24 October, scale and line from 1 to 23 November, test from 1 December to 31 January.

## The final test
- All drawn people. Three seeds: 1, 2 and 3. 3,000 simulated thieves of each kind and seed.
- Five kinds of simulated thief. **Home network** and **slow and patient** were never used for training or for a choice.
- Rivals: version 2's four methods on the same terms, and each specialist alone.

## The rule for winning
Version 3 wins only if all four hold:
1. It stops at most 1.05% of all honest logins, with every seed.
2. It catches at least as many marked thefts as version 2's best method in the practice months. (There are no marked thefts in December and January.) This was already known when the rule was written: 37 against 31 of 38.
3. On the two hidden kinds together (the average of both, a slow thief counted at any of his logins) it catches at least 5 percentage points more than the best method of version 2, with every seed.
4. Neither hidden kind is caught less often than by that method, on average.

If one of them fails, the owner decides what is handed in.

## What was already seen
- **September to November:** used by versions 1 and 2 and the pattern search, and here to choose between methods.
- **All marked thefts** were known when version 3 was planned.
- **December to February:** version 2 opened these months once, with other simulated thieves. For version 3 only rows were counted.
- **A rehearsal** of section 9 ran on November to find mistakes in the code. The results for the hidden thieves were not looked at.

## Locked a second time, on the same day
The first run of the final test stopped with an error before it showed or saved any result: December and January hold no marked theft, and the code could not score an empty table. The repair skips an empty table (two lines in `sections/08_practice.py`). No setting and no rule changed. The rehearsal was then repeated on a month with its thefts taken out.

A second run stopped as well, again before any result was shown or saved. The clues of the slow thief had a fault: his own earlier logins were taken out of everybody's daily counts, although they were never in them. Now they are not taken out, a small example checks it, and the code stops if a clue is not a number. The practice results stayed the same, because they hold no slow thieves. The rehearsal then ran on September, October and November with all three seeds, without looking at the hidden thieves. No setting and no rule changed.

# Improving the model (card 7.2)

## The rule for choosing an idea, written before building
Two ideas are rivals. **Idea 1:** the far-away specialist judges only first logins, compared with other first logins. **Idea 2:** add up the three warnings instead of taking the highest. The model reviewer had already tried both on the practice months, so their rough numbers are known (`docs/model-review.md`).

Both are tested beside the first version on September to November, month by month, three seeds, limit 1%, with the three training kinds of simulated thieves only. An idea is kept only if all four hold:
1. At most 1.05% of honest logins stopped, with every seed.
2. No fewer marked thefts than the first version.
3. More simulated thieves on average over the three kinds, with every seed.
4. Fewer honest logins stopped in small countries (each under 1% of the honest logins of the learning months).

If both pass, the one with fewer false alarms in small countries is kept. If none passes, the first version stays. The table also shows the result without network 207674, but this does not decide.

## Result of the choice
Idea 2 passes all four conditions on September to November. Idea 1 misses one marked theft more than the first version (36 against 37 of 38), so it is out. The numbers are in `outputs/10_ideas.csv`.

## Locked before February is opened
**Settings:** everything of the first version stays. Only the joining changes: each score on the shared scale becomes a warning, -ln(1 - score + 1/n), with n the number of honest logins of the line month. The three warnings are added up. One line at 1% of all honest logins, drawn on 1 to 24 January. Learning: 1 March to 24 December. Test: 1 to 28 February 2021. Three seeds, 3,000 simulated thieves of each of the five kinds. The code is `sections/10_improved.py` at this commit.

**The rule.** Both models are first judged by the four conditions of the first final test, against version 2's best method. Then the improved model is better than the first version only if all five hold:
1. It stops at most 1.05% of honest logins, or no more than the first version, with every seed.
2. No fewer marked thefts in the practice months (already known: 37 against 37 of 38).
3. More simulated thieves on average over the five kinds, with every seed.
4. Fewer honest logins stopped in small countries, on average.
5. Neither hidden kind is caught more than 1 percentage point less often, on average.

**Handed in:** the model that meets the four conditions against version 2. If both do, the improved one if it is better by the five conditions, otherwise the first. If neither does, the owner decides.

**What was already seen:** version 2 used February once, with other simulated thieves. For version 3 only rows were counted. The code was rehearsed on November; the results for the hidden thieves were not looked at.

## Result of February, 30 December 2026
Opened once, at 19:17 to 19:23, right after the commit with the rule. The first version meets all four conditions against version 2. The improved version misses condition 3 against version 2, and conditions 3 and 5 against the first version. So **the first version is handed in**, as the rule says. No setting changed afterwards. The tables are `outputs/10_february.csv` and `outputs/10_rule.csv`.

Checks added after February, which change no choice: the contest of section 6 with two more seeds, and k-means on all ten clues.
