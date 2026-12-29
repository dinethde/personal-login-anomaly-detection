# Part C: Implementation

My question is this. Does a model that knows the **user** catch more account takeovers than a model that only knows **everyone**, when both raise the same number of false alarms? Does knowing **similar users** help further?

[Student to confirm: this domain and these techniques differ from those of my final year project.]

## (a) System diagram

Figure 1 shows how the parts work together. It has two paths: learning from the training months, and judging one login in the test months. The numbers of the boxes are not those of the steps in Table 2.

![Figure 1. How the parts work together](diagram.png)

*Figure 1. From the raw logins to an alarm, a reason and the results.*

The top row prepares the data and builds the simulated attacks. The blue row learns: it makes clues, groups similar users, trains the models and sets the alarm lines. Only logistic regression, a rival, learns from attacks. The orange row judges a login with what was learnt, plus that user's earlier logins. The simpler rivals judge the same logins, so that the comparison is like for like.

## (b) Input data and preprocessing

### Where the data comes from

The input is a log of events: one row for each login attempt, with a time and a user. Read in time order, it gives each user a history. It is the public RBA dataset (das-group, 2022). RBA means risk-based authentication: asking for more proof only when a login looks risky. It is shared under the CC BY 4.0 licence, and Wiefling et al. (2022) must be cited.

The data comes from a single sign-on service in Norway, where one account opens several services (Wiefling et al., 2022, pp. 6-7). The released values are artificial, but the probabilities of the categorical values match the original logins (das-group, 2022). So nothing here proves what would happen to real accounts.

I counted the file myself, and it differs from its descriptions in two places. It holds 31,269,264 rows, although its repository says more than 33 million. It marks 141 account takeovers, while the paper reports 87 in the original data (Wiefling et al., 2022, p. 7). I use what the file holds.

### The format

The raw data is one CSV file of about 9 GB. Times are text, such as `2020-02-03 12:43:30.772`. My sample keeps the columns in Table 1 and is saved as a compressed CSV of about 3.5 MB, which is stored inside the notebook.

*Table 1. The columns of the sample.*

| Column | Format | What it is used for |
|---|---|---|
| time | Date and time, to the millisecond | Order, split, hour and weekday |
| user | Whole number (renumbered) | Links a user's logins |
| country | Two-letter code | Clue |
| network | Network number (ASN) | Clue, treated as a name, not a quantity |
| browser, system | Text with a version | Clue |
| device | mobile, desktop, tablet, bot or unknown | Clue |
| successful, attack_ip, takeover | 0 or 1 | Choosing rows; never a clue |
| group | Text | How the row was sampled |

I left out the round-trip time (the network delay), because it is empty in 96% of rows. It was also assigned at random among users in the same location (das-group, 2022). Cities and regions do not keep their real relations, so I did not use them either.

The sample has 290,105 rows, well above the 1,000 data points required. Of these, 274,105 are successful logins and takeover rows from 25,138 users. The other 16,000 are failed logins from known attack addresses, used to build simulated attacks. The users are:

- 20,000 random **regular** users, with five or more normal logins in the training months;
- 5,000 random **short** users, with fewer, or who first appear later;
- all 138 users with a marked takeover.

A **short user** has fewer than five normal training logins. This is not the same as a **short past**, which means fewer than 8 logins before the one being judged.

Keeping only some users, but all their successful logins, matters: a random sample of rows would break the histories. Only the training months decide who is regular. My first version also counted later logins, which would have favoured steady, predictable users. Regular users are over-represented on purpose, so a result for all users is weighed back to the sizes in the full file.

### Preprocessing

*Table 2. Preprocessing, in order.*

| Step | What the code does | Why |
|---|---|---|
| 1. Sample | Reads the large file in parts and writes the small sample | 9 GB does not fit in memory |
| 2. Clean names | `Chrome 73.0.3654` becomes `Chrome`, and the same for systems | An update should not look like a new browser |
| 3. Fill gaps | An empty device becomes `unknown`; empty text is not read as missing | `NA` is the code for Namibia |
| 4. Drop a row | Removes the one takeover row that was not successful | Nobody got in |
| 5. Split by time | Training 3 February to 31 August 2020, one week left out, testing 8 September to 30 November | A model must judge logins later than those it learnt from |
| 6. Mark normal | Successful, not from an attack address, not a marked takeover | The model should learn normal behaviour only |
| 7. Keep users aside | 10% of the random users: half to stop training and tune, half to set the alarm lines | These choices need users the model did not learn from |
| 8. Make clues | 22 numbers for each login (Table 3) | A network needs numbers |
| 9. Scale | Takes away the average and divides by the spread, using only the logins the model learns from | Large numbers must not count for more |

