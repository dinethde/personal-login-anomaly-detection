# Part D: Testing and evaluation

Part C described a system that looks reasonable on paper. This part examines whether it can be trusted. It first checks that the code is correct, then measures how well the system finds thieves, and finally considers what the results mean and where they are weak.

## Test methods

### Checking the code

A wrong calculation can produce convincing results, so the code was tested before the system was judged. The main method was a set of **25 small examples with a known answer**, 24 in section 8 and one in section 10. Most expected answers were worked out by hand from the rule. A few were calculated a second time by different code, such as one regression score added up clue by clue. All 25 pass, and Table D1 shows eight of them.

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

Four further checks looked for faults that small examples can miss. The clues of 200 random logins were recalculated with the slowest and simplest method, and all matched. To prove that no clue looks into the future, all logins from June onwards were changed, and no clue before June changed. The code also refuses to open a test month that is still closed. Finally, the monthly numbers of logins and thefts were counted again from the raw file with separate code outside the notebook, and they were equal.

The tests did not find everything. The final test stopped twice with an error before it showed any result, and one cause was a real fault in the clues of the simulated slow thief. Both problems were repaired without changing a setting or a rule, and a test and a check for that fault were added.

### Measuring the effectiveness

Correct code can still implement a poor idea. To measure whether the idea works, the system learns from the past and is judged on later months. Pendlebury et al. (2019, p. 6) show that mixing past and future makes results look too good.

Two periods are used. The **practice months**, September to November 2020, contain 38 marked thefts as well as simulated thieves. The **final test**, December 2020 and January 2021, contains no marked theft, so it uses honest logins and simulated thieves only.

All methods work under the same limit. The alarm line is set on an earlier month so that at most 1% of *all* honest logins lie above it. An honest login that is stopped is a **false alarm**. Each test is repeated three times with different random starting values, called seeds, which give new simulated thieves and newly trained models. A range such as "80.5% to 81.3%" covers the three repeats. For comparison, each specialist is also tested alone, together with the four methods of version 2 of this project.

The conditions for success were fixed before the final test. They were saved in the project's public repository (`docs/decisions.md`, commit `f7357c9`, 30 December 2026) before the months were opened.

One limit of this design must be stated in advance. The results on the marked thefts were known from earlier versions, and the practice months helped to choose the methods. The marked thefts therefore show how well the system fits known thefts, not how well it will find new ones.

## Expected and actual results

Table D2 compares the four conditions with the outcome of the final test. All four had to be met.

*Table D2. The rule for winning, final test. All four conditions had to hold.*

| Condition | Result | Met? |
|---|---|---|
| 1. At most 1.05% of honest logins stopped, with every seed | 1.06% to 1.08% | **No** |
| 2. At least as many marked thefts as version 2's best (practice months) | 37 against 31 of 38 | Yes (known before) |
| 3. Hidden simulated thieves: at least 5 points above version 2's best, with every seed | 6.8 points | Yes |
| 4. Neither hidden kind caught less often | 9.0% against 2.9%, and 16.5% against 8.3% | Yes |

**By this rule, the system did not succeed.** It missed the first condition by 0.01 to 0.03 percentage points. The best method of version 2 stopped 1.06% and would have missed it too. The result also depends on which people are in the sample. When the people were drawn again 500 times, the average of 1.07% varied between 0.92% and 1.24%. The miss may therefore be due to chance, but a rule fixed beforehand should not be changed afterwards. This version was still chosen for submission, because it finds more thieves than version 2 at almost the same number of false alarms.

## Results

### The final test

Table D3 shows the final test in detail. The two kinds called "hidden" were never used for training or for any choice.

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

The network score of version 2 is a single clue: how surprising the network is for this person. It was the strongest rival. The checklist and the decision tree of version 2 are shown in section 9 of the notebook. They give many logins the same score, so a 1% line hardly works for them. The checklist stopped nobody. The tree changed strongly between seeds. Its best run caught up to 41.2% of same-country thieves and 36.4% of copycats, more than the present system, with at most 0.83% of honest logins stopped, while the other two runs caught none. A method this unstable cannot be relied on, but its best run was better.

The results support the design in one respect. The system finds many more simulated thieves from the victim's own country than the best method of version 2, and more of both hidden kinds. On thieves from far away, the two are about equal.

