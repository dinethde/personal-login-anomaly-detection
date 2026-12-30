# Part D: Testing and evaluation

## Test methods

I tested two things: does the code do what I say, and does the idea work?

### Does the code do what I say?

- **25 small examples with a known answer,** 24 in section 8 and one in section 10. Most were worked out by hand from the rule. A few were counted a second time by other code, such as one regression score added up clue by clue. All 25 pass. Table D1 shows eight.
- **A slow recount.** The clues of 200 random logins were worked out again in the slowest, simplest way. All matched.
- **No looking ahead.** All logins from June on were changed. No clue before June changed.
- **Locked months.** The code refuses to read a file that is still closed.
- **A second count of the raw file.** The numbers of logins and thefts per month were counted again with other code, outside the notebook. They were equal.

*Table D1. Eight of the 25 tests.*

| Part | What is tested | Expected | Actual | Result |
|---|---|---|---|---|
| Cleaning | A version number is dropped | Opera Mobile | Opera Mobile | pass |
| Cleaning | Namibia (NA) is not read as missing | NA, NO | NA, NO | pass |
| Clues | Earlier logins; the same moment does not count | 0, 2, 2, 2, 3 | 0, 2, 2, 2, 3 | pass |
| Scoring | The line for 2% of 100 logins with scores 1 to 100 | 98 | 98 | pass |
| Far-away | K-means distance: login (3, 5), group (0, 1) | 5 | 5 | pass |
| Risky network | A theft counts only from day 8 | 0, 0, 0.5 | 0, 0, 0.5 | pass |
| Careful | Regression score, all points added up one by one | 2.3319 | 2.3319 | pass |
| Joining | Score 3.5 beats 3 of 4 earlier ones | 0.75 | 0.75 | pass |

The tests did not find everything. The final test stopped twice with an error before it showed any result. One cause was a real fault in the clues of the simulated slow thief. I repaired both without changing a setting or a rule, and added a test and a check for that fault.

### Does the idea work?

- **Split by date.** The system learns from the past and is judged on later months. Pendlebury et al. (2019, p. 6) show why a test that mixes past and future looks too good.
- **One limit for all methods:** a line that lets at most 1% of *all* honest logins above it, set on an earlier month. A **false alarm** is an honest login that is stopped.
- **Two tests with two names.** *Practice months*, September to November 2020: 38 marked thefts and simulated thieves. *Final test*, December 2020 and January 2021: these hold no marked theft, so only honest logins and simulated thieves.
- **Three repeats** (seeds), with new simulated thieves and newly trained models. A range such as "80.5% to 81.3%" covers the three.
- **Rivals:** the four methods of my earlier version 2, on the same terms, and each specialist alone.
- **A rule for winning, fixed before the final test.** It was saved in the project's public repository (`docs/decisions.md`, commit `f7357c9`, 30 December 2026), before the months were opened. Table D2 quotes it.

**What I had already seen.** Results on the marked thefts were known from my earlier versions when I planned this one. The practice months also helped to choose the methods. So the marked thefts show how well the system fits known thefts, not how well it will do on new ones.

## What I expected and what happened

*Table D2. The rule for winning, final test. All four conditions had to hold.*

| Condition | Result | Met? |
|---|---|---|
| 1. At most 1.05% of honest logins stopped, with every seed | 1.06% to 1.08% | **No** |
| 2. At least as many marked thefts as version 2's best (practice months) | 37 against 31 of 38 | Yes (known before) |
| 3. Hidden simulated thieves: at least 5 points above version 2's best, with every seed | 6.8 points | Yes |
| 4. Neither hidden kind caught less often | 9.0% against 2.9%, and 16.5% against 8.3% | Yes |

**By my own rule, the system did not win.** It missed the first condition by 0.01 to 0.03 points. Version 2's best method stopped 1.06%, so it misses that condition too. If other people had been drawn, the 1.07% could be anything from 0.92% to 1.24% (500 redraws of the people). So the miss may be luck, but a rule fixed beforehand is not changed afterwards. I still hand in this version, because it catches more at almost the same number of false alarms.

## Results

### The final test

*Table D3. December and January. All thieves here are simulated. "Hidden" kinds were never used for training or for a choice.*

