# Part E: Equity, diversity, inclusion (EDI) and sustainability

## Equity, diversity and inclusion

### Bias and fairness

A false alarm here is a normal login that scores above the alarm line, so an honest person is asked to prove who they are. I compared groups on the test months. I call it a fairness gap when one group gets more false alarms than another, much as Jesus et al. (2022, p. 6) compare false alarm rates between age groups.

*Table 1. Normal logins with a false alarm, two alarm lines (test months, one seed, weighed to the full file's mix of users).*

| Group | Logins in sample | A: everyone | B: + this user | C: + similar users |
|---|---|---|---|---|
| Norway | 49,566 | 2.1% | 4.1% | 4.6% |
| All other countries | 5,515 | 11.6% | 17.1% | 8.4% |
| Desktop | 28,727 | 3.8% | 5.3% | 3.8% |
| Mobile | 23,345 | 4.3% | 7.8% | 5.5% |
| Tablet | 2,956 | 10.3% | 16.1% | 20.2% |
| 0 earlier logins | 1,056 | 7.1% | 15.6% | 5.5% |
| 1 to 7 earlier logins | 10,609 | 3.8% | 4.1% | 5.4% |
| 8 to 19 earlier logins | 24,301 | 4.0% | 5.4% | 4.9% |
| 20 or more earlier logins | 19,115 | 3.2% | 9.1% | 6.6% |
| Regular users | 51,368 | 3.3% | 6.8% | 6.1% |
| Short users (few training logins) | 3,713 | 5.0% | 7.4% | 5.1% |

The system is not equally fair. With version C, about 8 in 100 normal logins from outside Norway are challenged, against about 5 in Norway. About 1 tablet login in 5 is challenged, against about 4 desktop logins in 100. In both cases the 95% intervals do not overlap: 6.9-10.0% against 4.1-5.1% for country, and 16.1-24.3% against 3.2-4.5% for device. C has the smallest country gap of the three versions but the largest tablet gap. With B, a person's very first login is challenged in about 16 cases in 100.

Some countries look worse. With B, the share was 25.2% for Brazil and 28.7% for Poland. These groups are small, and Poland's interval is very wide. I did not test why any of these gaps exist. The groups also overlap, so part of the tablet gap could be a country or history gap.

For a real person, this could mean being asked for a code more often just because they live abroad or use a tablet. Infrequent users may be affected too: Wiefling et al. (2022, p. 14) found that people who logged in less than monthly were asked to re-authenticate much more than daily users. My test did not show this: with C, short users were asked less often (5.1%) than regular ones (6.1%).

The data has no age, gender or disability, so I cannot check fairness for them. Country and device only describe where a login came from. They are not nationality or identity. The data is also artificial (das-group, 2022), and some "false" alarms could be attacks that nobody marked.

### Accessibility and inclusion

A second step, such as a code by phone or email, is easy for many people. It can lock out someone with no second device, a poor signal or difficulty reading and typing a code in time. I expect shared computers and assistive tools to make logins look unusual, but the data cannot show either, so this is untested.

A live service should therefore offer more than one way to pass the check, including one that needs no phone. A failed score should ask for proof, never block the account by itself.

### Ethical implications: privacy and the right to contest

The system builds a profile of where, when and on what each person logs in. That is monitoring, even when the aim is protection. My sample holds no IP address, and users are renumbered. A live service should also say what it records, use it only for security, limit who can read it and delete old history. There is a trade-off here: Wiefling et al. (2022, p. 17) advise keeping 6 to 12 months of history to block many attackers.

A person also needs a way to say "this was me". The service should give a plain reason, offer another way in and let a human review repeated alarms. The prototype only names the clue the network copied worst. That is not always useful: for 20% of C's false alarms (with one shared alarm line) it was the length of the past, which a user cannot act on.

*Table 2. Ways to reduce the harm.*

| Measure | In the prototype? |
|---|---|
| Separate alarm lines for short and long histories | Yes, but gaps remain |
| False alarms measured by group | Yes, once, not watched over time |
| A reason for each alarm | Only a clue name |
| Alarm lines by device or country, as Vovk (2012, pp. 5-6) does by category | No. Too few logins in some groups could make them unsteady |
| Trusted device, other ways to verify, appeal and human review | No |
| Limit on how long history is kept | No |

## Sustainability

### Computational resource analysis

*Table 3. Time on one processor core, middle of five runs. Energy is an estimate.*

| Step | Time | Energy estimate |
|---|---|---|
| Train autoencoder A / B / C | 13.4 / 9.2 / 15.5 s | 134 / 92 / 155 J |
| Train logistic regression | 0.131 s | 1.3 J |
| Train k-means (chosen number of groups) | 0.054 s | 0.54 J |
| Make clues for 55,081 logins | 0.394 s | 3.9 J |
| Score them with autoencoder C | 0.0044 s | 0.044 J |
| Score them with logistic regression | 0.0017 s | 0.017 J |

I did not measure energy. I multiplied the seconds by an assumed 10 watts for one busy core. That figure is my own, with no source, so only the rough size matters.

One training is cheap, but building the system costs more. Tuning took 112 tries, 108 of them autoencoder trainings. The whole tuning run took 268 s with several trainings side by side. One after another on one core, at the final training times, it would be about 23 minutes, or 14,000 J. That is only a rough guess, because the tried networks differed in size. Earlier trial runs are not counted. Five seeds meant five trainings of each version, roughly 200 s in total, against about 38 s for one of each. The full run of the code from a fresh copy took 6 minutes 50 seconds.

Settings matter as well. A wrong thread setting left idle threads spinning, and a small training took 9.0 s instead of 1.5 s, with the same loss.

### Data storage requirements

The raw file is 9,052,907,531 bytes (about 9 GB). My sample is 3,521,629 bytes (about 3.5 MB), and `settings.json` is 604 bytes. The network is tiny: by my count, version C has 890 weights and biases, a few kilobytes.

### Cost in a live service

For each login, a service would look up the user's past, make the clues and run the network once. In one large batch, clues and scoring took about 7 microseconds per login. Scoring one login at a time, with database and network delays, was not measured and would be slower. The history lookup is likely to matter more than the model: Wiefling et al. (2022, pp. 4, 20) cut scoring time from about 5.6 s to 0.2 s with hash tables. Every false alarm also costs a message and the user's time.

### Reducing the environmental impact

On this evidence it is hard to justify. Logistic regression trained in 0.131 s, over 100 times faster than autoencoder C, and caught more simulated attacks of each type. It had seen attacks built like the test ones, so the comparison favours it. I also did not check its false alarms by group, so I cannot say it is fairer.

To cut the impact in real use, I would:

- start with the simplest score that works, and keep the autoencoder only if it proves its extra cost;
- retrain on a schedule, not at every login;
- tune with fewer combinations and stop early;
- keep a small count of each user's past values, not every raw login, and delete old history;
- set the thread count correctly and use one core for small models.

The prototype already uses a small network, early stopping and one core. The other steps are not built.

## References (Part E)

- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Jesus, S., Pombal, J., Alves, D., Cruz, A.F., Saleiro, P., Ribeiro, R.P., Gama, J. and Bizarro, P. (2022) 'Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation', in *Advances in Neural Information Processing Systems*, 35, pp. 33563-33575.
- Vovk, V. (2012) 'Conditional validity of inductive conformal predictors', *Proceedings of the Asian Conference on Machine Learning*, PMLR 25, pp. 475-490. Available at: http://proceedings.mlr.press/v25/vovk12/vovk12.pdf (Accessed: 29 December 2026).
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.

<!--
Page numbers for Jesus et al. and Wiefling et al. are PDF pages of the copies read.
Jesus et al. (2022): volume and pages come from a web search summary (sources.md). Check before submitting.
-->