They also show two clear weaknesses. Most careful thieves still get through: about seven in ten simulated copycats, more than eight in ten home-network thieves and nine in ten slow thieves. In addition, the careful specialist alone caught more than the three together on four of the five kinds, including about twice as many hidden thieves, although it also stopped more honest logins (1.18% to 1.19%).

### The marked thefts

Simulated thieves only show what the system can do against invented behaviour. Table D4 therefore turns to the thefts that the company confirmed.

*Table D4. Practice months, September to November 2020. The 38 thefts were marked by the company; all other thieves are simulated.*

| Method | Honest stopped | Marked thefts | Far-away (simulated) | Same country (simulated) | Copycat (simulated) |
|---|---|---|---|---|---|
| **Version 3: three specialists** | 0.82% to 0.84% | **37 of 38** | 70.5% to 71.6% | 23.9% to 24.0% | 22.9% to 23.2% |
| Without far-away | 0.87% to 0.88% | 36 of 38 | 72.6% to 72.7% | 35.5% to 36.2% | 34.0% to 34.6% |
| Without risky network | 0.95% to 0.97% | 28 of 38 | 76.0% to 76.4% | 17.1% to 18.0% | 14.9% to 15.5% |
| Without careful | 0.82% | 37 of 38 | 22.4% to 22.9% | 25.8% to 26.0% | 25.8% to 26.7% |
| Only risky network | 1.01% | 34 of 38 | 7.7% to 8.4% | 25.8% to 26.0% | 25.8% to 26.7% |
| Version 2: network score | 1.00% | 31 of 38 | 65.0% to 66.6% | 2.8% to 3.1% | 3.2% to 3.4% |

Catching 37 of 38 thefts appears excellent, but this number should be read with care for four reasons.

First, it does not prove that the system is better than version 2. Seven thefts were caught only by the new system and one only by the network score of version 2. Pure chance would produce a split at least this uneven in about 7% of cases.

Second, the thefts are not independent of each other. They come from only 19 networks, and 22 of them from one country label.

Third, one specialist does most of the work. The risky network alone catches 34, because thieves in this data return to the same networks. It is not known how the company found its thefts. If it also looked at networks, this clue partly repeats the company's own search.

Fourth, the result depends on the assumption that a theft is confirmed after 7 days. At a 1% line, this specialist alone caught 35 of 38 thefts in the contest of section 5, but 31 when confirmation took 30 days. From March to August, at a 0.3% line, the longer delay did better, with 58 against 52 of 80. The effect is therefore mixed. No theft is marked after November, so the specialist also learned nothing new for the later tests.

### New and known people

Part A showed that personal scores depend on a person's history. Table D5 examines whether this is also true here.

*Table D5. Final test, by number of earlier logins. A dash means that this kind of thief needs a victim with a history.*

| Earlier logins | Method | Honest stopped | Far-away (simulated) | Copycat (simulated) | Home network (simulated, hidden) |
|---|---|---|---|---|---|
| 0 | Three specialists | 0.77% | 41.1% to 46.6% | - | - |
| 0 | Version 2: network score | 2.77% | 66.8% to 71.7% | - | - |
| 1 to 9 | Three specialists | 1.04% to 1.05% | 82.7% to 84.0% | 21.6% to 23.4% | 0.9% to 1.6% |
| 1 to 9 | Version 2: network score | 0.81% | 77.7% to 79.0% | 0.0% to 0.1% | 3.0% to 4.0% |
| 10 or more | Three specialists | 1.28% to 1.31% | 99.2% to 99.8% | 37.5% to 41.4% | 35.4% to 38.3% |
| 10 or more | Version 2: network score | 0.49% | 88.2% to 91.9% | 11.9% to 12.4% | 14.3% to 14.9% |

New people are stopped much less often than with the network score of version 2, and all three groups stay below the limit of 3% set for this project. The price is that more far-away thieves pass at a first login. The gain on hidden thieves comes **only from people with 10 or more earlier logins**. For people with 1 to 9, the system finds almost none of the home-network thieves, slightly fewer than the single clue of version 2.

## Attempted improvement