| Method | Honest stopped | Far-away | Same country | Copycat | Home network (hidden) | Slow and patient (hidden) |
|---|---|---|---|---|---|---|
| **Version 3: three specialists** | 1.06% to 1.08% | 80.5% to 81.3% | 31.6% to 32.1% | 28.4% to 30.7% | 16.1% to 17.2% | 8.6% to 9.3% |
| Without far-away | 0.98% to 0.99% | 73.3% to 73.6% | 34.7% to 35.6% | 31.5% to 33.7% | 21.8% to 22.1% | 11.5% to 12.5% |
| Only far-away | 0.99% | 55.0% to 55.1% | 0.0% | 0.0% | 0.1% | 0.0% to 0.2% |
| Only risky network | 1.18% | 1.4% to 1.9% | 21.4% to 22.1% | 21.0% to 22.6% | 0.0% | 0.5% |
| Only careful | 1.18% to 1.19% | 78.0% to 78.4% | 34.1% to 36.4% | 30.2% to 33.2% | 36.6% to 38.1% | 18.7% to 20.3% |
| Version 2: network score | 1.06% | 79.7% to 80.7% | 4.7% to 5.3% | 5.0% to 5.6% | 8.0% to 8.7% | 2.4% to 3.3% |
| Version 2: regression | 0.78% to 0.85% | 45.3% to 48.8% | 6.6% to 11.6% | 1.2% to 2.2% | 1.2% to 2.8% | 2.3% to 3.9% |

Version 2's network score is one clue alone: how surprising is this network for this person? Its checklist and decision tree are in section 9. Many of their logins share one score, so a line at 1% hardly works for them. The checklist stopped nobody. The tree jumped with the seed: from 0% up to 41.2% of same-country thieves and 36.4% of copycats, more than my system, with at most 0.83% of honest logins stopped. A method that swings like this cannot be relied on, but its best run was better.

**For:** the system catches many more simulated thieves from the victim's own country than version 2's best method, and more of both hidden kinds. On far-away thieves the two are about equal.

**Against:**

- About seven in ten simulated copycats, more than eight in ten home-network thieves and nine in ten slow thieves **get through**.
- The careful specialist alone caught more than the three together on four of the five kinds, and about twice as many hidden thieves. But it also stopped more honest logins (1.18% to 1.19%).

### The marked thefts

*Table D4. Practice months, September to November 2020. The 38 thefts were marked by the company; all other thieves are simulated.*

| Method | Honest stopped | Marked thefts | Far-away (simulated) | Same country (simulated) | Copycat (simulated) |
|---|---|---|---|---|---|
| **Version 3: three specialists** | 0.82% to 0.84% | **37 of 38** | 70.5% to 71.6% | 23.9% to 24.0% | 22.9% to 23.2% |
| Without far-away | 0.87% to 0.88% | 36 of 38 | 72.6% to 72.7% | 35.5% to 36.2% | 34.0% to 34.6% |
| Without risky network | 0.95% to 0.97% | 28 of 38 | 76.0% to 76.4% | 17.1% to 18.0% | 14.9% to 15.5% |
| Without careful | 0.82% | 37 of 38 | 22.4% to 22.9% | 25.8% to 26.0% | 25.8% to 26.7% |
| Only risky network | 1.01% | 34 of 38 | 7.7% to 8.4% | 25.8% to 26.0% | 25.8% to 26.7% |
| Version 2: network score | 1.00% | 31 of 38 | 65.0% to 66.6% | 2.8% to 3.1% | 3.2% to 3.4% |

37 of 38 looks excellent, but it needs care:

- **It is not proven better.** Seven thefts were caught only by the new system and one only by version 2's network score. A fair coin gives a split at least that uneven in about 7% of cases, so luck cannot be ruled out.
- **The thefts are not independent.** The 38 come from only 19 networks, and 22 of them from one country label.
- **One specialist does most of the work.** The risky network alone catches 34. Thieves in this file come back to the same networks. We do not know how the company found its thefts. If it looked at networks too, this clue partly repeats its own search.
- **The waiting time is a guess.** I assume that a theft is confirmed after 7 days. At a 1% line, this specialist alone caught 35 of 38 in the contest of section 5, and 31 with 30 days. But from March to August, at 0.3%, 30 days did better: 58 against 52 of 80. So the effect is mixed.
- **Its knowledge was old in the last tests.** No theft is marked after November, so it learned nothing new for December to February.

### New and known people

*Table D5. Final test, by number of earlier logins. "-" means that this thief needs a victim with a history.*

