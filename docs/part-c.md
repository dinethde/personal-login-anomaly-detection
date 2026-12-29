# Part C: Implementation

My question is: **is this login strange for this person?** I test whether a model that combines many small clues catches more simulated thieves than one simple clue, when both raise the same number of false alarms.

This topic and technique differ from those of my final year project.

## (a) System diagram

![Figure 1. How the parts work together](diagram.png)

*Figure 1. How the parts work together: prepare the data, learn from February to August 2020, then judge logins from December 2020 to February 2021. In the exam, the line in box 10 is set on the exam's own honest logins; a live service would set it beforehand. The box numbers are steps, not the notebook sections of Table C4.*

**Prepare and learn.** The sample is unpacked (1), cleaned (2) and split by date (3). Each login is then turned into clues (4), which compare it with the person's earlier logins and with everyone else's logins. In the learning months, I put simulated thieves in the place of real logins (5). Logistic regression and a decision tree learn to tell the two apart, using logins of 6,714 of the 8,000 training people (6). The others have no login left after their first 10, which only serve as history. Another 2,000 people are kept aside. They never train a model, so I use them to choose the settings and the rival to beat (7). The same steps first ran on the practice months. Then the settings, code and rules are locked. In the exam, each of five repeats trains new models with those settings.

**Judge.** A later login arrives, from the honest person or from a simulated thief (8). It gets the same clues, made by the same code, and each method gives it a score (9). If the score is above the alarm line (10), the service should ask for more proof, such as a code sent to the phone. Otherwise it lets the person in (11). The prototype makes this decision but does not send any code. The results are the simulated thieves caught, the false alarms for each group of people, and the computing cost (12).

## (b) Input data and preprocessing

### Where the data comes from

The input is a public data set of logins to a single sign-on service in Norway, where one account opens several services (Wiefling et al., 2022, pp. 6-7). It is shared under the CC BY 4.0 licence (das-group, 2022).

The values are **artificial**. The authors rebuilt them from real logins and call them "plausible, but still totally artificial" (das-group, 2022). How often each category appears, for each person and overall, was kept. So "is this network new for this person?" still makes sense, but a good result here does not prove that the system would work on a live website. Country names were also assigned at random, so a name such as "Brazil" is only a label, and I draw no conclusions about any real country.

### The format and the sample

The data is a table with one row for each login attempt.

*Table C1. The columns of the sample.*

| Column | Format | Use |
|---|---|---|
| time | date and time | order of logins, split |
| user | whole number | links one person's logins |
| ip | a number in place of the address | "same address or not" |
| country | two-letter code | clue |
| network | network number (ASN, the number of an internet provider or organisation) | clue, treated as a name |
| browser, system | text with a version | clues |
| device | type of device, such as mobile or desktop | clue |
| successful, attack_ip, theft | 0 or 1 | choosing rows, never a clue |
| group | text | how the row was sampled |

The full file has 31 million rows, too many for a notebook. My sample has **330,741 rows, far more than the 1,000 data points required**. It is packed as text inside the first code cell, which unpacks it, so no download is needed. Appendix 2 shows the script that cut it.

I sampled people, not single rows, because a history with holes would make normal logins look new. For each person I kept all successful logins:

- **Main people:** 10,000 random people with 10 or more honest logins in the learning months. The exam is about them. In the full file they are 106,812 of 3,010,604 people, about 4%.
- **Newer people:** 5,000 random people with fewer, or who first appear later. They are shown separately.
- **Marked thefts:** the other people with an account marked as stolen in the data.

To these I added 30,000 random failed logins from known attack addresses: 10,000 each for the learning, practice and exam months, half of them from Norway only. They are the raw material for the simulated thieves.

I left out cities and regions because their real relations were not kept, and the network delay because it was assigned at random among users in the same place (das-group, 2022).

### Preprocessing

All of it is done by code. Nothing was corrected by hand.

*Table C2. Preprocessing steps, in order.*

