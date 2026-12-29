# Part B: Compare and evaluate AI techniques

## Goal

The goal is to spot account takeover, where someone logs in with a stolen password, by scoring how surprising each login is. A login is compared with three kinds of normal: what everyone does, what this user has done before, and what users with similar habits do.

The question is whether knowing the user, and then knowing similar users, catches more takeovers than knowing only everyone, at the same number of false alarms. A technique must work with login records, cope with very few confirmed takeovers, and give a score that can rank logins and explain an alarm.

The three techniques are an autoencoder (a neural network), k-means (clustering) and logistic regression (regression). All three are module techniques. A "clue" below means one input number, such as how unusual the country is for this user. "Caught" means the share of attacks caught when about 5% of normal logins raise an alarm, for users with five or more training logins, averaged over five runs.

## 1. Autoencoder

**How it works.** An autoencoder is a neural network trained to copy its input to its output, through an encoder and a decoder (Goodfellow et al., 2016, p. 499). A narrow middle layer forces it to keep the most important features (p. 500). After training on normal records, a badly copied record is treated as unusual.

**Used elsewhere.** Fuentes et al. (2025, pp. 7-8, 10-11) trained autoencoders on staff activity logs from a financial institution, with inputs such as failed logins. They caught "close to 100%" of real attacks, but say there were too few to make this informative. On public card data, Nguyen and An (2026, p. 10) caught 0.76 of frauds by checking 1% of transactions, yet only 0.074 of the alarms were fraud.

**Input and output.** Here the input is the clues of one login. The output is a rebuilt copy. The average squared mistake is the surprise score, and the mistake on each clue shows what caused it.

**Strengths.** Training needs no attack examples. The mistakes help to explain an alarm, although this may not be enough for harder cases (Fuentes et al., 2025, p. 14).

**Weaknesses.** It can rebuild anomalies well, so a low score does not prove that a login is safe (Bouman and Heskes, 2025, p. 1; their tests used synthetic data and digit images). Rare but genuine behaviour can raise false alarms (Le Borgne et al., 2022, 'Autoencoders').

**How it did here.** I built three versions: A knows everyone, B adds this user, and C adds similar users. The answer to my question was no: by a rule fixed before training, neither B nor C beat A. On simulated naive attacks (only the password is known) C caught 0.904 against 0.473 for A. On targeted attacks (the country and device are also known) B caught only 0.069 and C 0.222, against 0.412 for A. My guess, not tested, is that the network copies clues such as "new browser" so well that a changed value adds little to the score.

## 2. K-means clustering

**How it works.** K-means splits records into a chosen number of groups, k. It places each record with its nearest group centre, moves each centre to the middle of its records, and repeats.

**Used elsewhere.** Carcillo et al. (2021, pp. 6-7, 9, 11) grouped cardholders by spending behaviour in 76 million real card transactions, then scored how odd each transaction was inside its group. The result was mixed: adding all the cluster scores to a supervised model made it worse, while adding one helped one measure but not the precision of the top 100 alerts (pp. 13, 17). Sasikumar and Nagarajan (2026, pp. 5-6) used k-means on the same login dataset as mine, but only to set risk thresholds. Carminati et al. (2015, p. 11) compared bank customers with few transactions with similar customers, using a different method, DBSCAN.

**Input and output.** My input is one row per user: the share of logins on a mobile, how many countries, networks and systems were seen, and logins per week. Only earlier logins count. The output is a group number. From it I make one clue, the group ratio: how much less usual this login's values are among similar users than among everyone.

**Strengths.** It needs no labels, is simple to interpret and runs fast on large data (Carcillo et al., 2021, p. 7).

**Weaknesses.** k must be set in advance and the result can depend on the starting centres (scikit-learn developers, no date a, section 2.3.2). It returns k groups even when no real groups exist (Schubert, 2023, p. 1), and suits inputs that are continuous and similar in scale (p. 5).

**How it did here.** It learned from 19,646 user profiles. The Calinski-Harabasz score (how well separated the groups are) picked k = 7, but only narrowly over 6. A second score, the silhouette, clearly preferred 2. So I treat the groups as a rough summary. Version C caught more than B on average on all three simulated attack types, but not by enough to pass my rule. K-means gives no takeover score itself, so it supports a scoring model and cannot replace one.

## 3. Logistic regression

**How it works.** Logistic regression is supervised: it learns from records labelled as attack or normal. It gives each input a weight, adds them up and turns the total into a probability (scikit-learn developers, no date b, 'Logistic regression').

**Used elsewhere.** On LinkedIn logins, Freeman et al. (2016, p. 11) found that a score without labels caught 75% of real takeovers when 10% of genuine logins were wrongly flagged. Weighting the same features with logistic regression, trained on labelled takeovers, raised this to 89%. Rare fraud can undo such gains: Manorom et al. (2024, pp. 3-4) reached 99.82% accuracy but caught no fraud, with only 27 frauds in 19,964 transactions.

**Input and output.** My input is the clues of version C plus a label. The labels are normal training logins and attacks that I simulated in the training months. The output is a score for each login, which can be turned into a probability.

**Strengths.** It is simple and quick to train. Its total is a sum, so the push from each clue can be listed.

**Weaknesses.** It needs attack examples. LinkedIn's came from a team that investigated reports by hand (Freeman et al., 2016, p. 8). My data file has only 141 marked takeovers. It can also "sharply underestimate the probability of rare events" (King and Zeng, 2001, p. 137). As a linear model it may miss patterns that depend on several clues together; on simulated card data, random forest had better average precision (Le Borgne et al., 2022, 'Baseline fraud detection system').

