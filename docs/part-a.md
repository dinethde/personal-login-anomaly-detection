# Part A: Application area review

The chosen domain is data mining, applied to login records. The problem is account takeover, where someone logs in with a stolen password. The service must then look for other warning signs. I also review payment fraud, where harmful cases are rare too.

## Learning from labelled fraud

In supervised learning, a model learns from records already marked as fraud or normal. Ali et al. (2022, p. 19) found that earlier financial fraud studies focused on supervised methods. They ask for more work on anomaly detection, which looks for unusual records.

Rare fraud makes accuracy misleading. Manorom et al. (2024, pp. 3-4) tested five models on simulated customers. Four reached at least 99.82% accuracy but caught none of the eight test frauds. Naive Bayes, with the lowest accuracy (94.14%), caught two. Eight frauds cannot rank models, but accuracy clearly hid the failure.

Hashemi et al. (2023, pp. 5, 8) gave the rare class more weight and reached a recall (the share of frauds caught) of 0.79 to 0.81 with boosting and voting models, but reported no unweighted comparison. Wei et al. (2013, pp. 23-24) show that a learned model can add to a bank's fixed rules, although they set its weights using test data.

## Learning what is normal

Other models need no fraud labels for training. Fuentes et al. (2025, pp. 7-10) trained autoencoders on one year of staff activity logs from a financial institution. An autoencoder is a neural network that learns to rebuild its input. Badly rebuilt records are treated as unusual. The models flagged 5.09% and 4.61% of test records against a 5% target (pp. 10-11). This shows a well-set alarm threshold, not that attacks were caught; there were very few known attacks (p. 11).

## Judging people against their own past

What is normal varies between people. Kovach and Ruggiero (2011, pp. 2-5) designed a banking system that uses each user's own behaviour, but gave no test results. Correa Bahnsen et al. (2016, pp. 6-8) give stronger evidence: features about past spending raised the money saved by 201% on average over raw features, on private data (p. 6).

Freeman et al. (2016, p. 3) apply this idea to logins. Their score compares how common a value, such as an IP address, is for everyone and for that user. On real LinkedIn logins and labelled real attacks, the label-free score caught 75% of takeover attempts at a 10% false-alarm rate. With logistic regression weights learned from labelled takeovers, it caught 89% (pp. 9, 11).

Wiefling et al. (2022, p. 6) tested this type of score on a Norwegian login service with 3.3 million users. Their strongest attacker type replayed 87 real takeovers (p. 9). One threshold setting blocked 78.16% of these attacks. With 12 past logins, users then had a median of six logins before an extra check (p. 11). However, the average user logged in only 3.8 times (p. 7). With four past logins, blocking 82.76% or more meant an extra check at every login (p. 10).

## Using peer groups

A peer group is a set of similar users. It may help when a user has little history. K-means is a common way to form groups: it splits records into k clusters around their centres. Carminati et al. (2015, p. 11) also score such customers using similar customers. For one type of synthetic bank-transfer fraud, 70% to 74% of cases against these customers were ranked correctly. For brand-new customers, compared with everyone instead, it was 3% to 7% (pp. 11, 17).

Carcillo et al. (2021, pp. 5-7) compare three views on card payments: everyone, one card, and a cluster of similar cardholders found with k-means. They call the cluster view the most promising (p. 20), but adding all the cluster scores to a supervised model made it worse. Adding one improved PR-AUC (defined below the table), but not precision among the top 100 cards (pp. 13, 17). Cards with fewer than 10 training transactions were removed (p. 10), so the study cannot show whether groups help new users. On the login data used in my project, Sasikumar and Nagarajan (2026, pp. 5-6, 11) applied k-means to set risk thresholds, not to group users.

## How fair the tests are

Different tests make results hard to compare. Hashemi et al. (2023, p. 7) split their data at random, as do Sasikumar and Nagarajan (2026, p. 7). This can train on later records and test on earlier ones. Jesus et al. (2022, p. 6) split by time and compare false alarms between age groups, although their data is synthetic (p. 5). Dal Pozzolo et al. (2015, pp. 3, 5) measure precision among the 100 riskiest transactions each day, to match what staff can check. I also split by time, and compare models at equal false-alarm shares.

## Comparison of approaches

