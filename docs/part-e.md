# Part E: Equity, diversity, inclusion (EDI) and sustainability

## Equity, diversity and inclusion

### Bias and fairness: what I measured

A **false alarm** is an honest login that raises an alarm, so an honest person is asked for more proof. The alarm line is set so that 1% of the main group's honest logins cross it. Fair would mean about 1% in every group. Jesus et al. (2022, p. 6) also judge fairness by comparing false alarm rates, there between two age groups.

*Table E1. Honest logins that raise a false alarm, by group (exam months, average of five repeats). The last four rows are newer people, judged with the main group's line.*

| Group | Logins | People | Logistic regression | Network score | Decision tree |
|---|---|---|---|---|---|
| Norway | 35,981 | 6,134 | 0.9% | 0.8% | 0.9% |
| United Kingdom | 1,134 | 229 | 0.0% | 1.5% | 0.3% |
| Brazil | 554 | 91 | 1.3% | 2.0% | 1.4% |
| France | 174 | 25 | 2.3% | 2.9% | 2.4% |
| Poland | 172 | 36 | 0.8% | 6.4% | 2.2% |
| All others (countries too small to show alone) | 793 | 178 | **5.8%** | 9.5% | 6.2% |
| Desktop | 24,964 | 4,603 | 1.0% | 0.9% | 0.8% |
| Mobile | 13,554 | 4,026 | 1.0% | 1.3% | 1.4% |
| Tablet | 1,444 | 679 | 0.7% | 0.4% | 1.0% |
| Newer people: first login ever | 766 | - | **15.6%** | 11.6% | 41.5% |
| Newer people: 1 to 4 earlier logins | 1,428 | - | 4.3% | 3.2% | 4.3% |
| Newer people: 5 to 9 | 785 | - | 2.7% | 2.3% | 2.2% |
| Newer people: 10 or more | 505 | - | 0.9% | 1.0% | 0.9% |

Country names in this data are random labels, so these rows show what happens to small groups, not to real countries. Section 10 shows every country with at least 100 logins. Smaller groups get no percentage, such as the 87 logins from an unknown device type.

**Device type is close to fair.** All three types stay near 1% with logistic regression.

**Country is not.** Logins from the "all others" countries are flagged about six times as often as logins from Norway. They are 2.0% of the main group's logins, but by my calculation about 11% of its false alarms. Some country figures prove little: Belgium shows 0.0%, but that is 4 people, and Singapore's 0.0% is one person.

**The largest gap in Table E1 is a short history.** On a first login there is no past to compare with, and 15.6% are flagged. The decision tree flags 41.5%. So the tree, which caught more simulated copycats, would be much harder on new customers. From 10 earlier logins the gap is gone. This matters because people like my main group are rare: in the full file, only about 4% of people with an honest login have 10 or more in the learning months.

There is a second side to fairness: who is protected. Two of the three kinds of simulated thief used in training target only people from Norway. This may make logins from rarer countries look safer than they are. The United Kingdom's 0.0% may therefore be partly weaker protection, not only good treatment. I did not measure thieves caught by country, so half of the fairness question stays open. It is on my list of next steps (Part D).

### People who travel, move, share or hide

In the exam months only 63 honest logins came from a country that was new for the person, too few for a percentage. In the practice months there were 115, from 105 people, and logistic regression flagged **88.3%** of them, against 0.8% of the other logins. The network score (87.0%) and the tree (87.4%) did the same. Version 1 had already used these months, so this is not a fresh test. It is still the clearest harm I found: an honest traveller is almost always asked for more proof.

The rest of this section is my own reasoning, because the data does not mark any of these people:

- **People who move** should be flagged at first, then less as their new country becomes part of their history.
- **People who use a privacy tool,** such as a VPN that hides where they are, may look like travellers.
- **People who share a device** should notice little, because each account is compared only with its own past. A *shared account* is harder: it mixes the habits of several people.
- **People who use assistive tools** may have an unusual browser or system. Those clues have smaller weights, so I expect a small effect, but I could not test it.

**The data has no age, gender or disability, so I cannot say whether the system is fair to those groups.** Country only says where a login came from, not a person's nationality. The values were also rebuilt artificially from real logins, so these gaps may differ in a live service.

### Accessibility of the second check