**How it did here.** It caught 0.991 of naive, 0.734 of VPN (password and country known) and 0.664 of targeted simulated attacks, more than every autoencoder version on each. This comparison is not fair: it had seen attacks built like the test attacks. On the 34 marked takeovers in the test months it caught 0.559, while C averaged 0.576. That is too few cases to separate them. One clue with no model, how unusual the network is for this user, caught 0.991, 0.696 and 0.675, but only 0.235 of the marked takeovers.

## Comparison

The set-up ratings are my own judgement. Times are the middle of five runs on one processor core. Catch rates for simulated attacks are listed as naive / VPN / targeted.

*Table 1. The three techniques compared.*

| | Autoencoder | K-means clustering | Logistic regression |
|---|---|---|---|
| **Input** | Clues of one login | Habits of one user | Clues of one login, plus a label |
| **Data availability** | Good: trains on normal logins | Good: no labels, but users with few logins give weak evidence | Weak: needs attack examples; I had to simulate them |
| **Time to set up** | Medium: clues, scaling, network size | Low to medium: profile and choice of k | Low once clues exist, but the examples must be made |
| **Time to train** | 10.8 to 17.9 s by version | 0.055 s (chosen k only) | 0.134 s |
| **Time to score 55,081 logins** | 0.0041 s (version C) | 0.0018 s | 0.0017 s |
| **Output** | Surprise score and a mistake per clue | Group number | Attack score or probability |
| **Main strength** | No attack examples in training | Finds users with similar habits | Quick, caught most simulated attacks |
| **Main weakness** | Can copy attacks well | Groups may not be real | Only shown the attacks it is given |
| **Caught, simulated** | C: 0.904 / 0.419 / 0.222 | No score of its own | 0.991 / 0.734 / 0.664 |
| **Caught, marked takeovers** | C: 0.576 | No score of its own | 0.559 |

The scoring times assume the clues are ready. Making them for the same logins took another 0.396 s.

## Choice for Part C

**Chosen technique.** I implement the autoencoder, with k-means supplying the peer groups in version C. I chose it before any model was trained, for two reasons. First, it trains without attack examples, and a real service has very few. Second, it gives a reason for each alarm. It also let me add user and group knowledge step by step, a comparison that Carcillo et al. (2021, pp. 5-6) had already made on card fraud.

**What the results say about that choice.** It was not the best detector. All three versions caught fewer simulated attacks of each type, on average, than logistic regression or the network clue alone. Part of logistic regression's lead may come from having seen similar attacks, but the network clue learned from none. The first reason is also weaker than it looks: training uses no attacks, but I used simulated ones to choose the network size and learning rate. The second is not unique, because logistic regression can list what pushed its score.

I keep the autoencoder as the technique studied here, but I would not recommend it over the simpler scores on this evidence. If a service had good examples of the attacks it fears, logistic regression would be my first choice. These results come from artificial data and simulated attacks, so they may not hold for a live service.

**Making categories usable.** Wiefling et al. (2022, p. 5) rejected machine learning outlier detection on part of their login data for four reasons, so my design has to answer them. For each value, such as a browser, I take its share among everyone divided by its share for this user, an idea from Freeman et al. (2016, p. 3). I blend the user's share with everyone's share using the m-estimate (Zadrozny and Elkan, 2001, p. 2), with m = 2, my own choice. A never-used value then scores high however rare it is for others.

*Table 2. Reasons for rejecting outlier detection, and my answer.*

| Reason (Wiefling et al., 2022, p. 5) | My answer | Answered? |
|---|---|---|
| Features are categories, and one-hot encoding (a yes/no column per value) was inaccurate | Each value becomes a number | Partly: the number does not say which value it was |
| Too little data for the average user | One model is trained on all users, and short histories are blended with everyone | Partly: version B still did badly on targeted attacks |
| No link between global and personal frequencies | Each ratio compares the two directly | Yes, by design |
| Retraining at each login was slow | One shared model; only the user's counts change | Partly: scoring is fast, but habits change and I did not test retraining |

## An extra rival: the Freeman score

The Freeman score is not a module technique and is not one of my three. I added it because it is a known login risk score that needs no attack labels: Wiefling et al. (2022, p. 6) report that Google, Amazon and LinkedIn used this kind of model and "probably still use it in some form". My version is weaker than LinkedIn's, which also used reputation scores for addresses and browsers (Freeman et al., 2016, p. 9). I have no such data, so I treat those attack terms as equal for every login. I also left out how often each user logs in. It caught 0.028 / 0.197 / 0.002 of the simulated attacks and none of the marked takeovers. Of versions B and C, only C beat it by my rule. This says nothing about LinkedIn's full system.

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
- Zadrozny, B. and Elkan, C. (2001) 'Obtaining calibrated probability estimates from decision trees and naive Bayesian classifiers', *Proceedings of the 18th International Conference on Machine Learning*, pp. 609-616. Available at: https://cseweb.ucsd.edu/~elkan/calibrated.pdf (Accessed: 29 December 2026).

<!--
References with details not confirmed at the source (from sources.md). Check before submitting.
- Carcillo et al. (2021): journal, volume, pages, year and DOI come from search results only.
- Carminati et al. (2015): volume, pages and DOI come from a web search summary. Author order too: the preprint lists Zanero before Epifani.
- Goodfellow et al. (2016): year and publisher were not read on the page.
- King and Zeng (2001): volume, issue and DOI come from a search result only.
- Schubert (2023): volume, issue, pages and DOI come from search results only.
- scikit-learn developers (no date a, b): documentation version not identified.
- Nguyen and An (2026) and Bouman and Heskes (2025): preprints.
-->
