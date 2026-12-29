# Part B: Compare and evaluate AI techniques

## Goal

The goal is to spot account takeover, where someone logs in with a stolen password. The project does this by scoring how surprising each login is. A login is compared with three kinds of normal: what everyone does, what this user has done before, and what users with similar habits do.

The question to answer is whether personal clues and group clues catch more takeovers, with fewer false alarms, than a model that only knows what is normal for everyone. A "clue" here means one input feature, such as how unusual the country is for this user. The project also asks whether the model beats the risk score of Freeman et al. (2016), an existing statistical method for scoring logins.

A useful technique must therefore work with login records, cope with very few confirmed takeovers, and give an output that can rank logins and explain an alarm. The three techniques below are judged against these needs.

## 1. Autoencoder

An autoencoder is a neural network trained to copy its input to its output, through an encoder and a decoder (Goodfellow et al., 2016, p. 499). A middle layer smaller than the input forces it to keep the most important features (Goodfellow et al., 2016, p. 500). When it is trained on normal records, a badly rebuilt record is treated as unusual.

Fuentes et al. (2025, pp. 7-8, 10) trained autoencoders on one year of real staff activity logs from a financial institution. The inputs included login counts and failed logins. The share of real attacks caught was "close to 100%", but there were very few attacks, and the authors say this made the result less informative (p. 11). In a preprint, Nguyen and An (2026, pp. 9-10) tested a plain autoencoder on public card data. With a review budget of 1% of transactions, it caught 0.76 of the frauds, but only 0.074 of its alarms were fraud. The test set held just 22 frauds.

The main strength is that training needs no takeover labels. A second advantage is that the error of each input helps to explain an alarm, although this may not be enough for harder cases (Fuentes et al., 2025, p. 14).

The main weakness is that an autoencoder can also rebuild anomalies well, so a low error does not prove that a login is safe (Bouman and Heskes, 2025, p. 1). Their evidence comes from synthetic data and digit images, not logins (pp. 6, 8). Another disadvantage is false alarms on genuine but rare behaviour (Le Borgne et al., 2022, 'Autoencoders').

In this project, the input is one row of numeric clues per login: shared, personal and group clues. The output is a rebuilt row. The total rebuild error is the surprise score, and the error of each clue shows what caused it.

Data availability is good, because normal logins are plentiful. Time to set up is medium, since the clues must be built and scaled and the network size chosen. No source reviewed gives a training time in seconds or minutes, so this will be measured: [TO FILL: measured time to train and score the autoencoder].

## 2. K-means clustering

K-means splits records into a chosen number of groups, k, by placing each record with its nearest group centre. This project uses it to form peer groups, meaning sets of users with similar login habits.

Carcillo et al. (2021, pp. 6-7, 9) used k-means to group cardholders by spending behaviour, then scored how odd each transaction was inside its group. They used 76 million real card transactions (p. 11). The gain was mixed. Adding all the cluster scores to a supervised model made it worse, while adding one improved one measure but not the precision of the top 100 alerts (pp. 13, 17). Sasikumar and Nagarajan (2026, pp. 5-6, 11) applied k-means to the same login dataset as this project, but to set risk thresholds, not to group users. Carminati et al. (2015, p. 11) support the peer-group idea for bank customers with few transactions. However, they used a different clustering method, DBSCAN, and synthetic frauds (p. 18).

The strengths are that k-means needs no labels, is simple to interpret and runs fast on large data (Carcillo et al., 2021, p. 7).

Its weaknesses are that k must be set in advance and that the result can depend on the starting centres (scikit-learn developers, no date a, section 2.3.2). It always returns k groups, even when no real groups exist (Schubert, 2023, p. 1). It also works badly when inputs have very different scales or are not continuous (Schubert, 2023, p. 5). Main device type is a category, so it is an awkward input.

The input is one row per user: number of devices, countries and networks, logins per week, and main device type. The output is a group label and a distance to the group centre. The label is used to give each login a group clue: how odd it is for that user's group.

