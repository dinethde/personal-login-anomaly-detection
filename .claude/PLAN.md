# CW1 version 2: the plan

**Goal:** spot a stolen account by asking, "Is this login strange for this person?"
**Due:** 6 January 2027, 1:00pm IST. **Code stops:** 2 January. **Backup:** version 1, on branch `dev`.

**One rule:** a step starts only when the step before it is finished and you say go. Starting `/run-plan` is your go for steps 4 to 7.

| Step | When | Finished when | Status |
|---|---|---|---|
| 1. Research | 30 Dec | All eight tasks pass their check | ✅ Done |
| 2. Lock decisions | 30 Dec | You have filled in every "Your choice" | ✅ Done |
| 3. Plan the build | 30 Dec | You approve the rules in section 3 and the task cards | ✅ Done |
| 4. Clean and build | 31 Dec to 1 Jan | The notebook runs from top to bottom | ✅ Done |
| 5. Test | 1 to 2 Jan | The exam is opened once and the results are saved | ✅ Done |
| 6. Write | 2 to 4 Jan | Parts A to E are in the notebook | ✅ Done |
| 7. Score, fix and hand in | 4 to 6 Jan | Scored on both rubrics, fixed and submitted | ⏸ Waiting for you: 7.6 to 7.8 |

## 1. Research
Eight small tasks. Each has one question, one note and one check by a different agent. No building and no training.

| Task | Question | Decision |
|---|---|---|
| [R1](tasks/R1.md) | Which methods have others used to spot stolen logins, and how well did they really do? | 5 and 6 |
| [R2](tasks/R2.md) | Which clues tell a stolen login from an honest one best? | 4 |
| [R3](tasks/R3.md) | How many earlier logins do we need before we can say we know someone's habits? | 3 |
| [R4](tasks/R4.md) | How do others make pretend attacks that are fair and believable? | 1 |
| [R5](tasks/R5.md) | Which months can be the exam, and what is a fair pass mark? | 7 and 8 |
| [R6](tasks/R6.md) | Which of our possible methods count as techniques taught in this module? | 5 and 6 |
| [R7](tasks/R7.md) | Is the Norway login file still the best free dataset for our question? | 2 |
| [R8](tasks/R8.md) | Which parts of version 1 can we safely reuse? | 9 |

The status of each task is at the top of its card.

**Result:** `research/answers.md`, one page for you.

## 2. Lock decisions
I explain each choice in plain words. **You decide.** The suggestions below were updated after the research.

| # | Decision | My suggestion for now | Your choice |
|---|---|---|---|
| 1 | Which thief matters most? | The copycat: your password, country and kind of device, with the network drawn by chance. Show the easy and same-country thieves beside it | Accepted, 30 Dec |
| 2 | Which dataset? | The Norway logins we already have | Accepted, 30 Dec |
| 3 | Whose habits do we learn? | People with 10 or more earlier logins, trained by the rule in 3.2. Groups 0, 1 to 4 and 5 to 9 are scored separately | Accepted, 30 Dec |
| 4 | Which clues? | Country, network, browser, system, device. Try "exact IP address new" as an extra | Accepted, 30 Dec |
| 5 | Which methods? | Points checklist as the baseline, logistic regression as the main one, one decision tree as the rival | Accepted, 30 Dec |
| 6 | Keep the autoencoder? | Only as a comparison, and the first thing to drop | Accepted, 30 Dec |
| 7 | Which months are the exam? | December to February, opened once, with pretend thieves. They hold no marked real thefts | Accepted, 30 Dec |
| 8 | What counts as success? | At 1% false alarms, catch more copycats than the graded network score, in every repeat. Also show 5% | Accepted, 30 Dec |
| 9 | What do we reuse from version 1? | Cleaning, clues, pretend thieves and scoring, after the fixes in R8 | Accepted, 30 Dec |

## Tasks for steps 3 to 7
**The cards wait for your approval (3.5).** Each task from 4.1 on has its own card: click its number.
The status is at the top of each card: ⬜ to do · 🔄 in progress · 🔍 waiting for its check · ✅ done · ❌ needs fixing · 🚫 dropped · ⏸ waiting for you. Rubric codes (N2, P1 and so on) are in `RUBRIC.md`.

**When is a task finished?** When its "How to check" steps were done and the result is written in the card. If a check fails, the card gets ❌ and the next task waits.

**Who does the work:** one agent for steps 3 to 5. Several agents only to write (step 6) and to score (step 7). See `rules/agents.md`.

## 3. Plan the build
| Task | What to do | Finished when | Status |
|---|---|---|---|
| 3.1 | Settle what could change the plan: your FYP, and logistic regression as the main technique | **Settled by you, 30 Dec:** the FYP differs in topic and technique, and logistic regression is the main technique. Do not ask again | ✅ |
| 3.2 | Fix the training rule. The first 10 logins are history only. Then *up to* 10 per person, picked at random from all later logins in the learning months, are used for training | **Agreed by you, 30 Dec** | ✅ |
| 3.3 | Fix the exact clues. For each of the five: is it new for this person, how unusual is it for them, and how rare is it for everyone? The last one closes the gap in version 1's network score | **Approved by you, 30 Dec** | ✅ |
| 3.4 | Fix the exam rules, before any result is seen: the network rival, 1% and 5% false alarms, five repeats, the win rule | **Approved by you, 30 Dec** | ✅ |
| 3.5 | Approve the task cards | **Approved by you, 30 Dec** | ✅ |

