# Part D: Testing and evaluation

## Test methods

I tested two things: whether the code does what I say, and whether the idea works.

### Does the code do what I say?

Section 8 runs 26 correctness tests, most of them on tiny made-up examples and a few on the sample. Claude Code wrote them. For the made-up examples it worked out the expected answer from the rule, not from the code's output. All 26 passed. Table D1 shows eight of them.

*Table D1. Eight of the 26 correctness tests: expected against actual.*

| Part | What is tested | Expected | Actual | Result |
|---|---|---|---|---|
| Cleaning | A version number is dropped | Opera Mobile | Opera Mobile | pass |
| Cleaning | Namibia (NA) is not read as missing | NA, NO | NA, NO | pass |
| Split | Exam logins while the exam is closed | refused | refused | pass |
| History | Earlier logins; the same moment does not count | 0, 1, 2, 2, 0 | 0, 1, 2, 2, 0 | pass |
| Clues | Surprise: new value, usual value, first login ever | 4.605, 0.062, 1.386 | 4.605, 0.062, 1.386 | pass |
| Simulated thieves | Home-network copycats on a network the victim knows | 0 | 0 | pass |
| Scoring | 10 logins tie, 5 fit: half of the tied thief counts | 0.25 | 0.25 | pass |
| Methods | Checklist: nothing new; new country and network | 0, 5 | 0, 5 | pass |

A test that can never fail proves nothing. So the code was also broken on purpose in six places: cleaning, history, taking out a person's own logins, ties, thieves and dates. Each time a test failed or the notebook stopped. This was done outside the notebook, so its output is not shown. Section 2 also recounts every clue of 200 random logins from before the exam months, with a slow, separate method. All of them matched. After the exam, the five copycat rates of logistic regression and its false alarm rate for Norway were counted again with separate code. They were the same.

### Does the idea work?

- **Split by date.** The methods learn from February to August 2020. The exam is December 2020 to February 2021. Learning from later logins would make the results look too good (Pendlebury et al., 2019, section 4.1).
- **The same allowance for all.** A *false alarm* is an honest login that raises an alarm. Each method may raise one on exactly 1% of honest logins. Then I count the simulated thieves above that line. If many logins share the score at the line, only the fitting part of them counts.
- **Five repeats.** Each has new training logins and new simulated thieves.
- **A win rule fixed before the exam.** Logistic regression wins only if it catches more simulated copycats than the network score in all five repeats. The network score is one clue alone: how surprising is this network for this person?

**What I had already seen.** Version 1 of this project had used September to November, so those are only practice months. On 30 December there was also an early trial, too soon, which was deleted, so its output is not shown. It used only the learning months. The exam rules were written before it ran. No method was scored on December to February before the exam was opened, once.

## What I expected and what happened

*Table D2. Expected against actual, exam months, 1% false alarms, average of five repeats.*

| What I expected | Why | What happened | Met? |
|---|---|---|---|
| All methods catch easy simulated thieves | Their network is nearly always new for the victim | 95.5% to 98.5% caught | Yes |
| Logistic regression beats the network score on simulated copycats | Early trial: about 47% against about 42%. In the practice months only 51.8% against 51.1%, so a small lead at most was likely | 54.7% against 51.1%, ahead in all five repeats | Yes |
| The decision tree might beat logistic regression | Early trial: about 59% for the tree | 57.4% against 54.7%, ahead in all five repeats | Yes, against my main method |
| The held-back home-network copycat is caught less often by the tree than by logistic regression | On the people kept aside: 36.2% against 49.9% | 43.7% against 68.5% | Yes |

I had no forecast for the marked thefts. That result is the biggest disappointment.

## Results

**Main result:** by the rule fixed before the exam, logistic regression won, catching 54.7% of simulated copycats against 51.1% for the network score. It lost to the decision tree, which is not in the rule, in all five repeats (57.4%).

