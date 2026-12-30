# CW1 version 3: the plan

**Goal:** catch three kinds of thief, also when the victim is a new user, while at most 1% of honest logins are stopped.
**The idea:** thieves differ, so one model is not enough. Three specialists each do one job, and there is an alarm if any of them is very sure.
**Due:** 6 January 2027, 1:00pm IST. **Backup:** version 2, on `dev-v2`, is finished and can be handed in as it is.

One login → clues → three specialists → the highest of their scores → allow, or ask for a second proof

**One rule:** a step starts only when the step before it is finished and you say go.

| Step | Finished when | Status |
|---|---|---|
| 1. Research | All eight cards pass their check | ✅ 30 December 2026 |
| 2. Lock decisions | You have filled in every "Your choice" | ✅ 30 December 2026 |
| 3. Plan the build | The rules in section 3 are final and you approve the cards | ✅ 30 December 2026 |
| 4. Clean and build | The seven parts run one after another | ✅ 30 December 2026 |
| 5. Test | The final test is opened once and the results are saved | ✅ 30 December 2026 |
| 6. Write | Parts A to E are in the notebook, and it runs from top to bottom | ✅ 30 December 2026 |
| 7. Score, fix and hand in | Scored on both rubrics, fixed and submitted | ⬜ |

Status signs: ⬜ to do · 🔄 in progress · ✅ done and checked · ❌ needs fixing · 🚫 dropped · ⏸ waiting for you.
The status of each task is at the top of its card. What we already know is in `research/starting-point.md`.

## 1. Research
Each card has one question. No building and no training. Everything useful is stored in the repo, **in depth**, so that nobody has to open a source twice:

| What | Where |
|---|---|
| **Each source we read:** a summary, what it says with pages, how far to trust it, what we learn | `research/sources/`, one file for each source, with a list |
| **Each question:** what the sources say together, and what that means for version 3 | `research/notes/`, one note for each card |
| **Your summary** | `research/answers.md`, one page |

| Task | Question | Helps decision |
|---|---|---|
| [R1](tasks/R1.md) | How do others join several detectors into one, when real thefts are few? | 6 |
| [R2](tasks/R2.md) | What finds far-away thieves best: a rule, k-means or an autoencoder? | 3 |
| [R3](tasks/R3.md) | How can earlier thefts on a network be counted fairly? | 4 |
| [R4](tasks/R4.md) | What finds careful thieves best: regression, one tree or many trees? | 5 |
| [R5](tasks/R5.md) | How should a login be scored when we hardly know the person? | 7 |
| [R6](tasks/R6.md) | Which kinds of simulated thief are believable, and which should stay hidden? | 8 |
| [R7](tasks/R7.md) | What can still be a fair final test? | 2 and 9 |
| [R8](tasks/R8.md) | What can be reused from version 2 and the pattern search? | 1 |

**How it runs, to be fast:** four agents at the same time, then a review. Nobody checks their own work.

| Agent | 1. Researches and writes | 2. Then reviews |
|---|---|---|
| A | R1 and R5 | R2 and R3 |
| B | R2 and R3 | R4 and R6 |
| C | R4 and R6 | R7 and R8 |
| D | R7 and R8 | R1 and R5 |

1. **Research and write:** each agent reads its sources and writes the source files and notes right away.
2. **Review:** when all four are finished, each opens the sources of another agent again, compares them with the text, corrects clear slips, and writes what it found in `research/checks/`.
3. **Put together:** the main session settles what is left, fills in the source list and the cards, and writes `research/answers.md`. Then it stops for your decisions.

**Finished when** every source has its own file, every card has its note, and `research/answers.md` gives you a suggestion for each decision.

## 2. Lock decisions
**You decide.** The suggestions were updated after the research. The reasons are in [`research/answers.md`](../research/answers.md).