| Approach | Example study | Data | Notable result | Main weakness |
|---|---|---|---|---|
| Supervised models with class weights | Hashemi et al. (2023) | Two days of card payments (p. 3) | Recall 0.79 to 0.81 for boosting and voting models (p. 8) | Random split, so not tested on later fraud (p. 7) |
| Model alongside bank rules | Wei et al. (2013) | Australian bank: 8,000,000 genuine transactions, 1,500 frauds (p. 23) | Caught a further 16.8% of all frauds, which the rules had missed (p. 24) | Private data; weights set using test data (p. 23) |
| Learning normal behaviour with autoencoders | Fuentes et al. (2025) | One year of real staff logs (pp. 7, 10) | Flagged 5.09% and 4.61% of records against a 5% target; not a detection rate (pp. 10-11) | Too few known attacks for standard measures (p. 17) |
| Personal login score | Freeman et al. (2016) | Real LinkedIn logins, one real botnet attack and confirmed compromised accounts (p. 9) | At 10% false alarms: 75% caught without labels (AUC 0.913), 89% with labels (AUC 0.955) (p. 11) | Labels may be unrepresentative; accounts with no history left out (p. 9) |
| Personal login score at large scale | Wiefling et al. (2022) | 31.3 million real login attempts (p. 7) | 78.16% of the strongest attackers blocked at one threshold, with 12 past logins and a median of six logins before an extra check (p. 11) | One country and service (p. 26); three of four attacker types simulated, the fourth only 87 cases (p. 9) |
| Personal and group profiles | Carminati et al. (2015) | Real bank data with synthetic frauds added (pp. 13, 18) | Customers with few transactions are also scored using similar customers (p. 11): 70% to 74% of one fraud type ranked correctly (p. 17) | Synthetic frauds; weak in some cases for brand-new users, who are compared with everyone (pp. 11, 17, 18) |
| Everyone, single-card and cluster views | Carcillo et al. (2021) | 76 million real card transactions, 0.36% fraud (p. 11) | One cluster score improved PR-AUC, but not top-100 card precision (p. 17) | Cards with little history removed (p. 10) |

AUC measures how well a score ranks attacks above normal logins (1 is perfect, 0.5 is guessing). PR-AUC is a similar measure based on precision and recall.

## What I take into my prototype

My goal is to find out whether knowing the user, and similar users, catches more takeovers without more false alarms. I take three module techniques into Part B:

- **Autoencoder** (a neural network), my main model. It learns from normal logins only.
- **K-means** (clustering), to form peer groups of users.
- **Logistic regression** (a supervised model), as a comparison. It learns from simulated attacks.

A version of the Freeman score, which is not a module technique, is an extra rival.

There is evidence against my choice. Wiefling et al. (2022, p. 5) tested machine learning outlier methods on some of their logins and rejected them. One reason was that login features are categories with no order, such as browser names. I turn them into numbers, partly with ratios like Freeman's. This may not answer their concern about too little data per user.

I use the public version of their dataset. It is artificial but follows real patterns: its authors state that the probabilities of the categorical values match the original logins (das-group, 2022). I counted 31,269,264 login attempts in the file, with 141 marked takeovers. These are too few to test on alone, so I also simulate attackers.

## Use of large language models

I used Claude, a large language model made by Anthropic, for much of this coursework.

- **Finding sources and planning (26-27 December 2026):** Claude helped to find papers and datasets, made notes on 22 papers, and helped to write the project plan.
- **Sources and first drafts (28 December 2026):** Claude Code (Claude Opus 5.6) searched the web and alphaXiv, compared claims with the papers, recorded a page number or web address for each fact, and prepared references. It wrote first drafts of Parts A to C, drew an early diagram (since replaced) and reviewed the drafts.
- **Design (29 December 2026):** Claude Code (Claude Opus and Sonnet 5.6) counted facts in the dataset, listed weak points in the design and recommended solutions. I chose the solutions.
- **Code (29 December 2026):** Claude Code wrote the prototype code for data preparation, clues, peer groups, models, simulated attacks, results and tests. It tuned the settings on the training months, and a separate Claude agent reviewed the code.
- **Final writing (29 December 2026):** Claude Code (Claude Opus and Sonnet 5.6) ran the final test, rewrote Parts A to C from the finished prototype, wrote Parts D and E and the fairness analysis from the saved results, drew the final diagram with a Python script, and checked facts and references.

[Student to confirm: that this list is accurate; how you checked and edited the work; and any LLM use for the video.]

## References (Part A)

Page numbers in the citations refer to the PDF copies read, which are sometimes preprints, so they may differ from the published page numbers.

