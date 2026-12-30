# Part C: Implementation

My question is: **can three small specialists, each for one kind of thief, find more stolen accounts than one score, without stopping more honest people?**

My main technique is **logistic regression**. K-means, also taught in the module, was built and tested as a competitor. The domain and technique differ from those of my final year project.

## (a) System diagram

![Figure 1. How the parts work together](diagram.png)

*Figure 1. How the parts work together. The box numbers are steps, not the notebook sections of Table C4.*

**Prepare.** The packed sample is loaded (1), cleaned (2) and split by date (3). Each login becomes ten numbers, called clues (4).

**Learn.** Simulated thieves take the place of real honest logins (5). For each specialist, two methods compete on the same logins, and the simpler one is kept unless the other is clearly better (6). The contests of specialists 1 and 3 were decided on the practice months. The three winners are the specialists (7). A later month, which trained nothing, puts their scores on one scale and sets the alarm line (8).

**Judge.** A new login is cleaned and turned into the same clues (9), and gets three scores (10). Thefts that were confirmed feed the risky-network specialist after 7 days. The highest counts (11). Above the line, the service should ask for a second proof, such as a code on the phone. Otherwise the person gets in (12). The prototype makes this decision and gives a reason in words. It does not send a code. The results are collected in (13).

## (b) Input data and preprocessing

### Where the data comes from

The input is a table of login events with a time: a public data set from the sign-in service of a Norwegian telecom company, February 2020 to February 2021 (Wiefling et al., 2022, pp. 6-7; das-group, 2022).

The values are **artificial**. The authors rebuilt them from 31.3 million real login attempts. Counts and relations between values were kept, but countries, networks and addresses were given out at random (Wiefling et al., 2022, p. 32). So "is this network new for this person?" still makes sense, but "Romania" is only a label, and a good result here does not prove that the system works on a live website.

### The format and the sample

*Table C1. One row is one login. These are its columns.*

| Column | Format | Use |
|---|---|---|
| time | date and time | order of logins, split |
| user | whole number | links one person's logins |
| ip | a number in place of the address | "same address or not" |
| country | two-letter code | clue |
| network | number of the internet provider or organisation (ASN) | clue, treated as a name |
| browser, system | text with a version | clues |
| device | mobile, desktop, tablet and so on | clue |
| successful, attack_ip, theft | 0 or 1 | choosing rows and scoring, never a clue. Marked thefts also feed the risky-network specialist, 7 days later |
| group | text | how the row was sampled |

The full file has 31,269,264 rows. The notebook carries a sample as text inside its first code cell, so no download is needed. The months used for building and practice alone hold **362,530 rows, far more than the 1,000 data points required**. The sample has two tables:

- **Logins.** All successful logins of 100,000 people, drawn at random with the same chance for everybody. 83,865 of them logged in before December, and the others came later. I sampled people and not rows, because a history with holes would make normal logins look new. All other accounts marked as stolen were added, but only to count how many thefts are caught. Random failed logins from known attack addresses were added as raw material for simulated thieves.
- **Daily counts.** From the whole file: how many successful logins each country, network, browser, system and device had on each day. So "how rare is this?" is measured on everybody, not only on the sample.

The whole file marks only **141 logins as thefts**. The paper counts 87 (p. 7), and I found no explanation for the difference. One of the 141 was a failed login, so 140 can be used.

### Preprocessing

All of it is done by code. Nothing was corrected by hand, and no row was removed.

*Table C2. Preprocessing steps, in order.*

| Step | What the code does | Why |
|---|---|---|
| 1. Read | Keeps the text "NA" as it is | It is the code for Namibia, not a missing value |
| 2. Shorten names | `Opera Mobile 52.1.2254` becomes `Opera Mobile` | An update should not look like a new browser. 1,120 browser names become 60 |
| 3. Fill gaps | An empty device (16 rows) becomes "unknown" | Every login needs a value |
| 4. Mark honest logins | Successful, not from a known attack address, not marked as a theft | Only for training and scoring |
| 5. Split by date | See Table C3 | A service learns from the past and judges the future |
| 6. Make clues | Ten numbers for each login | A model needs numbers, not names |
| 7. One scale for regression | Subtracts the average and divides by the spread of the training logins | Weights can be compared, and nothing leaks from later months |

*Table C3. The split by date, for the first practice test and the final test. The last test, February 2021, moves everything on: learning ends on 24 December, and the line comes from January.*

| Period | For the test that starts on 1 September | For the final test | Used for |
|---|---|---|---|
| History | February | February | knowing habits |
| Learn | 1 March to 24 July 2020 | 1 March to 24 October 2020 | training |
| Limit | 1 to 24 August | 1 to 23 November | scale and alarm line |
| Test | from 1 September | 1 December 2020 to 31 January 2021 | judging |

Seven days are left out before the limit month and before the test, because a service needs time to confirm a theft. The seven days are my assumption. In the practice test the system is trained again for September, October and November, as a real service would do.

**What had been seen before.** My earlier versions had used September to November, and all marked thefts were known when this version was planned. Version 2 had also opened December to February once, with other simulated thieves. So only the hidden simulated thief "slow and patient" is fully new.

## (c) The prototype

*Table C4. What each notebook section does.*

| Section | Content |
|---|---|
| 1 | Load, clean and split the data |
| 2 | Turn logins into clues |
| 3 | Build the simulated thieves, and look for give-aways |
| 4 | Specialist 1, far-away thief: simple rule against k-means |
| 5 | Specialist 2, risky network: two ways to count earlier thefts |
| 6 | Specialist 3, careful thief: logistic regression against gradient boosting |
| 7 | Join the three, and follow one login from raw row to decision |
| 8 | Practice months, all hand-made tests |
| 9 | The final test, December and January |
| 10 | Two ideas to improve the system, and the last test, February |

