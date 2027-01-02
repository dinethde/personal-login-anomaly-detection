# Part C: Implementation

Part B ended with a prototype that joins logistic regression with two simple scores. This part describes how it was built. It is guided by one question: **can three small specialists, each designed for one kind of thief, find more stolen accounts than a single score, without stopping more honest people?**

The main technique is **logistic regression**, which is taught in the module. K-means, also from the module, was built and tested as a competitor. The domain and technique differ from those of my final year project.

## (a) System diagram

Figure 1 shows the whole system, from the raw data to the decision about a login.

![Figure 1. How the parts work together](diagram.png)

*Figure 1. How the parts of the system work together. The numbers belong to the boxes, not to the notebook sections in Table C4.*

The system has three stages. In the first, it prepares the data. The sample is loaded (1), cleaned (2) and split by date (3), and each login is described by ten clues (4).

In the second stage, the system learns. Simulated thieves take the place of some honest logins (5). Two methods then compete for each specialist role, and the simpler one is kept unless the other is clearly better (6). The three winners become the specialists (7). A later month, which was not used for training, places their scores on a common scale and sets the alarm line, the level above which a login is stopped (8).

In the third stage, the system judges new logins. Each one is cleaned and described by the same clues (9), and then receives one score from each specialist (10). Thefts that have been confirmed are passed to the risky-network specialist after 7 days. The highest of the three scores decides (11). If it is above the line, the service should ask for a second proof, such as a code sent to the person's phone. Otherwise the person is let in (12). The prototype makes this decision and states a reason, but it does not send a code. Finally, the results are collected (13).

## (b) Input data and preprocessing

### Source of the data

The input is a table of login events ordered in time. It comes from a public dataset based on the sign-in service of a Norwegian telecom company, covering February 2020 to February 2021 (Wiefling et al., 2022, pp. 6-7; das-group, 2022).

The values in it are **artificial**. Its authors recreated them from 31.3 million real login attempts. They kept the counts and the relations between values, but assigned countries, networks and addresses at random (Wiefling et al., 2022, p. 32). It is therefore still meaningful to ask whether a network is new for a person, but a country name is only a label. For the same reason, a good result on this data does not prove that the system would work on a live website.

### Format and sample

Each row describes one login, using the columns in Table C1.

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

The full file has 31,269,264 rows, which is too large to include. The notebook therefore carries a sample, stored as text inside its first code cell, so that nothing needs to be downloaded. The months used for building and practice alone contain **362,530 rows, far more than the 1,000 data points required**. The sample consists of two tables.

The first table holds **logins**. It contains all successful logins of 100,000 people, each drawn at random with the same chance. Of these, 83,865 had logged in before December, and the others appeared later. People were sampled rather than single rows, because a history with gaps would make normal logins look new. Two groups were then added. All other accounts with a marked theft were included, but only to count how many thefts are caught. Random failed logins from known attack addresses were included as raw material for the simulated thieves.

The second table holds **daily counts** taken from the whole file. It records how many successful logins each country, network, browser, system and device had on each day. Rarity can therefore be measured among all users, not only among those in the sample.

Only **141 logins in the whole file are marked as thefts**. One of them was a failed login, which leaves 140 that can be used. The original paper counts 87 (p. 7), and no explanation for this difference was found.

### Preprocessing

These tables cannot be used directly, because a model needs complete and comparable numbers. Table C2 lists the preparation. All of it is done by code, no value was corrected by hand, and no row was removed.

*Table C2. Preprocessing steps, in order.*

| Operation | What the code does | Why |
|---|---|---|
| 1. Read | Keeps the text "NA" as it is | It is the code for Namibia, not a missing value |
| 2. Shorten names | `Opera Mobile 52.1.2254` becomes `Opera Mobile` | An update should not look like a new browser. 1,120 browser names become 60 |
| 3. Fill gaps | An empty device (16 rows) becomes "unknown" | Every login needs a value |
| 4. Mark honest logins | Successful, not from a known attack address, not marked as a theft | Only for training and scoring |
| 5. Split by date | See Table C3 | A service learns from the past and judges the future |
| 6. Make clues | Ten numbers for each login | A model needs numbers, not names |
| 7. One scale for regression | Subtracts the average and divides by the spread of the training logins | Weights can be compared, and nothing leaks from later months |