I stop at 30 November because the file marks no takeover after 23 November. The empty week keeps near-identical logins from falling on both sides of the cut, since the published times contain some randomness (das-group, 2022). Carcillo et al. (2021, p. 11) also split card data by time with a one-week gap.

### From a login to clues

A country or browser is not a number. I replace each value by how unusual it is, for three different points of view.

*Table 3. The three kinds of clue.*

| Kind | Question | Clues |
|---|---|---|
| Shared (9) | How rare is this for everyone? | Surprise, -ln(share), for five values; hour and weekday on a circle |
| Personal (12) | How unusual is it for this user? | Five ratios, five "new for this user" flags, length of the past, a burst of logins in the last day |
| Group (1) | How unusual is it for similar users? | One ratio, added over the five values |

**The blend.** A user with three logins has no reliable habits yet. So I start each user from everyone's share, P, and move towards their own count, c out of N logins: (c + m x P) / (N + m). This is a published method, the m-estimate (Zadrozny and Elkan, 2001, p. 2). The value m = 2 is my own choice; no source I read recommends it. The personal clue is ln(P divided by this blend). Below zero means usual for this user.

For a made-up example, take a user with 18 logins, all on Firefox. If 40% of everyone uses Chrome, a first Chrome login gets ln 10, about 2.3. Any value the user has never had gets the same ratio, however rare it is. This avoids a fault of the Freeman-style ratio, where a new value that is rare for everyone can look safe. The rarity is then carried by the shared clue. With no past, every personal clue is zero, which means "cannot tell" rather than "everything is new".

**Similar users.** K-means groups users by five numbers: the share of logins on a mobile, the counts of different countries, networks and systems, and logins per week. I fixed the Calinski-Harabasz score (how far apart the groups are, compared with how spread out each one is) as the rule for the number of groups, as Schubert (2023, pp. 5-6) lists it among better choices than the elbow. It picked seven, but the neighbouring values score almost the same, and a second measure, the silhouette (whether a user is nearer to its own group than to the next one), prefers two. So I treat the groups as a rough summary, not as real types of person. For the group clue, the user's own logins are taken out of the group's counts. Otherwise a login would be compared with a table that already held it.

**No looking ahead.** A user's past, and their group, come only from successful logins strictly before the one being judged. The shares, groups and scaling come from training-month logins only. The past uses no takeover labels, as a real service would not have them in time. The cost is that a successful takeover becomes part of the history.

## (c) The prototype

The notebook sections below load the data, build the clues, form the groups, train the models, simulate attacks, compare and test. This part explains the choices.

### The autoencoder

An autoencoder is a network trained to copy its input through a narrow middle layer (Goodfellow et al., 2016, pp. 499-500). It learns from normal logins only, so it needs no examples of takeovers. A login that it copies badly gets a high score. The clue copied worst can be shown as the reason. The weakness is that a strange login can still be copied well (Bouman and Heskes, 2025, p. 1).

I train three versions, to see what each kind of knowledge adds. A has the shared clues, B adds the personal ones, and C adds the group clue. The layers are inputs, 16, middle, 16 and inputs.

*Table 4. The settings of the three versions.*

| Version | Inputs | Middle layer | Learning rate |
|---|---|---|---|
| A | 9 | 2 | 0.001 |
| B | 21 | 8 | 0.003 |
| C | 22 | 4 | 0.001 |

A network with too much room can copy without learning anything useful (Goodfellow et al., 2016, p. 501). I therefore tuned the middle size, the learning rate (how big each correction is) and the patience (how many rounds to wait without improvement): 12 combinations for each version. Each was tried with three seeds, the starting numbers for the random choices, on the training months only. Training uses batches of 256 and stops when the error on kept-aside users has not improved for five rounds, or after 120 rounds.