- Ali, A., Abd Razak, S., Othman, S.H., Eisa, T.A.E., Al-Dhaqm, A., Nasser, M., Elhassan, T., Elshafie, H. and Saif, A. (2022) 'Financial Fraud Detection Based on Machine Learning: A Systematic Literature Review', *Applied Sciences*, 12(19), 9637. doi: 10.3390/app12199637.
- Carcillo, F., Le Borgne, Y.-A., Caelen, O., Kessaci, Y., Oblé, F. and Bontempi, G. (2021) 'Combining unsupervised and supervised learning in credit card fraud detection', *Information Sciences*, 557, pp. 317-331. doi: 10.1016/j.ins.2019.05.042.
- Carminati, M., Caron, R., Maggi, F., Epifani, I. and Zanero, S. (2015) 'BankSealer: A decision support system for online banking fraud analysis and investigation', *Computers & Security*, 53, pp. 175-186. doi: 10.1016/j.cose.2015.04.002.
- Correa Bahnsen, A., Aouada, D., Stojanovic, A. and Ottersten, B. (2016) 'Feature engineering strategies for credit card fraud detection', *Expert Systems with Applications*, 51, pp. 134-142. doi: 10.1016/j.eswa.2015.12.030.
- Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C. and Bontempi, G. (2015) 'Credit card fraud detection and concept-drift adaptation with delayed supervised information', in *2015 International Joint Conference on Neural Networks (IJCNN)*. Killarney, Ireland, 12-17 July. IEEE, pp. 1-8. doi: 10.1109/IJCNN.2015.7280527.
- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Fuentes, J., Ortega-Fernández, I., Villanueva, N.M. and Sestelo, M. (2025) 'Cybersecurity threat detection based on a UEBA framework using Deep Autoencoders', *AIMS Mathematics*, 10(10), pp. 23496-23517. doi: 10.3934/math.20251043.
- Hashemi, S.K., Mirtaheri, S.L. and Greco, S. (2023) 'Fraud Detection in Banking Data by Machine Learning Techniques', *IEEE Access*, 11, pp. 3034-3043. doi: 10.1109/ACCESS.2022.3232287.
- Jesus, S., Pombal, J., Alves, D., Cruz, A.F., Saleiro, P., Ribeiro, R.P., Gama, J. and Bizarro, P. (2022) 'Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation', in *Advances in Neural Information Processing Systems*, 35, pp. 33563-33575.
- Kovach, S. and Ruggiero, W.V. (2011) 'Online Banking Fraud Detection Based on Local and Global Behavior', in *ICDS 2011: The Fifth International Conference on Digital Society*. IARIA, pp. 166-171.
- Manorom, P., Detthamrong, U. and Chansanam, W. (2024) 'Comparative Assessment of Fraudulent Financial Transactions using the Machine Learning Algorithms Decision Tree, Logistic Regression, Naïve Bayes, K-Nearest Neighbor, and Random Forest', *Engineering, Technology & Applied Science Research*, 14(4), pp. 15676-15680. doi: 10.48084/etasr.7774.
- Sasikumar, K. and Nagarajan, S. (2026) 'A hybrid machine learning and explainable AI framework for optimizing risk-based authentication', *PLOS ONE*, 21(5), e0349095. doi: 10.1371/journal.pone.0349095.
- Wei, W., Li, J., Cao, L., Ou, Y. and Chen, J. (2013) 'Effective detection of sophisticated online banking fraud on extremely imbalanced data', *World Wide Web*, 16(4), pp. 449-475. doi: 10.1007/s11280-012-0178-0.
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.

<!--
Reference details not confirmed on the copy read (see sources.md). Check these before submitting:
- Ali et al. (2022): issue number 19.
- das-group (2022): year and title style, taken from the dataset README and its linked article.
- Carcillo et al. (2021): journal, volume, pages, year and DOI. Pages cited are those of the authors' manuscript (1 April 2019).
- Carminati et al. (2015): volume, pages, DOI and author order (the preprint lists Zanero before Epifani). Pages cited are preprint pages.
- Dal Pozzolo et al. (2015): venue, pages and DOI.
- Jesus et al. (2022): volume and pages.
- Wei et al. (2013): year, volume and pages (the copy read is the online-first version with 2012 copyright).
Not a problem, for information: pages cited for Fuentes et al. (2025) are arXiv pages (2505.11542v2).
-->