The final test revealed two weaknesses that could be addressed. Honest people in small countries were stopped too often, and the far-away specialist used up false alarms while adding little. A separate review of the model suggested five ideas, and the two with the best evidence were built.

In **idea 1**, the far-away specialist judges only first logins, because the careful specialist knows the person after that. In **idea 2**, the three warnings are added up instead of taking only the highest, so that two specialists who are both slightly concerned can raise an alarm together. The rule for accepting an idea was written before they were built, although rough numbers from the review were already known. Table D6 shows the result on the practice months.

*Table D6. The two ideas on the practice months, September to November 2020. All thieves but the marked thefts are simulated.*

| | Honest stopped | Honest stopped, small countries | Marked thefts | Far-away | Same country | Copycat | Kept? |
|---|---|---|---|---|---|---|---|
| First version | 0.82% to 0.84% | 14.28% to 14.32% | 37 of 38 | 70.5% to 71.6% | 23.9% to 24.0% | 22.9% to 23.2% | |
| Idea 1 | 0.90% | 9.56% to 9.66% | 36 of 38 | 74.2% to 74.4% | 34.6% to 34.8% | 33.2% to 33.6% | No: one marked theft less |
| Idea 2 | 0.79% to 0.80% | 11.03% to 11.06% | 37 of 38 | 76.1% to 76.7% | 27.3% | 28.3% to 28.7% | **Yes** |

Idea 2 was accepted for a last test. Its settings and a new rule with five conditions were fixed, and **February 2021** was opened once. This month contains no marked theft, and version 2 had used it before with other simulated thieves.

*Table D7. The last test, February 2021. All thieves are simulated.*

| | Honest stopped | Honest stopped, small countries | Far-away | Same country | Copycat | Home network (hidden) | Slow and patient (hidden) |
|---|---|---|---|---|---|---|---|
| **First version** | 0.71% to 0.72% | 11.39% to 11.54% | 84.0% to 85.9% | 21.7% to 23.3% | 18.7% to 20.8% | 21.4% to 21.6% | 11.3% to 12.4% |
| Idea 1 | 1.06% to 1.08% | 9.47% | 83.0% to 84.3% | 34.9% to 36.7% | 32.4% to 34.5% | 25.2% to 26.4% | 13.9% to 14.5% |
| Idea 2 | 0.82% to 0.83% | 10.80% | 83.7% to 85.4% | 26.7% to 28.9% | 27.2% to 28.2% | 11.5% to 12.4% | 8.2% to 9.2% |
| Version 2: network score | 1.18% | 15.53% | 82.1% to 83.4% | 5.2% to 6.3% | 5.2% to 6.2% | 9.5% to 10.7% | 3.9% to 5.4% |

**The improvement did not hold.** Idea 2 failed two of its five conditions. Averaged over the five kinds, it was not better with every seed, and was 0.3 percentage points worse with the weakest. It also caught 9.6 percentage points fewer home-network thieves. A likely explanation is that a careful thief alerts only one specialist. When the warnings are added up, a single voice counts for less.

**The original design was therefore kept.** In February it met all four conditions against the best method of version 2. It stopped 0.71% to 0.72% of honest logins and caught at least 9.2 percentage points more hidden thieves. Only three of the four conditions were tested anew, because the marked thefts are those of the practice months. This success does not cancel the condition missed in the final test. Together, the two tests show that false alarms move between about 0.7% and 1.1% from month to month.

Idea 1 caught more hidden thieves in February, but it also stopped far more honest logins. It had been rejected earlier because of a single marked theft, which may be chance. Choosing it after seeing the result would break the rule, so it remains an idea to test on new data.

This attempt also shows why some thieves were kept hidden. The practice months gave no sign of the fault, because they did not contain the hidden kinds.

## Interpretation

The question in Part C was whether three specialists find more than one score. **For the marked thefts, the answer is yes**, with 37 of 38 against 34 for the best specialist alone and 31 for the best score of version 2. These thefts were known beforehand, however. **For the simulated thieves, it is not shown.** Logistic regression alone caught more on four of the five kinds in the final test, but it also stopped more honest logins. Without marked thefts from later months, it cannot be said which would do better on real ones.