**Main weakness:** on the 34 marked thefts, which I did not simulate, logistic regression caught the fewest: 20, against 29 for the network score.

### Simulated copycats, the main test

*Table D3. Simulated copycats caught at 1% false alarms, exam months (section 9).*

| Repeat | Checklist | Network score | Logistic regression | Decision tree |
|---|---|---|---|---|
| 1 | 0.0% | 50.7% | 54.2% | 56.9% |
| 2 | 0.0% | 50.4% | 53.3% | 57.4% |
| 3 | 0.0% | 51.9% | 55.6% | 57.1% |
| 4 | 0.0% | 51.5% | 55.0% | 57.3% |
| 5 | 0.0% | 51.0% | 55.2% | 58.2% |

The win is clear but small. The five repeats share the same honest logins, so I also redrew the people of the first repeat 500 times. The middle 95% of the results put logistic regression 2.0 to 4.6 points above the network score, and 1.2 to 4.7 points below the tree. In the practice months its lead over the network score was at most 1.1 points, and the same kind of range included zero. So the size of the lead changes with the months.

At a 10% allowance, logistic regression caught about 82% (average of five repeats; the chart in section 9 shows the first). Freeman et al. (2016, p. 11) report 89% at 10%, but with real thefts on other data, so this only shows that the size is not strange.

### All four simulated thieves

*Table D4. Simulated thieves caught, exam months, average of five repeats.*

| False alarms | Method | Easy (simulated) | Same country (simulated) | Copycat (simulated) | Home-network copycat (simulated) |
|---|---|---|---|---|---|
| 1% | Checklist | 97.9% | 34.8% | 0.0% | 0.0% |
| 1% | Network score | 97.5% | 51.5% | 51.1% | 54.9% |
| 1% | Logistic regression | 98.5% | 59.8% | 54.7% | 68.5% |
| 1% | Decision tree | 95.5% | 59.2% | 57.4% | 43.7% |
| 5% | Checklist | 99.6% | 74.8% | 63.3% | 100.0% |
| 5% | Network score | 99.5% | 67.0% | 66.2% | 99.5% |
| 5% | Logistic regression | 99.6% | 84.6% | 72.3% | 100.0% |
| 5% | Decision tree | 99.6% | 76.8% | 65.2% | 93.3% |

The home-network copycat was never used for training. Here the order turns round: at 1%, logistic regression caught 68.5% of these simulated thieves and the tree 43.7%. At 5%, logistic regression was the best or level with the best on every simulated thief, ordinary copycats included. In the first repeat, the tree led on copycats only up to an allowance of about 1.6%.

**Is the better hidden thief easier to catch?** No. 68.5% and 54.7% cannot be compared directly. A home-network copycat always has a network that is new for the victim, but an ordinary one often does not. On new networks only, logistic regression caught 87.1% of ordinary copycats (first repeat; the 68.5% is the average of five). So hiding on a home network does help the thief.

### Newer people

The main results are for people with at least 10 logins in the learning months. Table D5 shows newer people, judged with the same alarm line. Section 10 has the other simulated thieves.

*Table D5. Newer people in the exam months, by number of earlier logins.*

| Earlier logins | What is counted | Network score | Logistic regression | Decision tree |
|---|---|---|---|---|
| 0 | Honest: false alarms | 11.6% | 15.6% | 41.5% |
| 0 | Easy (simulated): caught | 89.3% | 87.3% | 90.7% |
| 1 to 4 | Honest: false alarms | 3.2% | 4.3% | 4.3% |
| 1 to 4 | Copycat (simulated): caught | 41.0% | 34.5% | 51.9% |
| 5 to 9 | Honest: false alarms | 2.3% | 2.7% | 2.2% |
| 5 to 9 | Copycat (simulated): caught | 45.7% | 41.3% | 48.7% |
| 10 or more | Honest: false alarms | 1.0% | 0.9% | 0.9% |
| 10 or more | Copycat (simulated): caught | 45.8% | 45.4% | 48.9% |