### The clues

Two clues ask how **rare** the country and the network are for everybody else: $-\ln P$, where $P$ is the share of all earlier logins with this value. Five clues ask how much country, network, browser, system and device **surprise** for this person. They blend the person's own share with everybody's:

$$\text{surprise} = -\ln\left(\frac{N}{N+m}\cdot\frac{c}{N} + \frac{m}{N+m}\cdot P\right)$$

$N$ is the number of the person's earlier logins and $c$ how many of them had this value. With no history only $P$ counts. With every login the person's own past weighs more. This is a known way to handle small groups (Micci-Barreca, 2001). The other three clues are: a new address, a new address for someone who rarely changes it, and the length of the history.

*Table C5. A made-up example: 18 earlier logins, all on network A (m = 0.5).*

| Login from | Share among others, P | Rare | Surprise |
|---|---|---|---|
| Network A, the usual one | 0.40 | $-\ln 0.40 = 0.92$ | $-\ln(18.2/18.5) = 0.02$ |
| Network B, never used | 0.10 | $-\ln 0.10 = 2.30$ | $-\ln(0.05/18.5) = 5.91$ |

Network B is common, but very surprising for this person. **A clue only uses earlier logins**, and no clue uses a mark of theft.

### The simulated thieves

With 141 marked thefts there is too little to train on. So I simulate thieves, as Freeman et al. (2016) and Wiefling et al. (2022, p. 9) also did. The kinds below are my own versions.

*Table C6. The five simulated thieves.*

| Simulated thief | Copies | Trained on? |
|---|---|---|
| Far-away | nothing | yes |
| Same country | the country | yes |
| Copycat | also the victim's browser, system and device | yes |
| Home network | the same, and hides on an ordinary home network that is new for the victim | **no, hidden** |
| Slow and patient | logs in at least three times over one to two weeks | **no, hidden** |

Each takes the place of a real login: same person, same moment. So the hour and the history give nothing away. I checked this with a small model that tries to tell them apart by such things. It scored 0.490 to 0.503, where 0.5 is guessing. The slow thief failed this test twice and was rebuilt before it passed.

### The three specialists, and why each method was chosen

The rule for each contest was fixed before looking at its result.

*Table C7. The three contests. Specialists 1 and 3: September to November 2020, at 1% of honest logins stopped. Specialist 2: March to August, at 0.3%.*

| Specialist | Question | Competitors | Result | Kept |
|---|---|---|---|---|
| 1. Far-away | Are country and network rare for everybody? | Simple rule (adds the two rare clues) against **k-means** | Marked thefts: 27 of 38 against 5 of 38. Simulated far-away: 37.8% against 27.0% | Simple rule |
| 2. Risky network | Were there confirmed thefts on this network? | Plain share against a share pulled towards the average | March to August: 52 of 80 for both, so the simpler one | Plain share |
| 3. Careful | Which mix of small changes is suspicious? | **Logistic regression** against **gradient boosting** | Marked thefts: 23 of 38 against 18 of 38. Simulated, average: 44.6% against 41.9% | Logistic regression |

**Why k-means lost.** It measures the distance to the nearest group of logins. But "far from a group" is not the same as "rare": when a login gets rarer step by step, the k-means score falls in 23 of 99 steps, because the login comes near another group. The simple rule never falls.

### Logistic regression in depth

Logistic regression turns the ten clues into one score:

$$\text{score} = b + w_1 x_1 + w_2 x_2 + \dots + w_{10} x_{10}$$

Here $x$ is a clue on one scale, $w$ its weight, and $b$ a fixed number. Training looks for the weights that best separate honest logins from simulated thieves. It punishes confident wrong answers most, and it adds a penalty on large weights. The setting $\alpha$ says how strong that penalty is.

- **Training data:** 77,200 honest logins and 24,000 simulated thieves, 8,000 of each training kind. Honest logins are weighted, so that both sides count the same.
- **Setting:** $\alpha$ = 1000, 100, 10 and 1 were tried on people kept aside, who never train a model. 100 was best (38.2% of simulated thieves on average), but 10 and 1 were within half a point. So the exact value hardly matters.
- **Silent at a first login,** because there are no habits yet.
- **Boosting looked better first.** On the people kept aside, in the learning months, it led by 57.6% to 38.2%. In the later practice months it lost. So it had probably learned details of those months that did not last. Another likely reason: the simulated thieves of those months, for training and for choosing, use the same few networks. This is why the final choice was made on later months.
- **What the weights say.** An unusual country, an unusual network and a new address push towards "thief". The weight of a *rare* country is negative (-1.73). This helps people who always log in from a small country. But when a country is new for the person, its surprise and its rarity rise together. By my calculation, one more point of rarity then adds about 0.70 and takes away about 0.87. So a rarer new country even lowers the score a little. That is a weakness of adding clues up. The far-away specialist covers part of it.

### Joining the three

The three scores mean different things. So each is turned into one shared scale: which share of honest logins of the limit month had a lower score? So 0.99 means: stranger than 99 of 100 honest logins. Then the **highest** of the three counts, and one line lets at most 1% of all honest logins of that month above it. An average would let two specialists who see nothing cancel the one who does.

Output for each login: three scores, a decision, and a reason in words. Section 7 shows this for a marked theft (stopped, "earlier thefts on this network"), a simulated copycat that only regression stops ("an unusual network for this person, a new address") and an honest login (allowed).

Is the highest score the right way to join? Section 10 tests two other ways. Part D tells what came out.