An alarm should lead to a second check, never to a blocked account. The check can itself exclude people. A code by text message needs a phone, a signal, and the ability to read and type it in time. A traveller may have no signal, and is also the person most likely to be asked. In my view a service should offer at least two ways, one of them without a phone, work with screen readers, and set no short time limit.

### Privacy, monitoring and the right to contest

To know what is normal for a person, the system must remember where and on what they log in. That is monitoring, even when it protects them. My sample replaces user and address with plain numbers, and the clues use no name, message or page visited. A live service should also tell people what is kept, use it only for security, and delete it on time. There is a trade-off, because the system needs history to work: Wiefling et al. (2022, p. 17) suggest keeping 6 to 12 months to block a high number of attackers.

A person must be able to say "this was me" and get an answer. Logistic regression helps here. Its score is a sum of points, one for each clue, so an alarm can be turned into a sentence such as "this network is unusual for you". Section 7 shows these points for one login. Related clues share their weight, so the reason should add up the points for country, network and so on, not quote one weight.

*Table E2. Ways to reduce the harm.*

| Measure | Built? |
|---|---|
| False alarms measured by group | Yes, once. A service should repeat it |
| Points behind a decision | Yes, for an example login. Not as a message to the user |
| A separate rule for first logins, which have no habits to judge | No |
| "I am travelling" notice, or trusting a country after one passed check | No |
| Second way to pass, appeal, review by a person | No |

## Sustainability

### Computing cost: what I measured

*Table E3. Measured time (middle of three) on one core of a 12-core Linux ARM computer, without a graphics card. The energy column is an estimate, not a measurement.*

| Step | Measured time | Estimated energy |
|---|---|---|
| Make the training clues | 0.47 s | 4.7 J |
| Train logistic regression | 0.06 s | 0.6 J |
| Train the decision tree | 0.16 s | 1.6 J |
| Make the clues of 10,000 logins | 0.35 s | 3.5 J |
| Score 10,000 logins, logistic regression | 0.0006 s | under 0.1 J |
| Score 10,000 logins, decision tree | 0.0004 s | under 0.1 J |
| The whole notebook (one run) | 56.0 s | 560 J |

These times come from the run in which the exam was opened. Section 12 measures them again each time, so its numbers differ a little. **Energy was not measured.** The estimate assumes 10 watts for one busy core. That is my own assumption, so only the rough size means anything.

Three full runs of the notebook took 56.0, 59.6 and 58.0 seconds. A later run took 170 seconds, probably because the computer was busy or saving power, so times on another computer may differ a lot. Training the final model is a tiny part of that. Most of the cost is the research around it: trying settings, five repeats and the tests. Earlier runs and cutting the sample from the full file are not counted. Nor is the LLM that helped to write this project. I could not measure its energy, and it may be larger than all my runs.

Making the clues takes several hundred times longer than scoring them. The model is therefore not the place to save: the history lookup is. Simply scaled up, a million logins would take about 35 s, or about 350 J with my assumption of 10 watts. A live service that looks people up one by one would need more. Published work points the same way. Wiefling et al. (2022, pp. 4, 20) cut the time to score one login from around 5.6 s to around 0.2 s by using hash tables, a faster way to look things up. Their full study needed a cluster with more than 2,400 processor cores for about a week and a half (p. 9). My study is far smaller, so the two cannot be compared directly.

### Data storage

The raw file is 9,052,907,531 bytes, about 9 GB. My sample is 4.2 MB, about 2,150 times smaller, and the notebook that carries it is about 5 MB. The sample is enough for this question, but it leaves few logins in small countries.

### Cutting the impact in real use

**Already built:**

- small models that need no graphics card, limited to one core;
- a sample instead of the full file, with at most 10 training logins for each person;
- clues made for many logins at once.

**Not built, my suggestions:**

- **Keep counts, not logins.** The clues need only how often a person used each value, and which addresses were seen. This saves storage and also protects privacy. The need grows with the number of people and of different values each has used, not with every login. Deleting old history needs counts by month.
- **Retrain only when needed,** for example when the monthly false alarm rate moves away from 1%. A new login changes the person's history, not the model.
- **Count the second checks too.** Each false alarm costs a message and a person's time. At 1%, a million honest logins mean 10,000 extra checks.

My conclusion is that fairness, not computing, is the larger problem here. The model is cheap to run, but I would not put it live before first logins and travellers are treated better.