| Earlier logins | Method | Honest stopped | Far-away (simulated) | Copycat (simulated) | Home network (simulated, hidden) |
|---|---|---|---|---|---|
| 0 | Three specialists | 0.77% | 41.1% to 46.6% | - | - |
| 0 | Version 2: network score | 2.77% | 66.8% to 71.7% | - | - |
| 1 to 9 | Three specialists | 1.04% to 1.05% | 82.7% to 84.0% | 21.6% to 23.4% | 0.9% to 1.6% |
| 1 to 9 | Version 2: network score | 0.81% | 77.7% to 79.0% | 0.0% to 0.1% | 3.0% to 4.0% |
| 10 or more | Three specialists | 1.28% to 1.31% | 99.2% to 99.8% | 37.5% to 41.4% | 35.4% to 38.3% |
| 10 or more | Version 2: network score | 0.49% | 88.2% to 91.9% | 11.9% to 12.4% | 14.3% to 14.9% |

New people are treated much better than in version 2, and all three groups stay under my ceiling of 3%. The price is that more far-away thieves pass at a first login. The gain on hidden thieves comes **only from people with 10 or more earlier logins**. With 1 to 9, the system finds almost none of the home-network thieves, and version 2's single clue found slightly more.

## Can it be improved?

The final test showed two weak spots. Honest people in small countries were stopped too often, and the far-away specialist used up false alarms without bringing much. A separate review of the model gave five ideas. I built the two with the best evidence:

- **Idea 1:** the far-away specialist judges only first logins. After that, the careful specialist knows the person.
- **Idea 2:** the three warnings are added up, instead of taking only the highest. Two specialists who are both a little worried can then raise an alarm together.

The rule for keeping an idea was written before I built them, but the rough numbers of the review were already known.

*Table D6. The two ideas on the practice months, September to November 2020. All thieves but the marked thefts are simulated.*

| | Honest stopped | Honest stopped, small countries | Marked thefts | Far-away | Same country | Copycat | Kept? |
|---|---|---|---|---|---|---|---|
| First version | 0.82% to 0.84% | 14.28% to 14.32% | 37 of 38 | 70.5% to 71.6% | 23.9% to 24.0% | 22.9% to 23.2% | |
| Idea 1 | 0.90% | 9.56% to 9.66% | 36 of 38 | 74.2% to 74.4% | 34.6% to 34.8% | 33.2% to 33.6% | No: one marked theft less |
| Idea 2 | 0.79% to 0.80% | 11.03% to 11.06% | 37 of 38 | 76.1% to 76.7% | 27.3% | 28.3% to 28.7% | **Yes** |

Then the settings and a new rule were locked, and **February 2021** was opened, once. The month holds no marked theft. Version 2 had used it before, with other simulated thieves.

*Table D7. The last test, February 2021. All thieves are simulated.*

| | Honest stopped | Honest stopped, small countries | Far-away | Same country | Copycat | Home network (hidden) | Slow and patient (hidden) |
|---|---|---|---|---|---|---|---|
| **First version** | 0.71% to 0.72% | 11.39% to 11.54% | 84.0% to 85.9% | 21.7% to 23.3% | 18.7% to 20.8% | 21.4% to 21.6% | 11.3% to 12.4% |
| Idea 1 | 1.06% to 1.08% | 9.47% | 83.0% to 84.3% | 34.9% to 36.7% | 32.4% to 34.5% | 25.2% to 26.4% | 13.9% to 14.5% |
| Idea 2 | 0.82% to 0.83% | 10.80% | 83.7% to 85.4% | 26.7% to 28.9% | 27.2% to 28.2% | 11.5% to 12.4% | 8.2% to 9.2% |
| Version 2: network score | 1.18% | 15.53% | 82.1% to 83.4% | 5.2% to 6.3% | 5.2% to 6.2% | 9.5% to 10.7% | 3.9% to 5.4% |

**The improvement did not hold.** Idea 2 failed two of its five conditions. On average over the five kinds it was not better with every seed (0.3 points worse with the weakest), and it caught 9.6 points fewer home-network thieves. My reading: a careful thief worries only one specialist. When warnings are added up, one voice counts for less.

**The first version stays.** In February it met all four conditions against version 2's best method: 0.71% to 0.72% of honest logins stopped, and at least 9.2 points more hidden thieves. Only three of the four were tested anew, because the marked thefts are those of the practice months. This does not wipe out the missed condition of the final test. Together, the two tests say that its false alarms move between about 0.7% and 1.1% from month to month.

Idea 1 looks good for hidden thieves in February, but it also stopped far more honest logins. It had lost before, by one marked theft, which may be luck. But I do not choose again after seeing the result. It is worth testing on new data.

**What I learnt:** the practice months could not show this fault, because I had kept the hidden thieves out of them. That is what hidden thieves are for.

## What the results mean