### The exact clues (3.3, approved 30 Dec)
Three clues for each of the five values: country, network, browser, system, device type.

| Clue | Question | Formula |
|---|---|---|
| new | Has this person never used it? | 1 if c = 0, otherwise 0 |
| surprise | How unusual is it for this person? | -ln((c + 2P) / (N + 2)) |
| rare | How unusual is it for everyone? | -ln(P) |

N is the number of the person's earlier logins, c is how many of them had this value, and P is its share among everyone else.
"Is this exact IP address new?" is tried as an extra, and kept only if it catches more copycats on the people kept aside.

### The exam rules (3.4, approved 30 Dec)
- **Main group:** people with 10 or more logins in the learning months. Newer people are shown separately.
- **Settings** are chosen on 20% of the main people, who never train a model, using the learning months only.
- **The rival** is the better of two network scores on those same people: version 1's, and the new "surprise" clue.
- **The measure:** the share of copycats caught when exactly 1% of honest logins raise an alarm. 5% is a second view. Ties are shared out.
- **Five repeats,** each with new thieves and new training.
- **The win rule:** logistic regression wins only if it catches more copycats than the rival at 1% in **all five** repeats. Anything else is a tie or a loss.
- **Luck:** the repeats share the same honest logins, so one repeat is also redrawn 500 times by person, to show a range. It is not part of the win rule.

### What was already seen (must be told in Part D)
On 30 December a trial was built too early, and then deleted. These rules were written before it ran. It used the learning months only, and no method was scored on
the practice or exam months. On the people kept aside, copycats caught at 1% were: decision tree about 59%, logistic regression about 47%, network score about 42%, checklist 0%.
These are not results. They do warn us that **the tree may beat our main method**. About 31% of the pretend copycats showed nothing new.

### The order of work
| Day | Tasks | Your part |
|---|---|---|
| 31 Dec | 4.1 to 4.7 | Look at the cleaned data and the pretend thieves |
| 1 Jan | 4.8 to 4.12, 5.1, 5.2 | Learn to explain the weights and the tree |
| 2 Jan | 5.3 to 5.9 | Say "open the exam", then choose the version |
| 2 to 4 Jan | 6.1 to 6.7 | Read each part, and put it in your own words |
| 4 to 6 Jan | 7.1 to 7.8 | Agree to the fixes, practise the demo, hand in |

## 4. Clean and build
| Task | What to do | Finished when | Rubric |
|---|---|---|---|
| [4.1](tasks/4.1.md) | Set up: a branch from `dev-v2`, and Python with the listed packages (ask before installing) | An empty notebook runs | N1 |
| [4.2](tasks/4.2.md) | Draw a new sample from the raw file, up to the end of February 2021. Choose people by the learning months only. Count how many training logins the rule in 3.2 leaves | The sample is saved and its counts are checked | N2, C4 |
| [4.3](tasks/4.3.md) | Clean **in the notebook's code, never by hand**: only useful columns, version numbers off names, empty device to "unknown", "NA" kept as Namibia, repeated attack rows removed. Check the 28 names that still hold a digit | One raw row is shown before and after | N2, C3 |
| [4.4](tasks/4.4.md) | Split by date: learn (Feb to Aug), one-week gap, practise (8 Sep to 30 Nov), exam (Dec to Feb, locked) | Checks stop the notebook if the dates mix | N2 |
| [4.5](tasks/4.5.md) | Make the history and clues from earlier logins only. Take a person's own logins out of the "everyone" table | A slow recount of 200 logins matches | N2 |
| [4.6](tasks/4.6.md) | Build the pretend thieves: easy, same country, copycat, and the held-back home-network copycat. Victims follow the same 10-login rule | Compared with honest logins, no give-aways are found | N4, F4 |
| [4.7](tasks/4.7.md) | Build the two simple rivals: the network score and the points checklist | Both give a score to every login | N4 |
| [4.8](tasks/4.8.md) | Train logistic regression. Choose its settings on people kept aside from the learning months | The weights are shown and explained | N4 |
| [4.9](tasks/4.9.md) | Train one decision tree: CART with Gini, classes balanced, small enough to read. Same clues and logins as 4.8, trained apart. See `research/notes/tree-and-regression.md` | The tree is drawn and explained | N4 |
| [4.10](tasks/4.10.md) | Only if there is time: the autoencoder, as a comparison. First thing to drop | **Dropped by you, 30 Dec** | N4 |
| [4.11](tasks/4.11.md) | Follow one login from raw row to decision, and add labelled charts | Each chart has one line on what it shows | N5 |
| [4.12](tasks/4.12.md) | Tidy the code and run the whole notebook from a clean start | It runs from top to bottom with no errors | N1, N3 |