The split by date, shown in Table C3, needs the most care. A real service can only learn from the past, so each later period is judged by a system that has never seen it.

*Table C3. The split by date, for the first practice test and the final test. The last test, February 2021, moves everything on: learning ends on 24 December, and the line comes from January.*

| Period | For the test that starts on 1 September | For the final test | Used for |
|---|---|---|---|
| History | February | February | knowing habits |
| Learn | 1 March to 24 July 2020 | 1 March to 24 October 2020 | training |
| Limit | 1 to 24 August | 1 to 23 November | scale and alarm line |
| Test | from 1 September | 1 December 2020 to 31 January 2021 | judging |

Seven days are left out before the limit month and before the test. They represent the time a service needs to confirm a theft, and their length is an assumption. In the practice test, the system is trained again for September, October and November, as a real service might do each month.

Not all of these months were new to the project. Its earlier versions had used September to November, and all marked thefts were known when this version was planned. Version 2 had also opened December to February once, with other simulated thieves. Only one simulated thief, called "slow and patient", is therefore completely new.

## (c) The prototype

The code follows the same order as the diagram. Table C4 shows where each part can be found, and the rest of this section explains the main ideas.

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

The system first has to express "unusual" as a number. It does so in two ways.

Two clues measure how **rare** the country and the network are among everybody else. They use $-\ln P$, where $P$ is the share of all earlier logins with this value. The smaller the share, the higher the clue.

Five clues measure how much the country, network, browser, system and device **surprise** for this particular person. They blend the person's own share of a value with the share among everybody:

$$\text{surprise} = -\ln\left(\frac{N}{N+m}\cdot\frac{c}{N} + \frac{m}{N+m}\cdot P\right)$$

Here, $N$ is the number of the person's earlier logins, $c$ is how many of them had this value, and $m$ sets how strongly the share among everybody counts. A person without any history is judged only by $P$. With every further login, the person's own past gains more weight. This blending is an established way to handle small groups (Micci-Barreca, 2001). Table C5 gives an example.

*Table C5. A made-up example: 18 earlier logins, all on network A (m = 0.5).*

| Login from | Share among others, P | Rare | Surprise |
|---|---|---|---|
| Network A, the usual one | 0.40 | $-\ln 0.40 = 0.92$ | $-\ln(18.2/18.5) = 0.02$ |
| Network B, never used | 0.10 | $-\ln 0.10 = 2.30$ | $-\ln(0.05/18.5) = 5.91$ |

Network B is common in general, but very surprising for this person. This is the difference that a fixed rule about rare networks cannot see.

The three remaining clues are a new address, a new address for someone who rarely changes it, and the length of the person's history. **Every clue uses only earlier logins**, and none of them uses a theft mark.

### The simulated thieves

Logistic regression also needs examples of thieves, and the marked thefts are too few to provide them. Thieves were therefore simulated, as Freeman et al. (2016) and Wiefling et al. (2022, p. 9) also did. The five kinds in Table C6 were designed for this project. From first to last, they take more care to look normal.

*Table C6. The five simulated thieves.*

| Simulated thief | Copies | Trained on? |
|---|---|---|
| Far-away | nothing | yes |
| Same country | the country | yes |
| Copycat | also the victim's browser, system and device | yes |
| Home network | the same, and hides on an ordinary home network that is new for the victim | **no, hidden** |
| Slow and patient | logs in at least three times over one to two weeks | **no, hidden** |

Two kinds were hidden from training, to test how the system reacts to a thief it was not built for.

Each simulated login takes the place of a real one, with the same person and the same moment. The hour and the history therefore cannot reveal it. This was checked with a small model that tried to separate simulated from real logins by such details. It scored between 0.490 and 0.503, where 0.5 is guessing. The slow thief failed this check twice and was rebuilt until it passed.