**Do three specialists find more than one score?** For the marked thefts, yes: 37 of 38, against 34 for the best specialist alone and 31 for version 2's best score. But these thefts were known before. For the simulated thieves it is not shown. Regression alone caught more on four of five kinds in the final test, but it also stopped more honest logins. And without marked thefts from later months, I cannot say which would do better on real ones.

**Different thieves need different clues.** Without the risky network, marked thefts fall from 37 to 28. Without the careful specialist, simulated far-away thieves fall from about 71% to about 23%. So each of these two adds something.

**The far-away specialist costs more than it brings.** Without it, the practice months lose one marked theft, but simulated same-country thieves rise from about 24% to about 36%. In the final test, honest logins stopped fall to 0.98% to 0.99%, and more hidden thieves are caught. Only far-away thieves are caught less often: about 73% instead of 81%. Without it, the system would even have met all four conditions of the final test. I saw this only afterwards, so I report it and do not change the system. One reason is the shared 1%: each specialist uses up a part of the false alarms.

**One network explains much of that rise.** Network 207674 in Norway had one theft in about 28,000 logins. All its logins get the same network score, so they fall above or below the line as a block. The simulated same-country thieves and copycats come from only 12 to 15 networks a month. So one block moves the result a lot, and the true uncertainty is larger than the narrow ranges in my tables.

**Regression adds no marked theft.** With and without it, the team catches 37 of 38. What it adds is far-away thieves on networks without earlier thefts, and the hidden kinds.

**Simple can beat clever.** The simple rule beat k-means, and logistic regression beat boosting on later months. Boosting led clearly on the learning months. Hand (2006, pp. 8-9) describes this pattern: the early lead of a more complex model can fade when customers change over time.

**The careful specialist only knows kinds it has seen something like.** When far-away thieves were left out of its training, it caught none of them in the practice months. For copycats the fall was from 26.4% to 7.6%. A new kind of thief can therefore slip through.

**A slow thief who passes once is safe.** Counting any of his logins instead of the first changed almost nothing. After the first login his network and address are part of the victim's history, so he looks normal.

## Insights for login security

1. **Remember where confirmed thefts came from.** This one count found most of the marked thefts and needs no trained model. A service must also decide how fast it confirms thefts. My data gives no clear answer on what a slower one costs.
2. **Set the line for everybody, and watch it every month.** A line drawn on November gave 1.07% in December and January. A line drawn on January gave about 0.72% in February. A service should measure this and move the line.
3. **Ask, do not block.** A made-up example: if 1 login in 10,000 were a copycat, a million logins would hold 100 of them. The system would catch about 30 and stop about 10,700 honest logins. So about 1 alarm in 360 would be a thief.
4. **Do not trust a new network at once.** The slow thief gets in because one accepted login makes his network familiar. A new network could count as familiar only after a passed second proof. Waiting a week was tried on the practice months, and it did not help.
5. **Protect the steps after login too.** Most simulated copycats pass. Changing a password or paying should need its own check.

## Strengths

- The rule was written down before the final test, and the missed condition is reported.
- All people are judged, also new ones, at one true limit. My earlier version drew its line only for people with a long history.
- Hidden thieves show how the system reacts to a thief it was not built for.
- The system gives a reason in words, and every method had a simple rival.

## Limitations

The first two could change the conclusion.

- **Few marked thefts, all seen before.** No new real theft was available, so I cannot say how the system does on new ones.
- **My own simulated thieves.** They show which tricks the clues can see. They do not show how often real thieves use them. For the far-away kind each network has the same chance. That favours rare networks, which are easy to see, so about 80% caught may be too high.
- **Artificial data from one Norwegian service.** Other services may differ.
- **Regression has a known fault:** a rarer new country lowers its score a little (Part C). I found it late and did not repair it.
- **One training run** decided between regression and boosting. In two later runs the rule gave the same winner, but boosting once caught more simulated thieves (Part B).
- **Boosting may not have shown its best.** The largest setting I tried was also the best one, so a larger one might do better.
- **Version 2's regression and tree** learned only from people with 10 or more logins, as in version 2, but were judged on everybody. That makes them look weaker.
- **Seven days until a theft is confirmed** is a guess. The data does not say.
- **Choices made on the practice months** make those results look a little too good. Table D7 shows how a gain there can disappear.
- **The same people** appear in learning and test months, with later logins.
- **Honest people share networks with thieves.** In the practice months, one network in Norway caused 126 false alarms for 75 people at a 0.3% line, and not one marked theft was caught there.
- **Small countries pay most.** Part E shows this.
