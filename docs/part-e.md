# Part E: Equity, diversity, inclusion (EDI) and sustainability

Part D measured how well the system finds thieves. This part considers the other side: what the system costs the honest people it is meant to protect, and what it costs the environment.

## Equity, diversity and inclusion

### Bias and fairness

Each false alarm asks an honest person for a second proof. The system aims to do this for 1% of all honest logins. If it were fair in this respect, the share would be about 1% in every group. Table E1 shows that it is not.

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

Country names in this data are random labels. The table therefore shows what happens to **small groups**, not to real countries.

**People from small countries carry most of the burden.** One in five honest logins from the smallest countries is stopped, about 30 times the rate of Norway. These countries account for 2.5% of honest logins but, by my calculation, for almost half of all false alarms. The cause lies in the design. The far-away specialist asks whether a login is rare for everybody, but never whether it is normal for this person. Somebody who always logs in from a small country therefore looks far away every time.

The result also depends on how "small" is defined. If it means every country with under 1% of the honest logins in the learning months, the system stopped 16.61% to 16.67% of their honest logins in the final test, and 11.39% to 11.54% in February 2021. Without the far-away specialist, the share in the final test would have been 9.04%. The better of the two later ideas for these people (Part D) still stopped 9.47% in February. Under either definition, the problem is not solved.

New people, in contrast, do not receive more false alarms. The system stops 0.77% of first logins, about 1.0% of logins after 1 to 9 earlier ones, and about 1.3% after 10 or more. The best single clue of version 2 stopped 2.77% of first logins. The device types are also close to each other.

Fairness also concerns who is protected, and here two gaps remain. New people are less protected: 41.1% to 46.6% of simulated far-away thieves are caught at a first login, against 99.2% to 99.8% for people with 10 or more earlier logins. In addition, four of the five simulated kinds only target people who usually log in from Norway, so the protection of people elsewhere against these kinds was not measured.

One possible remedy is a separate alarm line for each group. Corbett-Davies et al. (2017, pp. 4, 6) show, for decisions in court, that equal false alarm rates can be reached, but that fewer of the truly risky cases are then caught. Here, people in small countries would be stopped less often, and more thieves would get in. This is a choice between two values, which a calculation alone cannot settle. I would recommend a line for each group of countries, with the lost catches reported openly. This was not built.

Finally, the data contains no age, gender or disability. **It is therefore not possible to say whether the system is fair to those groups.**

### Being judged by a shared network

A different kind of unfairness comes from the risky-network specialist. It may stop people because somebody else stole an account on the same network. In the practice months, at a 0.3% line, this affected 75 honest people on one network where no marked theft was caught. Ramanathan et al. (2020, p. 6) found the same problem with lists of bad addresses, some of which block many people behind one shared address.

This effect can also strengthen itself. A network that is considered risky is checked more often, so more thefts are found there, and it appears even riskier. Ensign et al. (2018, p. 6) describe such a loop in police patrols. A service should therefore also check some logins on networks that appear safe.

### People the data does not show

Other groups may be affected without appearing in the data, so the following is reasoning rather than measurement. Travellers, people who move and users of a VPN, a tool that hides a person's location, may look like far-away thieves. People who use assistive technology may have an unusual browser. People who share an account mix their habits, which makes each of them harder to recognise.

### Accessibility and inclusion

For all these people, the consequence of an alarm matters as much as its frequency. In this design, an alarm leads to a question and never to a locked account. Even so, the question can exclude people. A code sent by text message requires a phone, a signal, and the ability to read and type it in time. A service should offer at least two ways to answer, one of them without a phone. Both should work with a screen reader and have no short time limit.

### Ethical implications

To know what is normal, the system must remember where and with what people log in. This is a form of monitoring, even when its purpose is protection. The system uses no names, messages or visited pages. A real service should also state what it keeps, use it only for security, and delete it on time.

People must be able to respond to a decision about them. The reason in words helps, because "an unusual network for this person" can be checked and answered. The reason "earlier thefts on this network" may sound like an accusation and should be worded with care. A member of staff, not the system, should make the final decision.

Table E2 summarises which of these protections exist and which are still missing.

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

### Computational cost

The environmental impact of the system begins with the computing it needs. Table E3 shows the measured times.

*Table E3. Measured on one processor core, without a graphics card (middle of three). The energy is an estimate, not a measurement.*

| Step | Time | Estimated energy |
|---|---|---|
| Train the final system, with simulated thieves and line | about 4 s | about 40 J |
| Judge 10,000 logins, from row to decision | about 1.1 s | about 11 J |
| The whole notebook, one run | about 450 s | about 4,500 J |

The energy assumes 10 watts for one busy core, so only its rough size is meaningful. The times also vary slightly between runs and more between computers.

At this speed, a million logins take about two minutes, and training again every month costs almost nothing. Most of the cost lies in the research: the contests, the three seeds, the two tests, the methods of version 2 used for comparison, and many trial runs. The large language model used during the project is not included. Its energy could not be measured and may be larger than that of all these runs together.

The choice of a simple method also saves energy. Boosting took longer to train than logistic regression (Table B2) and caught less on later months.

### Data storage

Storage follows the same pattern of large research data and a small final system. The raw file is about 9 GB. The sample for all periods is 9.4 MB, about 960 times smaller, and the trained regression model is 1.7 kB.

### Reducing the impact in real use

Three savings are already part of the design: small models that need no graphics card, a sample instead of the full file, and daily counts instead of single logins to measure rarity among everybody. In real use, four further measures could reduce the impact:

- **Store counts instead of logins.** The clues need to know how often a person used each value, not every single login. This saves storage and protects privacy. Even the packed logins are small, with 5.4 MB for ten months of about 84,000 people. By my calculation, this is roughly 65 MB for a million people.
- **Delete old history.** This saves space, but the system needs some history, so the right length must be tested.
- **Retrain only when needed**, for example when false alarms move away from 1%.
- **Count the second proofs as a cost.** At 1.07%, a million honest logins lead to about 10,700 extra questions, each requiring a message and somebody's time.

## Conclusion

The project set out to detect thieves who use a stolen password without disturbing many honest people. It shows that three small specialists, with logistic regression as the main technique, find more of the marked thefts and more simulated careful thieves than the best score of the earlier version, at low computing cost. It also shows the limits of this approach. Careful thieves still pass, and people from small countries are stopped too often. Fairness is therefore a larger problem here than computing, and **the system should not be used in a live service before people from small countries are treated better**.