Data availability is good, but users with few logins give weak evidence of their habits. Time to set up is low. The plan chooses k with the elbow and silhouette methods. Schubert (2023, pp. 1, 3) argues against the elbow and shows that silhouette can mislead, so each group will also be described in plain words to see whether it makes sense. Time to produce results is [TO FILL: measured time to run k-means].

## 3. Logistic regression

Logistic regression is a supervised technique, so it learns from records already labelled as takeover or normal. It gives each input a weight and combines them into a probability, which a threshold turns into a yes or no (scikit-learn developers, no date b, 'Logistic regression').

Freeman et al. (2016, p. 11) give the closest example, using LinkedIn logins. Their score without labels reached an AUC of 0.913 and caught 75% of takeovers when 10% of genuine logins were wrongly flagged. AUC measures how well a score ranks attacks above normal logins, where 1 is perfect. Weighting the same features with logistic regression, trained on labelled takeovers, raised these results to 0.955 and 89%. Rare fraud can undo this advantage. In Manorom et al. (2024, pp. 3-4), logistic regression reached 99.82% accuracy but caught no fraud. Only 27 of their 19,964 transactions were fraud.

Its strengths are speed, simplicity and a clear output. In one test on simulated card data, training on 67,240 transactions took 1.57 seconds (Le Borgne et al., 2022, 'Baseline fraud detection system').

Its main weakness here is the need for labels. LinkedIn's came from a team that investigated takeover reports by hand (Freeman et al., 2016, p. 8). It can also "sharply underestimate the probability of rare events" (King and Zeng, 2001, p. 137). As a linear model, it may miss patterns that depend on several clues together. On the same simulated card data, random forest had better average precision, 0.658 against 0.606 (Le Borgne et al., 2022, 'Baseline fraud detection system').

In this project, the input would be the same numeric clues as the autoencoder, plus a takeover label for each training login. The output is a takeover probability for each login.

Data availability is poor. The original data held only 87 identified takeovers among 12.5 million successful logins (Wiefling et al., 2022, p. 7). The number in the project sample is [TO FILL: count of takeover rows]. Time to set up is low once the clues and labels exist. Training should take seconds, but the published time comes from different data and a different machine: [TO FILL: measured time to train logistic regression]. It is therefore discussed here and used only as a quick baseline.

## Comparison

The set-up ratings (low or medium) and the expected order of run times are the project's own judgement, because no source reviewed gives a set-up time or compares all three run times. Run times will be measured on the project's own machine.

| | Autoencoder | K-means clustering | Logistic regression |
|---|---|---|---|
| **Data availability** | Good: needs normal logins only | Good: needs no labels, but users with few logins give weak evidence | Poor: needs labelled takeovers, and the original data had only 87 |
| **Time to set up** | Medium | Low | Low, once the clues and labels exist |
| **Time to produce results** | Expected longest, as it trains over many passes. [TO FILL: measured time] | Expected short: "one of the fastest clustering methods" (Schubert, 2023, p. 1). [TO FILL: measured time] | Expected seconds, based on the published test above. [TO FILL: measured time] |
| **Output** | Surprise score, plus an error for each clue | Group label and distance to the group centre | Takeover probability |
| **Main strength** | Learns normal behaviour without takeover labels | Simple, fast way to find users with similar habits | Quick, with a clear output |
| **Main weakness** | Can rebuild some anomalies well and miss them | Always returns k groups, even if none are real | Needs labelled takeovers, and can underestimate rare events |
| **Role in this project** | Built: main model | Built: peer groups and the group clue | Discussed: quick baseline |

The comparison shows that the techniques do different jobs. The autoencoder and logistic regression both score logins, so they are direct alternatives. K-means groups users, so it supports the scoring model and does not replace it.

## Choice for Part C

**Chosen technique.** The autoencoder is chosen as the main model, with k-means supplying the peer groups. Both are module techniques. There are three reasons:

1. **Data.** The 87 takeovers in the original data are too few to train a supervised model with confidence. The autoencoder learns from normal logins, and k-means needs no labels.
2. **Output.** The autoencoder gives an error for each clue. An alarm can then be explained, for example as "new country and new network". K-means alone gives no direct takeover score.
3. **Fit with the question.** The same model can be trained with shared clues only (version A), then with personal clues added (B), then with group clues added (C). This shows what each kind of clue contributes. Carcillo et al. (2021, pp. 5-6) made a similar comparison on card fraud, so the comparison itself is not new. The project applies it to public login data, with one label-free model.

The cost is a longer set-up than logistic regression.

**Making categories usable.** Wiefling et al. (2022, p. 5) tested machine learning outlier detection on part of their login data and rejected it for four reasons. This is a direct argument against the chosen approach, so the design has to respond to it.

Values such as browser and country are categories with no order. The project turns each one into a ratio based on Freeman et al. (2016, p. 3): how common the value is for everyone, divided by how common it is for this user. A high ratio means that the value is much more common among everyone than it is for this user. A value the user has never used gets a small smoothed probability instead of zero (Freeman et al., 2016, p. 4). The autoencoder then receives numbers with a meaningful order. The ratio has a limit: a new value that is also rare for everyone can still get a low ratio. The shared clues and the new-for-this-user flags are kept beside it for this reason.

| Reason for rejection (Wiefling et al., 2022, p. 5) | Response in this design | Answered? |
|---|---|---|
| Features are categories, and one-hot encoding (a yes/no column for each value) was also inaccurate | Ratios replace the raw categories in the personal clues | Largely, but a ratio does not show which value was used, and it can be low for a new, rare value |
| Too little data for the average user, while models without the user's own history missed most outliers | One model is trained on all users, but the personal clues already compare each login with that user's past | Partly: version A has no personal clues, so it may repeat this problem, and a ratio built from very few logins is still uncertain |
| No link between global and personal frequencies | Each ratio directly compares the two | Yes, by design |
| Retraining at each login was slow | One shared model is not retrained at each login; only the user's counts change | Partly: scoring time must be measured, and the model will still need retraining as habits change |

These are design arguments, not results. Part C must test whether the ratios work in practice.

**What could go wrong, and how it is checked.**

- **Takeovers may be rebuilt well.** Results are reported separately for four attacker types. Three are simulated, and the fourth uses the takeover rows in the dataset. Simple tests also check that normal logins rebuild better than shuffled ones, and that a naive attacker ranks above a normal login.
- **Genuine but rare logins may raise alarms.** The project measures the catch rate at 5% false alarms, and how often real users would be asked for an extra check.
- **Group clues may add nothing.** That group clues help new users most is this project's hypothesis, not a published finding. Carcillo et al. (2021, p. 10) kept only cards with at least 10 training transactions, so their study cannot support it. Freeman et al. (2016, p. 12) found that compromised accounts with fewer than eight past logins were only slightly less likely to be caught, so any gain may be small. Versions B and C are compared for new and long-time users separately.
- **The data may not reflect live logins.** The released dataset is a synthesised copy that "resembles the statistical properties" of the original (Wiefling et al., 2022, p. 4). Results will show how the method behaves on this data, not how it would perform in a live service.

**Why the Freeman score is added.** The Freeman score is not a module technique. The coursework brief (pp. 2-3) allows other techniques as additions if they are justified. It has two uses here. First, it is an industry-style baseline: Wiefling et al. (2022, p. 6) report that Google, Amazon and LinkedIn used this kind of model and "probably still use it in some form". Its label-free version is the closest comparison, because the autoencoder also trains without takeover labels. However, LinkedIn's version also used reputation scores for IP addresses and user agents (Freeman et al., 2016, p. 9), so its published results are not a target here. [TO FILL: how the baseline sets these attack terms]. Second, it is the source of the ratios. It is not the project's main technique. If the autoencoder does not beat it, the simpler score would be the better choice, and the report will say so.

## References (Part B)

Page numbers for Bouman and Heskes, Carcillo et al., Carminati et al., Fuentes et al., Nguyen and An, and Schubert refer to the preprint or author manuscript that was read, not the journal pages.

- Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864. Available at: https://arxiv.org/abs/2501.13864 (Accessed: 28 December 2026).
- Carcillo, F., Le Borgne, Y.-A., Caelen, O., Kessaci, Y., Oblé, F. and Bontempi, G. (2021) 'Combining unsupervised and supervised learning in credit card fraud detection', *Information Sciences*, 557, pp. 317-331. doi: 10.1016/j.ins.2019.05.042.
- Carminati, M., Caron, R., Maggi, F., Epifani, I. and Zanero, S. (2015) 'BankSealer: A decision support system for online banking fraud analysis and investigation', *Computers & Security*, 53, pp. 175-186. doi: 10.1016/j.cose.2015.04.002.
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Fuentes, J., Ortega-Fernández, I., Villanueva, N.M. and Sestelo, M. (2025) 'Cybersecurity threat detection based on a UEBA framework using Deep Autoencoders', *AIMS Mathematics*, 10(10), pp. 23496-23517. doi: 10.3934/math.20251043.
- Goodfellow, I., Bengio, Y. and Courville, A. (2016) *Deep Learning*. MIT Press, ch. 14. Available at: https://www.deeplearningbook.org/contents/autoencoders.html (Accessed: 28 December 2026).
- King, G. and Zeng, L. (2001) 'Logistic Regression in Rare Events Data', *Political Analysis*, 9(2), pp. 137-163. doi: 10.1093/oxfordjournals.pan.a004868.
- Le Borgne, Y.-A., Siblini, W., Lebichot, B. and Bontempi, G. (2022) *Reproducible Machine Learning for Credit Card Fraud Detection - Practical Handbook*. Université Libre de Bruxelles. Available at: https://fraud-detection-handbook.github.io/fraud-detection-handbook/ (Accessed: 28 December 2026).
- Manorom, P., Detthamrong, U. and Chansanam, W. (2024) 'Comparative Assessment of Fraudulent Financial Transactions using the Machine Learning Algorithms Decision Tree, Logistic Regression, Naïve Bayes, K-Nearest Neighbor, and Random Forest', *Engineering, Technology & Applied Science Research*, 14(4), pp. 15676-15680. doi: 10.48084/etasr.7774.
- Nguyen, H.N. and An, L.T.T. (2026) 'Unsupervised LSTM-Autoencoder for Credit Card Fraud Screening under a Fixed Review Budget', *arXiv*, 2612.23676. Available at: https://arxiv.org/abs/2612.23676 (Accessed: 28 December 2026).
- Sasikumar, K. and Nagarajan, S. (2026) 'A hybrid machine learning and explainable AI framework for optimizing risk-based authentication', *PLOS ONE*, 21(5), e0349095. doi: 10.1371/journal.pone.0349095.
- Schubert, E. (2023) 'Stop using the elbow criterion for k-means and how to choose the number of clusters instead', *ACM SIGKDD Explorations Newsletter*, 25(1), pp. 36-42. doi: 10.1145/3606274.3606278.
- scikit-learn developers (no date a) 'Clustering', *scikit-learn documentation*. Available at: https://scikit-learn.org/stable/modules/clustering.html (Accessed: 28 December 2026).
- scikit-learn developers (no date b) 'Linear Models', *scikit-learn documentation*. Available at: https://scikit-learn.org/stable/modules/linear_model.html (Accessed: 28 December 2026).
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.

<!--
References with details not confirmed at the source (from sources.md). Check before submitting.
- Carcillo et al. (2021): journal, volume, pages, year and DOI come from search results only.
- Carminati et al. (2015): volume, pages and DOI come from a web search summary. Author order too: the preprint lists Zanero before Epifani.
- Goodfellow et al. (2016): year and publisher were not read on the page.
- King and Zeng (2001): volume, issue and DOI come from a search result only.
- Schubert (2023): volume, issue, pages and DOI come from search results only.
- scikit-learn developers (no date a, b): documentation version not identified.
- Nguyen and An (2026) and Bouman and Heskes (2025): preprints.
The coursework brief is named in the text but has no entry, because sources.md gives none.
-->