The specialists contribute differently. Without the risky network, the marked thefts caught fall from 37 to 28. Without logistic regression, they stay at 37, but the simulated far-away thieves caught in the practice months fall from about 71% to about 23%, and almost no hidden thieves are found in the final test. Each of these two adds something the other cannot.

The far-away specialist is harder to justify, because the three share one allowance of 1% and each uses up part of it. Without this specialist, the practice months lose one marked theft, but the simulated same-country thieves caught rise from about 24% to about 36%. In the final test, the honest logins stopped fall to between 0.98% and 0.99%, and more hidden thieves are caught. Only far-away thieves are caught less often, at about 73% instead of 81%. The system would even have met all four conditions. This was seen only after the test, so it is reported here and the system was not changed.

Part of this rise comes from a single network. Network 207674 in Norway had one theft in about 28,000 logins. All of its logins receive the same network score, so they fall above or below the line together. The simulated same-country thieves and copycats come from only 12 to 15 networks a month, so one such network can move the result considerably. The true uncertainty is therefore larger than the narrow ranges in the tables suggest.

The results also say something about the choice of technique. The simple rule beat k-means, and logistic regression beat boosting on later months, although boosting led clearly at first. Hand (2006, pp. 8-9) describes the same pattern, in which the early lead of a complex model can fade when customers change.

Two types of thief remain difficult. The first is a new kind. When far-away thieves were left out of training, the careful specialist caught none of them in the practice months, and for copycats its result fell from 26.4% to 7.6%. The second is a patient thief who passes once. Counting any of his logins instead of only the first changed almost nothing, because his network and address have then become part of the victim's history.

## Insights for login security

These findings lead to five recommendations for a service that wants to protect its accounts.

1. **Remember where confirmed thefts came from.** This single count found most of the marked thefts and needs no trained model. How quickly thefts must be confirmed remains open, because the evidence on this was mixed.
2. **Watch the alarm line every month.** A line set on November gave 1.07% false alarms in December and January, while a line set on January gave about 0.72% in February. A service should measure this and adjust the line.
3. **Ask for a second proof instead of blocking.** As an invented example, suppose that 1 login in 10,000 were a copycat. A million logins would then contain 100 of them. The system would catch about 30 and stop about 10,700 honest logins, so about 1 alarm in 360 would be a thief.
4. **Do not trust a new network at once.** The slow thief succeeds because one accepted login makes his network familiar. A network could instead become familiar only after a second proof. Simply waiting a week was tried on the practice months and did not help.
5. **Protect the actions after login as well.** Because most simulated copycats pass, changing a password or making a payment should have its own check.

## Strengths

The evaluation has four main strengths. The rule for success was written before the final test, and the condition that was missed is reported. All people are judged under one true limit, including new ones, while version 2 set its line only for people with a long history. Hidden thieves show how the system reacts to behaviour it was not built for. Finally, every method had a simple rival, and the system gives a reason in words for each alarm.

## Limitations

Two limitations could change the conclusion. The first is that there are **few marked thefts, and all of them had been seen before**. It cannot be said how the system would perform on new ones. The second is that **the simulated thieves were designed for this project**. They show which behaviour the clues can detect, not how often real thieves behave this way. For the far-away kind, every network has the same chance of being used. This favours rare networks, which are easy to notice, so the result of about 80% may be too high.

Other limitations concern the data. It is artificial and comes from one Norwegian service, so other services may differ. The same people appear in the learning and test months, with later logins. Honest people also share networks with thieves. In the practice months, one network in Norway caused 126 false alarms for 75 people at a 0.3% line, and no marked theft was caught there.

The remaining limitations concern the methods:

- **Logistic regression has a known fault.** A rarer new country slightly lowers its score (Part C). This was found late and not repaired.
- **The choice between regression and boosting was based on one training run.** Two later runs gave the same winner under the rule, but boosting once caught more simulated thieves (Part B). The largest boosting setting that was tried was also the best, so a larger one might do better.
- **Version 2's regression and tree may look weaker than they are.** As in version 2, they learned only from people with 10 or more logins, but were judged on everybody.
- **The seven days until a theft is confirmed are an assumption**, which the data cannot verify.
- **The practice months look slightly too good**, because choices were made on them. Table D7 shows how a gain there can disappear.

One weakness affects people directly: honest users from small countries are stopped far more often than others. Part E examines this.