## 5. Test
| Task | What to do | Finished when | Rubric |
|---|---|---|---|
| [5.1](tasks/5.1.md) | Test the parts on tiny made-up examples with answers worked out by hand: cleaning, history, clues, thieves, scoring | A table shows expected against actual | P1 |
| [5.2](tasks/5.2.md) | Practise the whole exam on September to November. Say that version 1 already saw these months | It runs, and faults are fixed | P1 |
| [5.3](tasks/5.3.md) | **Score the code and output** on both rubrics before the exam and the code stop | Important faults are fixed | N1 to N5 |
| [5.4](tasks/5.4.md) | Lock everything: code, settings, exam rules | Saved in git with the date | P1 |
| [5.5](tasks/5.5.md) | Open the exam **once**, with five repeats | Results are saved, good or bad | P2 |
| [5.6](tasks/5.6.md) | Break the results down: each thief, 0, 1 to 4, 5 to 9 and 10+ earlier logins, and false alarms by device type and country | Every table is saved | P2, E1 |
| [5.7](tasks/5.7.md) | Count the marked real thefts of September to November apart, labelled "already seen" | Shown as "x of 34" | P2, F4 |
| [5.8](tasks/5.8.md) | Measure run time and file sizes | Taken from the final run | E2 |
| [5.9](tasks/5.9.md) | **2 January:** decide between version 2 and version 1 | **Version 2,** by your rule of 30 Dec: use it if all its checks pass. They did. Code changes stopped on 30 Dec | |

## 6. Write
Short, plain English. Every number comes from the final run or from a source we opened.

| Task | What to write | Finished when | Marks |
|---|---|---|---|
| [6.1](tasks/6.1.md) | Part C: diagram, input, preprocessing, and an explanation beside the code | C1 to C6 are met | 5 + 8, and supports the 35 |
| [6.2](tasks/6.2.md) | Part D: tests, results, what they mean for login security, strengths and limits | P1 to P4 are met | 20 |
| [6.3](tasks/6.3.md) | Part A: 500 to 1,000 words on AI for login security and fraud. Name all three Part B techniques | A1 to A7 are met | 10 |
| [6.4](tasks/6.4.md) | Part B: logistic regression, decision tree, autoencoder, 200 to 400 words each. The checklist is not one of the three | B1 to B8 are met | 12 |
| [6.5](tasks/6.5.md) | Part E: fairness with measured numbers, access, ethics, computing cost | E1 and E2 are met | 10 |
| [6.6](tasks/6.6.md) | References and the LLM statement. Complete the shortened author lists | F5 and A5 are met | in A |
| [6.7](tasks/6.7.md) | Put it all in one notebook with the data inside, and run it from a clean start | One file, no errors | N1 |

## 7. Score, fix and hand in
**Rubric 1** is the marks table in the brief (p.4, 100 marks). **Rubric 2** is the grade bands (p.5, from fail to 80-100). `RUBRIC.md` holds both as checks.
These scores are our own estimate, not the real mark. Version 1 got 78.5 and 85 from two such markers.

**Scores of version 2, 30 December 2026** (four different markers; the video and demo are not scored)

| Part | Marks | Before: marker 1 | Before: marker 2 | After: marker 3 | After: marker 4 |
|---|---|---|---|---|---|
| A | 10 | 8 | 8 | 8 | 8 |
| B | 12 | 9 | 9 | 10.5 | 9 |
| C | 48 | 38 | 37 | 39 | 39 |
| D | 20 | 15.5 | 16 | 17 | 16 |
| E | 10 | 8 | 7.5 | 9 | 8.5 |
| **Total** | **100** | **78.5** | **77.5** | **83.5** | **80.5** |
| Band | | 70-79 | 70-79 | 80-100, lower end | 80-100, lower end |

A few points of the rise may only be a difference between markers. After the second round the last text faults were corrected, without a new score.

| Task | What to do | Finished when |
|---|---|---|
| [7.1](tasks/7.1.md) | **Rubric 1:** two separate markers score the notebook, part by part. They do not see each other's marks or version 1's | Each lost mark has a reason and a fix |
| [7.2](tasks/7.2.md) | **Rubric 2:** the same markers choose a grade band, with evidence for each line of it | A band, and what blocks the next one |
| [7.3](tasks/7.3.md) | Check every number and citation against the output and the sources | F1 to F5 pass |
| [7.4](tasks/7.4.md) | Fix the text faults, those worth most marks first. A code fault after 2 January is stated as a limit | You agree to the list of fixes |
| [7.5](tasks/7.5.md) | Score once more, with fresh markers | Both scores are written here |
| [7.6](tasks/7.6.md) | Prepare the presentation video and the demo. You practise explaining every part in your own words | You can answer the likely questions |
| [7.7](tasks/7.7.md) | Name the file `Cw1_StudentNumber_FullName.ipynb`, and run it once more from a clean start | It runs without changes |
| [7.8](tasks/7.8.md) | **You** submit it on Blackboard. Aim for 5 January; the limit is 6 January, 1:00pm IST | You have the receipt |