The first login ever is the weakest part. There is no history, so nothing can be strange *for this person*. Logistic regression would ask 15.6% of these honest people for more proof, and the tree 41.5%. With 1 to 9 earlier logins, logistic regression was also worse than the plain network score, in both false alarms and simulated copycats caught. On same-country thieves it was better (section 10).

### The 34 marked thefts

These come from the practice months, already seen in version 1, so this is not a fresh test. I made no choice with them.

*Table D6. Marked thefts caught at the main people's 1% line (section 11). A range covers the five repeats.*

| Method | All | 10 or more earlier logins | 1 to 9 | None |
|---|---|---|---|---|
| Checklist | 26 of 34 | 1 of 5 | 17 of 21 | 8 of 8 |
| Network score | 29 of 34 | 1 of 5 | 20 of 21 | 8 of 8 |
| Logistic regression | 20 of 34 | 1 of 5 | 12 of 21 | 7 of 8 |
| Decision tree | 26 to 28 of 34 | 1 of 5 | 17 to 19 of 21 | 8 of 8 |

**The line is not 1% for these victims.** 29 of the 34 had fewer than 10 earlier logins. At the same line, first logins in the practice months gave false alarms on 8.4% (network score), 11.9% (logistic regression) and 32.6% (tree). So the tree's "8 of 8" is bought with many honest first logins.

A theft counts here only if it is above the line. Ties are not shared out, unlike in the other tables, so the tree and the checklist may be counted a little low.

My main method is the worst here. Most of the gap comes from people with 1 to 9 earlier logins, whom it was never trained on. At 5% it caught 27, still the fewest.

## What the results mean

After the exam I took an extra look at the first repeat. It changed no setting. Its code and output are in Appendix 1.

**Why do so many simulated copycats get through?** In the first repeat, 37.8% of them showed nothing new: by chance they drew a network that the victim already used. Almost none of those were caught by any method. On a new network, logistic regression caught 87.1%. So the ceiling comes mostly from the clues, not from the model. The IP address, new for nearly every simulated thief, could give them away, but a quarter of honest logins also have a new one. Freeman et al. (2016, pp. 11-12) also found that the simulated thief who copies the victim's browser and country was the hardest to detect.

**Why does the tree win one test and lose the other?** The tree cuts the rarity of a network into narrow bands (section 6). These seem to suit the networks in my list of attacks. A home network can fall into a band that looks honest. So I think the tree partly learned my simulation, not only "strange for this person".

**Why did logistic regression miss marked thefts?** This is a likely explanation, not a proven one. It gives rare countries and rare networks negative weights (section 5). That helps honest people who always log in from a rare country. But when a country is new, its surprise and its rarity rise together. In the first repeat's model, one more point of country surprise adds 0.95 to the score, and one more point of country rarity takes away 1.13. The two almost cancel. For two people with equally long histories, the one who logs in from a *rarer* new country even gets a slightly lower score, which is the wrong way round. My training thieves are probably the cause, because two of the three kinds only target people from Norway. What is left grows with the length of the history, and here it is short.

The scores fit this. Logistic regression missed nine thefts that the network score caught. All nine people had three earlier logins or fewer. Seven thefts came from a new country and scored 2.27 to 2.76, just under the alarm line of 2.81. In the other two, the person had already used the rare country.

**So is logistic regression the best method?** It won the test I set, and it did best on the simulated thief that no method had trained on. But at 1% false alarms the tree is better on ordinary simulated copycats, and the network score beat logistic regression on copycats of people with 1 to 9 earlier logins and on the marked thefts. I cannot call one method best for everyone.

## Insights for login security

These are my own recommendations, drawn from the results above.