| # | Decision | My suggestion after the research | Your choice |
|---|---|---|---|
| 1 | Is version 3 for the 6 January hand-in, or for later? | Yes, but build the smallest version first (end of section 3). Code stops on the evening of 2 January. If it does not run by then, hand in version 2 | **Build everything, without a stop day for code** (30 Dec) |
| 2 | Which data? | The Norway logins, all people, February 2020 to February 2021. No second dataset: we found none that fits | **The Norway logins** (30 Dec) |
| 3 | Far-away thief: which techniques compete? | A ranked rule, "rare country and rare network", is the one to beat. K-means and an autoencoder challenge it with the same clues | **K-means, compared with the simple rule. No autoencoder** (30 Dec) |
| 4 | Risky network: which counts compete? | The plain share of earlier thefts, and one pulled towards the average for small networks. Both wait 7 days, and old thefts fade | **Use the network count, as suggested: try both shares and keep the better one** (30 Dec) |
| 5 | Careful thief: which techniques compete? | Logistic regression, one tree, many trees (gradient boosting), and a simple rule. At a tie the simpler one wins | **Logistic regression against gradient boosting. At a tie, regression. One tree is the backup if boosting is too hard to explain** (30 Dec) |
| 6 | How are the scores joined? | "Alarm if any specialist is very sure", with the 1% divided among them, compared with a sum of the high scores and a small logistic regression. The best single specialist is always shown | **"Alarm if any is very sure", sharing the 1%** (30 Dec) |
| 7 | How are new users scored? | Rely on what is normal for everyone, and more on the person with each login. The third specialist is silent at a first login. The 1% counts all honest logins, with a ceiling for new people | **As suggested. New people are also in the training data. The ceiling is chosen later, on numbers from earlier months** (30 Dec) |
| 8 | Which simulated thieves? | Far-away, same country, copycat. Hidden from all training: home network, and slow and patient. "Same device" is dropped: in our data it equals the copycat | **As suggested, whatever is best: train on three kinds, keep two hidden** (30 Dec) |
| 9 | What is the final test? | Two tests with two names. "Real thefts": month by month. "Simulated thieves": December to February, opened once | **Test on both: real thefts and simulated thieves. The real thefts are not labelled "seen". February stays closed for the improved model** (30 Dec) |
| 10 | What counts as success? | At a true 1% of all honest logins: at least as many real thefts as version 2's best at the same limit, and clearly more of the new simulated thieves. No "proven better" on real thefts | **Agreed** (30 Dec) |

## 3. Plan the build
These are drafts. They become final after step 2, before any result is seen.

### The three specialists
Each job is a competition. The winner is chosen on earlier months only.

| Job | What gives the thief away | Who competes |
|---|---|---|
| Far-away thief | Rare country and rare network, for everyone | K-means and the simple rule |
| Risky network | Confirmed thefts there before this login | The plain share of earlier thefts, and one that trusts small networks less |
| Careful thief | Small changes from this person's own habits | Logistic regression and gradient boosting |

**Why these:** k-means is taught in the module (Week 7), so it is built and shown even if the simple rule wins. Boosting is an extra and needs its reason in Part B.
**Part B compares:** k-means, logistic regression and gradient boosting.

### People with few earlier logins
- **Training:** each person's first logins are used too, and simulated thieves also attack new people.
- **Clues:** trust in the person's own history = earlier logins ÷ (earlier logins + m). The rest is what is normal for everyone. m is chosen on earlier months.
- **The number of earlier logins is a clue.**
- **First login:** the careful specialist is silent. K-means and the network do the work.
- **First weeks of the file:** only used to build history, because everybody looks new there.

### What we train on and what we test on

| Kind | Train | Test |
|---|---|---|
| Simulated: far-away, same country, copycat | Yes, the same number of each | Yes |
| Simulated: home network, slow and patient | **No** | Yes |
| Real thefts | Only earlier ones, and only for the network count | Yes, later ones |

- **Balance:** victims with 0, 1 to 9 and 10 or more earlier logins are all in the training. Honest logins are weighted, so that they do not drown out the thieves.
- Version 2 already scored a home-network thief. Only slow and patient is new.

### Which months test which model

| Months | Used for |
|---|---|
| December and January | Final test of the first model, simulated thieves (card 5.2) |
| February | Opened once, for the first and the improved model together, simulated thieves (card 7.2) |
| Marked thefts, month by month | Both models. There are none from December on, so February cannot show more real thefts |

Version 2 already used December to February. Part D says so.