The tuning was judged with **simulated attacks** on kept-aside training logins. So the network never learns from an attack, but attacks did help to choose its size. The settings were then locked before the test months were scored.

### Two alarm lines

A score needs a line. Each line is the score that 5% of kept-aside normal logins exceed. Fuentes et al. (2025, p. 9) also set theirs at the 95th percentile. I use one line for fewer than 8 earlier logins and another for 8 or more, because one shared line could give one kind more than its share of false alarms. Vovk (2012, pp. 5-6) supports a separate line for each category. The cut at 8 is my own choice, and later months need not give exactly 5%.

### Attackers and rivals

The marked takeovers are too few to compare models alone, so I add **simulated attacks**, following the attacker types of Wiefling et al. (2022, p. 9). Each starts from a failed login in the file, from an attack address, and gets a victim and a later time.

*Table 5. The four attacker types.*

| Attacker | Knows | How it is built |
|---|---|---|
| Naive (simulated) | The password | A random attack row, each network equally likely, because one network holds 65% of the rows |
| VPN (simulated) | Also the country | A row from the main country, with the browser, system and device of another user's login |
| Targeted (simulated) | Also the device | A row from the main country, with the victim's most used browser, system and device |
| Very targeted (marked takeovers) | Unknown to me | The takeover rows marked in the data; 34 fall in the test months |

There is one simulated attack of each type for every 100 normal logins of regular users. Marked takeovers are never added into the same number.

The rivals are the Freeman score, logistic regression and one clue on its own, the network ratio. My Freeman score is only part of the published one (Freeman et al., 2016, pp. 3-4), so it is weaker. I have no data for its attack terms, and I left out how often a user logs in, because it did worse with that term on the training months. Logistic regression learns from simulated attacks built like the test ones, which favours it. I added the single clue after seeing training-month results, because leaving it out would hide a strong and very cheap rival.

### Output

For each login the system gives a score, a yes or no from the alarm line, and the clue copied worst. In the notebook these become tables and charts: the choice of groups, training curves, the causes of alarms, attacks caught and precision-recall curves.

The main number is the share of attacks caught when 5% of normal logins raise an alarm. I fixed the test for success before training any model. On both VPN and targeted attacks, the worst of five seeds of version B (then C) must beat the best of five of version A. On naive attacks its average must not fall below A's by more than A's own spread. If it fails, the answer is no.

## References (Part C)

Page numbers in the citations refer to the PDF copies read, which are sometimes preprints, so they may differ from the published page numbers.

- Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864. Available at: https://arxiv.org/abs/2501.13864 (Accessed: 28 December 2026).
- Carcillo, F., Le Borgne, Y.-A., Caelen, O., Kessaci, Y., Oblé, F. and Bontempi, G. (2021) 'Combining unsupervised and supervised learning in credit card fraud detection', *Information Sciences*, 557, pp. 317-331. doi: 10.1016/j.ins.2019.05.042.
- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Fuentes, J., Ortega-Fernández, I., Villanueva, N.M. and Sestelo, M. (2025) 'Cybersecurity threat detection based on a UEBA framework using Deep Autoencoders', *AIMS Mathematics*, 10(10), pp. 23496-23517. doi: 10.3934/math.20251043.
- Goodfellow, I., Bengio, Y. and Courville, A. (2016) *Deep Learning*. MIT Press, ch. 14. Available at: https://www.deeplearningbook.org/contents/autoencoders.html (Accessed: 28 December 2026).
- Schubert, E. (2023) 'Stop using the elbow criterion for k-means and how to choose the number of clusters instead', *ACM SIGKDD Explorations Newsletter*, 25(1), pp. 36-42. doi: 10.1145/3606274.3606278.
- Vovk, V. (2012) 'Conditional validity of inductive conformal predictors', *Proceedings of the Asian Conference on Machine Learning*, PMLR 25, pp. 475-490. Available at: http://proceedings.mlr.press/v25/vovk12/vovk12.pdf (Accessed: 29 December 2026).
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.
- Zadrozny, B. and Elkan, C. (2001) 'Obtaining calibrated probability estimates from decision trees and naive Bayesian classifiers', *Proceedings of the 18th International Conference on Machine Learning*, pp. 609-616. Available at: https://cseweb.ucsd.edu/~elkan/calibrated.pdf (Accessed: 29 December 2026).