| Step | What the code does | Why |
|---|---|---|
| 1. Read | Keeps the text "NA" as it is | It is the code for Namibia, not a missing value |
| 2. Shorten names | `Opera Mobile 52.1.2254` becomes `Opera Mobile` | An update should not look like a new browser |
| 3. Fill gaps | An empty device becomes "unknown" | Every login needs a value |
| 4. Remove repeats | Looks for repeated attack rows. This sample had none | One busy attacker should not count many times |
| 5. Split by date | See Table C3 | A real service learns from the past and judges the future |
| 6. Mark honest logins | Successful, not from a known attack address, not marked as a theft | The models need examples of normal behaviour |
| 7. Make clues | 16 numbers for each login | A model needs numbers, not names |
| 8. Put on one scale | Subtracts the average and divides by the spread, both from the training logins only | Weights can be compared, and nothing leaks from the exam |

*Table C3. The split by date.*

| Period | Dates | Used for |
|---|---|---|
| Learn | 3 February to 31 August 2020 | training and choosing settings |
| Gap | 1 to 7 September 2020 | nothing, so that near-identical logins do not sit on both sides |
| Practice | 8 September to 30 November 2020 | trying out the whole exam |
| Exam | 1 December 2020 to 28 February 2021 | the final test, opened once |

Version 1 of this project had already seen the practice months, so they are not a fresh test. That is why the exam uses later months. I opened them on 30 December 2026, after the rules and the code were saved. The people are the same in all periods. Only the dates are new, as they would be for a real service.

## (c) The prototype

*Table C4. What each notebook section does.*

| Section | Content |
|---|---|
| 1 | Load, clean and split the data |
| 2 | Turn logins into clues |
| 3 | Build the simulated thieves |
| 4 | Scoring rule, network score and checklist |
| 5 | Logistic regression: settings, training and weights |
| 6 | Decision tree |
| 7 | One login followed from raw row to decision |
| 8 | Tests with known answers |
| 9 | The exam |
| 10 | Results for groups of people |
| 11 | The marked thefts |
| 12 | Computing cost |

### The clues

For each of five values (country, network, browser, system, device) I make three clues, so 15 in all. Clue 16 asks if the exact IP address is new for the person.

- **new** = 1 if the person never used the value before, otherwise 0
- **surprise** = $-\ln\frac{c + 2P}{N + 2}$, how unusual the value is for this person
- **rare** = $-\ln P$, how unusual the value is for everyone else

$N$ is the number of the person's earlier logins, $c$ is how many of those had this value, and $P$ is the value's share among other people. The formula inside "surprise" is a published one, the m-estimate (Zadrozny and Elkan, 2001, p. 2). It blends a person's own count with everyone's share, so a person with few logins is not judged on almost no evidence. The strength of 2 is my own choice.

*Table C5. A made-up example: a person with 18 earlier logins, all on network A.*

| Login from | Share among others, P | new | surprise | rare |
|---|---|---|---|---|
| Network A, the usual one | 0.40 | 0 | $-\ln(18.8/20) = 0.06$ | $-\ln 0.40 = 0.92$ |
| Network B, never used | 0.10 | 1 | $-\ln(0.2/20) = 4.61$ | $-\ln 0.10 = 2.30$ |

Network B gets a much higher surprise, although one in ten other logins uses it. That is the idea of the project: strange for *you*, not only rare.

**No looking ahead for a person.** The personal counts use only logins from strictly before the one being judged. $P$ is counted once, over the honest logins of the 8,000 training people in the learning months, without the person's own. So for a training login it includes some later logins of other people. For the exam, all of it is in the past.

### The simulated thieves

The exam months hold no marked theft, and the other months hold few. So I simulate thieves, as Freeman et al. (2016, p. 1) and Wiefling et al. (2022, p. 9) also did. The kinds below are my own versions.

*Table C6. The four simulated thieves.*

| Simulated thief | Knows | How it is built | Trained on? |
|---|---|---|---|
| Easy | the password | a random failed attack row, each network equally likely | yes |
| Same country | also the country | an attack row from Norway, with the browser, system and device of a random honest login | yes |
| Copycat | also the victim's device | an attack row from Norway, with the victim's most used browser, system and device. The network may be one the victim knows | yes |
| Home-network copycat | also how to hide on an ordinary network | like the copycat, but with a network from another person's honest login that is new for the victim | **no** |