1. **Start with the simple score.** One clue, the surprise of the network, caught 51.1% of simulated copycats and the most marked thefts. A service could use it first, and add a model only if the model does better on its own data.
2. **Treat new people differently.** Do not use this score on a first login. Ask for a second proof when the account is set up. Microsoft also has a learning period of at least five days, in which its check for unfamiliar sign-ins is off for new users (Microsoft, no date). From 1 to 9 earlier logins, the network score beat logistic regression on false alarms, copycats and marked thefts. It was worse on same-country thieves (40.2% against 58.6% with 1 to 4 logins), and the tree caught the most copycats, so test this choice again.
3. **Count people, not only logins.** 1% sounds small. In the first repeat, logistic regression asked 375 of 6,675 honest people (5.6%) at least once in three months.
4. **Ask, do not block.** Most alarms will probably be honest people, because thefts are rare. A made-up example: if 1 login in 10,000 were a copycat, a million logins would hold 100 of them. Logistic regression would catch about 55 and raise about 10,000 false alarms, so about 1 alarm in 180 would be a thief. An alarm should ask for one more proof, such as a code or a passkey.
5. **Protect what happens after login.** At 1% false alarms, a thief who shows nothing new passes almost every time. Changing a password or paying should need its own check.
6. **Try combining methods.** The network score could judge newer people, and logistic regression people with a long history. This is an idea I have not tested.

## Strengths

- The win rule was fixed before the exam, and the exam was opened once.
- All methods judge the same logins with the same allowance, and simple rivals are included.
- One simulated thief was held back, which showed a weakness of the tree that the main test hides.
- The score can be explained: it is a sum of clues times weights (section 7).
- Losses are reported beside the win.

## Limitations

- **Artificial data.** The logins are "plausible, but still totally artificial" (das-group, 2022). They copy one Norwegian service, so other services may differ.
- **A narrow group of people.** The main result is about people with 10 or more logins in the learning months, about 4% of the people with an honest login in the full file. The copycats also mostly target people who log in from Norway.
- **Known flaw.** I found the problem with rare new countries only after the exam. The model still has it, because a repair would need new test months.
- **No test of each clue.** Only the IP clue was left out as a test, so I cannot say which other clues give the gain over the network score.
- **More clues, not only learning.** Logistic regression sees 16 clues and the network score one. I did not test an unlearned sum of the same clues, so I cannot say how much of the lead comes from learning.
- **The same people.** Most people in the exam also gave training logins from earlier months. I did not report the people kept aside separately.
- **Marked thefts left out.** The learning months hold 102 more, and the unused week 4. I did not score them. The learning months are those the methods learned from, so they would not be a later test.
- **My own simulated thieves.** I designed them, and the two models also trained on three of the four kinds. This probably flatters both models against the network score, which does not train.
- **No marked thefts in the exam months.** The exam says nothing direct about them. The 34 from the practice months are few, already seen, and point against my main method.
- **The alarm line used the exam's own honest logins.** This makes the comparison equal. A live service must set its line in advance, so its false alarms would not be exactly 1%.
- **Shared honest logins.** The five repeats are not five separate exams. "Five out of five" is weaker evidence than it sounds.
- **Shared ties help the tree.** It gives many logins the same score. In the first repeat, about 2.9 of its 56.9 points came from sharing the tie at its line. Without them it caught 54.0%, level with logistic regression (54.2%), but it then also raised fewer than 1% false alarms. A real service cannot use part of a tie, except by chance.

## What I would do next

- **Fix the weakness with rare countries.** I would train with newer people included, and test clues that do not let rarity cancel surprise. I would also try two clues multiplied together, so that logistic regression can learn "new *and* rare".
- **Test the combination** of network score and logistic regression.
- **Measure protection by group:** which people's thieves are caught, not only who gets false alarms.
- **Set the alarm line on earlier months**, then measure the false alarms later.
- **Find data with more confirmed thefts**, from real accounts if possible.

All of these need new test months, because I have now seen these.