### Rules that do not change
- **A clue uses only what was known before that login.** A theft counts for its network only after it could have been confirmed.
- **Marks are never a clue** for the first and third specialist.
- **One shared limit.** Everything together may stop at most 1% of honest logins, not 1% for each specialist.
- **The three scores get one shared scale,** made from earlier honest logins, before they are joined.
- **Each part must earn its place.** Take one away; if nothing gets worse, it is dropped.
- **Same terms for all:** version 2's methods get the same people, months, thieves and limit.
- **Always shown apart:** each kind of thief; 0, 1 to 9 and 10 or more earlier logins; the main theft country and all others. Marked and simulated thieves are never added together.
- **Few thefts:** write "x of y" beside every share.

### The automatic run
The owner starts it with their own message. That message approves the cards and the answers below, so the run does not stop for them.

| Card | Question | Answer |
|---|---|---|
| 4.1 | Install packages? | Yes, only those in `requirements.txt`, in `.venv` inside this repo |
| 4.1 | How much data in the notebook? | The largest sample that still runs well in one notebook. Write down the choices and why |
| 4.7 | The ceiling for new people | At most 3% false alarms for people with 0 to 9 earlier logins. This number is our choice, not from a paper |
| 5.1 | Drop a specialist? | Yes, if the practice months get no worse without it |
| 5.2, 7.2 | Open the final test, and later February? | Yes, after every earlier check passed and the settings are committed |
| 5.2, 7.2 | Which model is handed in? | The one that meets decision 10. If none does, ask the owner |
| 6.1, 7.1, 7.2 | Agents? | One writer, two markers, one model reviewer, two new markers. Never more than four at a time |
| 7.1 | Which ideas and faults? | The best two ideas with good evidence, and every clear text fault |

**It still stops for:** a check that failed three times, a change to a decision, anything else to install or download, changes outside this repo, and a login page or CAPTCHA.
**Only the owner can do:** put the report in their own words, answer the ten questions, give their name and number, and upload the file. Do every other card first, then list these.

**Saving tokens, without skipping a check**
- Read the card and the files it names, not the whole of `research/`.
- Print counts and short tables. Long output goes into a file. Long jobs run through the watcher.
- Do not read a file again that did not change. Do not repeat a finished card: the cards are the memory.

### Rules for every card
- **One card, one goal, one result.** The files it makes are named at the top. Do only that card.
- **Look up, never remember.** Numbers come from saved tables, facts from the files named under "Use". If the card does not say, stop and ask the owner.
- **Fixed seeds.** Settings are chosen on earlier months, from short lists written down first.
- **Write the result of every check in the card,** with the date and the real output, also when it failed.

## 4. Clean and build

| Task | What it gives | Rubric |
|---|---|---|
| [4.1](tasks/4.1.md) | The data: clean and split by date | N1, N2, C3, C4 |
| [4.2](tasks/4.2.md) | The clues, from earlier logins only | N2 |
| [4.3](tasks/4.3.md) | The simulated thieves | N4, F4 |
| [4.4](tasks/4.4.md) | Specialist 1: the far-away thief | N4 |
| [4.5](tasks/4.5.md) | Specialist 2: the risky network | N4 |
| [4.6](tasks/4.6.md) | Specialist 3: the careful thief | N4 |
| [4.7](tasks/4.7.md) | The three joined into one decision | N4, N5 |

## 5. Test

| Task | What it gives | Rubric |
|---|---|---|
| [5.1](tasks/5.1.md) | The practice test, against version 2 | P1, P2 |
| [5.2](tasks/5.2.md) | The final test on December and January, opened **once**, and your choice of version | P2, E1, E2 |

## 6. Write

| Task | What it gives | Rubric |
|---|---|---|
| [6.1](tasks/6.1.md) | The report: Parts A to E, in short, plain English | A, B, C, D, E, F |
| [6.2](tasks/6.2.md) | The notebook that runs from top to bottom | N1, N3, N5, W |

## 7. Score, fix and hand in

| Task | What it gives |
|---|---|
| [7.1](tasks/7.1.md) | Our own marks, a review of the model with ideas to improve it, and the faults fixed |
| [7.2](tasks/7.2.md) | The improved model, tested beside the first one on February |
| [7.3](tasks/7.3.md) | The demo, and the file handed in by **you** |