Each thief takes the place of a real login: same person, same moment. So the hour and the length of the history give nothing away. The exam thieves are built from attack rows of the exam months, not from the rows used in training.

The copycat is the main test. Training and testing on thieves built in the same way favours the two trained methods, so the home-network copycat is held back to check this.

### The main method and why I chose it

Logistic regression turns the clues into one score:

$$\text{score} = b + w_1 z_1 + w_2 z_2 + \dots + w_{16} z_{16}$$

Here $z$ is a clue on one scale, $w$ is its weight, and $b$ is a fixed number. Training finds the weights with the lowest log loss (it punishes confident wrong answers most) plus a penalty on large weights. The setting $C$ says how weak that penalty is. A higher score means "more like a thief".

I chose it for three reasons:

1. **It combines clues.** The network score sees one clue, and a checklist needs points set by hand.
2. **It can be explained.** Each clue adds or removes a visible number of points, so the service can say why it asked for more proof.
3. **It has been used for this task.** Freeman et al. (2016, p. 11) caught 89% of takeovers at 10% false alarms with learnt weights, against 75% without. They had marked takeovers and private data, so I cannot expect the same numbers.

Its limit is that it only adds. It cannot learn that two clues matter only *together*. The decision tree can, which is why I included it.

It learns from 36,520 honest logins, at most 10 for each person, and 36,519 simulated thieves, a third of each trained kind. Real thefts are far rarer than half of all logins, so I use the score only to rank logins, not as the chance of a theft.

### Settings

All settings were chosen on the 2,000 people kept aside, in the learning months, by simulated copycats caught at 1% false alarms.

*Table C7. The settings and how they were chosen.*

| Setting | Tried | Chosen | Comment |
|---|---|---|---|
| Strength $C$ (a small $C$ keeps weights small) | 0.001, 0.01, 0.1, 1, 10 | 10 | From 0.1 upwards the results are within 0.2 points, so the exact value hardly matters |
| Clues | 15, or 15 and "new IP address" | with the IP clue | 53.6% against 53.5%, a tiny gain, although it gets the largest weight. A large weight does not mean a large gain |
| Tree depth | 2, 3, 4, 5 | 5 | The rate jumps from 50.2% to 57.5% at the last depth, so a deeper tree might do better. I stopped at 5 so that a person can still read the tree |
| Network score | version 1's form, or "surprise" | "surprise" | 49.1% against 40.7% |

### The rivals

- **Network score:** the "surprise" of the network alone. It needs no training. It is the rival that logistic regression must beat.
- **Points checklist:** a baseline like a hand-written security rule. A new country gives 3 points, a new network 2, and a new browser, system or device 1 each. I fixed the points before seeing any result.
- **Decision tree:** yes/no questions, one after another, with the same clues and training logins as logistic regression. Each end point (leaf) must hold at least 50 training logins.

### The alarm line, the output and the win rule

A method that stops everybody catches every thief. So each method gets the same allowance: **1% of honest logins may be above its alarm line**. If several logins tie on the line, they are shared out fairly. In the exam, the line is set on the honest logins of the exam months themselves, so that all methods are compared at exactly 1%. A live service would have to set it on past logins, and its real rate could differ.

For each login the output is a score, a decision ("ask for more proof" or "let in") and, for logistic regression, the points of each clue. Section 7 shows this for one honest login and one simulated copycat. The later sections show tables and charts.

The measure is the share of simulated copycats caught at 1% false alarms. The exam is repeated five times, with new training logins and new thieves. I fixed the rule before the exam: **logistic regression wins only if it catches more copycats than the network score in all five repeats.** If it catches fewer in all five, it loses. Anything else is a tie. The network score is the opponent because my question is whether learning beats one simple clue. The tree also learns, so it is reported beside them but is not part of the rule. The results are in Part D.