### Choosing the three specialists

With clues and examples in place, two methods competed for each role. The rule for each contest was fixed before its result was seen, and Table C7 shows the outcome.

*Table C7. The three contests. Specialists 1 and 3: September to November 2020, at 1% of honest logins stopped. Specialist 2: March to August, at 0.3%.*

| Specialist | Question | Competitors | Result | Kept |
|---|---|---|---|---|
| 1. Far-away | Are country and network rare for everybody? | Simple rule (adds the two rare clues) against **k-means** | Marked thefts: 27 of 38 against 5 of 38. Simulated far-away: 37.8% against 27.0% | Simple rule |
| 2. Risky network | Were there confirmed thefts on this network? | Plain share against a share pulled towards the average | March to August: 52 of 80 for both, so the simpler one | Plain share |
| 3. Careful | Which mix of small changes is suspicious? | **Logistic regression** against **gradient boosting** | Marked thefts: 23 of 38 against 18 of 38. Simulated, average: 44.6% against 41.9% | Logistic regression |

K-means lost the first contest because it measures the distance to the nearest group of logins, and a login that is far from a group is not always a rare one. As a login was made rarer in small steps, the k-means score fell in 23 of 99 steps, because the login came close to another group. The simple rule never fell.

In the second contest, both ways of counting earlier thefts gave the same result, so the simpler one was kept. The third contest, between logistic regression and gradient boosting, is discussed in Part B. Its winner is the only trained model in the final system.

### Logistic regression in depth

Logistic regression turns the ten clues into one score:

$$\text{score} = b + w_1 x_1 + w_2 x_2 + \dots + w_{10} x_{10}$$

Here, $x$ is a clue after scaling, $w$ is its weight, and $b$ is a fixed starting value. Training searches for the weights that best separate honest logins from simulated thieves. Confident wrong answers are punished most, and large weights are penalised. The setting $\alpha$ controls the strength of this penalty.

The model was trained on 77,200 honest logins and 24,000 simulated thieves, 8,000 of each training kind. The honest logins were weighted so that both sides count equally. To choose $\alpha$, the values 1000, 100, 10 and 1 were tried on people who were kept aside and never used for training. The value 100 was best, with 38.2% of simulated thieves caught on average, but 10 and 1 were within half a point. The exact value therefore matters little.

On these same people, gradient boosting first appeared much stronger, with 57.6% against 38.2%. It lost this lead in the later practice months. It had probably learned details of the earlier months that did not last. In addition, the simulated thieves used for training and for this first choice come from the same few networks. For these reasons, the final decision was based on later months.

The weights show what the model has learned. An unusual country, an unusual network and a new address all push the score towards "thief". The weight of a *rare* country, however, is negative (-1.73). This helps people who always log in from a small country, but it has a side effect. When a country is new for a person, its surprise and its rarity rise together. By my calculation, one more point of rarity then adds about 0.70 and takes away about 0.87, so a rarer new country slightly lowers the score. This is a weakness of a model that only adds clues. The far-away specialist covers part of it.

Finally, the model stays silent at a person's first login, because there are no habits to compare with.

### Joining the three

The three scores cannot be compared directly, because each measures something different. Each one is therefore converted to a common scale: the share of honest logins in the limit month that had a lower score. A value of 0.99 means that the login is more suspicious than 99 of 100 honest logins.

The system then takes the **highest** of the three values. An average would allow two specialists who see nothing to cancel the one who does. A single alarm line is set so that at most 1% of all honest logins in the limit month lie above it.

For each login, the output is three scores, a decision and a reason in words. Section 7 of the notebook shows three cases. A marked theft is stopped because of "earlier thefts on this network". A simulated copycat is stopped only by logistic regression, because of "an unusual network for this person, a new address". An honest login is allowed.

Taking the highest score is a simple choice, and other ways of joining are possible. Section 10 tests two of them. Whether the system works, and whether these alternatives improve it, is the subject of Part D.
