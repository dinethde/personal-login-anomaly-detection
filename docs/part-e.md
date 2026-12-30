# Part E: Equity, diversity, inclusion (EDI) and sustainability

## Equity, diversity and inclusion

### Bias and fairness: what I measured

A **false alarm** asks an honest person for a second proof. The system aims at 1% of all honest logins. Fair would mean about 1% in every group.

*Table E1. Real honest logins of the final test (December and January) that were stopped, average of three seeds.*

| Group | Honest logins | Stopped |
|---|---|---|
| Norway | 37,835 | 0.68% |
| United States | 9,311 | 0.01% |
| Brazil | 1,852 | 1.78% |
| United Kingdom | 933 | 0.00% |
| Poland | 900 | 0.22% |
| Ukraine | 435 | 0.69% |
| India | 373 | 0.54% |
| Germany | 301 | 0.00% |
| **All other countries together** | 1,337 | **20.37%** |
| Mobile | 31,421 | 0.99% |
| Desktop | 20,032 | 1.23% |
| Tablet | 1,755 | 0.82% |

Country names in this data are random labels. The rows show what happens to **small groups**, not to real countries.

**Small countries carry the burden.** One in five honest logins from the smallest countries is stopped, about 30 times the rate of Norway. They are 2.5% of the honest logins but, by my calculation, almost half of all false alarms. The reason is in the design. The far-away specialist asks "is this rare for everybody?" and never "is it normal for this person?". So somebody who always logs in from a small country looks far away every time.

Counted in another way, with every country under 1% of the honest logins of the learning months as "small", the system stopped 16.61% to 16.67% of their honest logins in the final test, and 11.39% to 11.54% in February 2021. Without the far-away specialist it would have been 9.04% in the final test. The best of my two later ideas for these people (Part D) still stopped 9.47% in February. So the problem is not solved.

**Protection is not equal either.** Four of the five simulated kinds only visit people who usually log in from Norway. So I cannot say how well people elsewhere are protected against them.

**New people do not get more false alarms.** At a first login 0.77% are stopped, with 1 to 9 earlier logins about 1.0%, and with 10 or more about 1.3%. My earlier version stopped 2.77% of first logins with its best single clue. But new people are **less protected**: at a first login 41.1% to 46.6% of simulated far-away thieves are caught, and with 10 or more earlier logins 99.2% to 99.8%.

**Device types are close to each other.**

Could each group get its own line? Corbett-Davies et al. (2017, pp. 4, 6) show, for decisions in court, that equal false alarm rates are possible, but that fewer of the truly risky cases are then caught. Here that would mean: fewer alarms for people in small countries, and more thieves who get in. So this is a choice between two values, not a calculation. My suggestion is a line per country group, with the lost catches shown openly. I have not built it.

**The data has no age, gender or disability, so I cannot say whether the system is fair to those groups.**

### Guilt by network

The risky-network specialist stops people because somebody else stole an account on the same network. In the practice months, at a 0.3% line, 75 honest people on one network paid for this, and no marked theft was caught there. Ramanathan et al. (2020, p. 6) found the same problem with lists of bad addresses: some block many people behind one shared address.

There is also a loop. A network that is called risky is checked more, so more thefts are found there, and it looks even riskier. Ensign et al. (2018, p. 6) describe this for police patrols. A service should therefore also check some logins on networks that look safe.

### Who else may be hit

This part is my own reasoning, because the data does not mark these people. Travellers, people who move and users of a VPN (a tool that hides where you are) look like far-away thieves. People who use assistive technology may have an unusual browser. People who share an account mix their habits.

### Accessibility of the second proof

An alarm leads to a question, never to a locked account. But the question can also exclude people. A code by text message needs a phone, a signal, and the ability to read and type it in time. A service should offer at least two ways, one of them without a phone. They should work with a screen reader and have no short time limit.

### Privacy and the right to an answer

To know what is normal, the system must remember where and on what people log in. That is monitoring, even when it protects them. It uses no names, messages or visited pages. A real service should say what it keeps, use it only for security and delete it on time.

A person must be able to say "this was me". The reason in words helps: "an unusual network for this person" can be checked and answered. But "earlier thefts on this network" may sound like an accusation, so it should be worded with care. A person at the service should make the final decision.

*Table E2. Ways to reduce the harm.*

| Measure | Built? |
|---|---|
| False alarms measured by country, device and history | Yes |
| A ceiling of 3% for new people | Yes, checked |
| A reason in words for each alarm | Yes |
| Two ideas with fewer false alarms in small countries | Built and tested, not kept |
| A separate line for small countries | No |
| Second way to pass, appeal, review by a person | No |

## Sustainability

### Computing cost: what I measured

*Table E3. Measured on one processor core, without a graphics card (middle of three). The energy is an estimate, not a measurement.*

| Step | Time | Estimated energy |
|---|---|---|
| Train the final system, with simulated thieves and line | about 4 s | about 40 J |
| Judge 10,000 logins, from row to decision | about 1.1 s | about 11 J |
| The whole notebook, one run | about 450 s | about 4,500 J |

I assumed 10 watts for one busy core, so only the rough size means anything. Times change a little with every run and more with another computer.

At this speed a million logins take about two minutes. Training again every month costs almost nothing. Most of the cost is the research: contests, three seeds, two tests, version 2's methods for comparison, and many trial runs. The large language model that helped me is not counted. I could not measure it, and it may be larger than all my runs together.

Choosing simple methods also saves energy. Boosting took longer to train than regression (Table B1) and caught less on later months.

### Data storage

The raw file is about 9 GB. The sample for all periods is 9.4 MB, about 960 times smaller. The trained regression model is 1.7 kB.

### Cutting the impact in real use

**Already built:** small models without a graphics card, a sample instead of the full file, and daily counts instead of single logins for "how rare is this for everybody".

**My suggestions:**

- **Keep counts, not logins.** The clues need how often a person used each value, not each login. That saves storage and protects privacy. Even the packed logins are small: 5.4 MB for ten months of about 84,000 people, so roughly 65 MB for a million people (my calculation).
- **Delete old history.** This saves space, but the system needs some history, so the right length must be tested.
- **Retrain only when needed,** for example when false alarms move away from 1%.
- **Count the second proofs too.** At 1.07%, a million honest logins mean about 10,700 extra questions, each with a message and somebody's time.

**My conclusion:** fairness is the larger problem here, not computing. I would not put this system live before people from small countries are treated better.
