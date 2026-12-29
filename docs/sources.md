# Verified sources

Status: **VERIFIED** = read at the source. **TO CHECK** = copied from `cw-plan.md`, not yet read at the source. **UNVERIFIED** = checked and not confirmed; do not use.
Page numbers are PDF pages. Only VERIFIED facts may be used in the draft.

## W. Wiefling et al. (2022), arXiv v2 of the ACM TOPS article, https://arxiv.org/pdf/2206.15139

| ID | Fact | Page | Status |
|---|---|---|---|
| W1 | Original data: 3.3M users and 31.3M login attempts (12.5M successful, 18.8M failed), Feb 2020 to Feb 2021, at a Telenor single sign-on service in Norway, used for e.g. cloud storage and billing | 1, 6, 7 | VERIFIED |
| W2 | 87 successful logins were identified as account takeover by the company's incident response team | 7 | VERIFIED |
| W3 | Users logged in 3.8 times on average (median 2, range 1 to 5,972) | 7 | VERIFIED |
| W4 | Risk score: product over features of p(value) / p(value given user, legitimate), times p(user given attack) / p(user given legitimate) | 6 | VERIFIED |
| W5 | Google, Amazon and LinkedIn used this model and "probably still use it in some form" (from observations in an earlier study) | 6 | VERIFIED |
| W6 | RBA detected the majority of successful account takeovers (78.16%) with low re-authentication rates. **This is one chosen threshold, not a single score.** Very targeted data was "very sparse", so rates are coarse. At a history of 4 (the average user), blocking 82.76% or more meant asking at every login | 10, 11, 14 | VERIFIED, always give the condition |
| W7 | At a history of 12 logins, TPR 0.7816 for very targeted attackers meant a median of 6 logins until re-authentication; at TPR 0.9425 it was 1 | 11 | VERIFIED |
| W8 | ML outlier detection was evaluated on a subset and did not qualify: (i) features are nominal categories, and one-hot encoding was also inaccurate; (ii) data per average user was too sparse; (iii) no relation between local and global value distributions; (iv) retraining at each login was time consuming (2.5 s isolation forest, 270 ms OCSVM, 0.003 ms Freeman) | 5 | VERIFIED |
| W9 | Naive attacker: random IP from anywhere, simulated from failed logins on known attack IPs | 9 | VERIFIED |
| W10 | VPN attacker: knows the victim's country; attack IPs in the main country, popular user agents | 9 | VERIFIED |
| W11 | Targeted attacker: knows location, device and browser; attack IPs in the main country, most frequent IPs and user agents of failed logins | 9 | VERIFIED |
| W12 | Very targeted attacker: attacks with all information gathered about the victim; simulated by replaying the 87 real takeovers | 9 | VERIFIED |
| W13 | Cluster with more than 2,400 CPU cores and 7,500 GB RAM; about 1.5 weeks; more than a year on an eight-core PC | 9 | VERIFIED |
| W14 | Naive, VPN and targeted attackers were scored on a stratified set of 10% of users, stratified by number of logins, including the users with most failed logins | 10 | VERIFIED |
| W15 | 97% of identified attacks came from a different country than the victim | 14 | VERIFIED |
| W16 | Less-than-monthly users had to re-authenticate significantly more than daily users | 14 | VERIFIED |
| W17 | Hash tables cut the time to score one login from around 5.6 s to around 0.2 s, with 12.5M logins of history. | 4, 20 | VERIFIED |
| W18 | RTT "has strong potential as a drop-in replacement for the IP address". The IP address still separated attackers slightly better, e.g. targeted attacker 70.25 vs 68.22 for RTT at 5 ms (ratio of mean attacker to mean legitimate risk score). | 4, 24-26 | VERIFIED, keep "potential" |

## F. Freeman et al. (2016), https://www.ndss-symposium.org/wp-content/uploads/2017/09/who-are-you-statistical-approach-measuring-user-authenticity.pdf

| ID | Fact | Page | Status |
|---|---|---|---|
| F1 | Score (Eq. 7): product over features of p(A given x_k) p(x_k) / p(x_k given u, L), times p(u given A) / p(u given L). Assumes features are independent | 3 | VERIFIED |
| F2 | Can be computed without labelled takeovers; with labels, its terms can be features in a logistic regression | 2 | VERIFIED |
| F3 | Smoothing (Eq. 8): a seen value gets (c/N)(1 - M/(N+M)); an unseen value gets 1/(N+M), with M the assumed number of unseen values. Unseen IPs can back off to ISP, then country | 4 | VERIFIED |
| F4 | LinkedIn data, six months of history, IP and user agent, false-alarm rate 10%. **Label-free score (Eq. 7): AUC 0.913, 75% of takeovers caught. With weights from logistic regression on labelled takeovers: AUC 0.96, 89%.** Best model by attack: 95% of the botnet attack, 77% of compromised accounts | 2, 8, 11 | VERIFIED |
| F5 | First public evaluation of a login classification system; real LinkedIn logins plus simulated attacks | 1 | VERIFIED |
| F6 | The authors note LinkedIn's existing login scoring may make the labels unrepresentative | 9 | VERIFIED |

## D. RBA dataset README, https://github.com/das-group/rba-dataset

| ID | Fact | Status |
|---|---|---|
| D1 | More than 33M login attempts, more than 3.3M users, synthesised from real logins of a Norwegian SSO service | VERIFIED |
| D2 | Values are "plausible, but still totally artificial"; do not use in productive systems | VERIFIED |
| D3 | For categorical data, the feature probabilities between all users, globally and locally, are identical to the original | VERIFIED |
| D4 | Timestamps "are not identical and contain randomness" | VERIFIED |
| D5 | RTTs resemble real values but were randomly assigned among users per geolocation | VERIFIED |
| D6 | Cities and regions do not reflect the real logical relations of the original | VERIFIED |
| D7 | Columns and types: IP Address (string), Country (string), Region (string), City (string), ASN (integer), User Agent String (string), OS Name and Version (string), Browser Name and Version (string), Device Type (string: mobile, desktop, tablet, bot, unknown), User ID (integer), Login Timestamp (integer, 64 bit), RTT in ms (integer), Login Successful (boolean), Is Attack IP (boolean), Is Account Takeover (boolean) | VERIFIED |
| D12 | Printed examples or ranges: IP 0.0.0.0 - 255.255.255.255; country US; region New York; city Rochester; ASN 0 - 600000; user agent Mozilla/5.0 (Windows NT 10.0; Win64; ...; OS Windows 10; browser Chrome 70.0.3538; RTT 1 - 8600000; timestamp "64 Bit timestamp" (unit not stated) | VERIFIED |
| D8 | Device type is empty for 1,526 entries that could not be parsed | VERIFIED |
| D9 | Licence CC BY 4.0; Wiefling et al. (2022) must be cited | VERIFIED |
| D10 | ASNs of 500,000 or more and IPs in 10.0.0.0/8 are unrealistic placeholder values | VERIFIED |
| D11 | Size: listed as 1,186.1 MB in our `kaggle-search-results.csv`; unzipped size not confirmed (about 9 or 10 GB) | UNVERIFIED: write [TO FILL: file size] |

## B. The brief (`2026_6COSC020W_CW - Tagged.pdf`)

| ID | Fact | Page | Status |
|---|---|---|---|
| B1 | Data mining is on the domain list; 500-1000 words; state if and how any LLM was used | 2 | VERIFIED |
| B2 | Module techniques include neural networks, clustering, regression and deep learning; others only as additions with justification | 2-3 | VERIFIED |

## P. Past work (checked by R1)

| ID | Exact fact | Page | Quote | Status |
|---|---|---|---|---|
| P1 | Earlier studies focused on supervised classification and regression; unsupervised methods such as clustering were used less. The authors recommend more attention to unsupervised practices such as anomaly detection. | 19 | "Previous studies in financial fraud detection focused on supervised classification and regression methods" | VERIFIED. No percentage is given, so do not add one. |
| P2 | K-nearest neighbour and random forest both had 99.87% accuracy and caught 0 of the 8 frauds in the test set (5,891 normal + 8 fraud = 5,899 rows). Decision tree (99.86%) and logistic regression (99.82%) also caught none. Only naive Bayes caught any: 25% fraud recall (2 of 8, calc), with 94.14% accuracy. | Tables V, VI: 3. Table VII, text: 4 | "the best-performing models in terms of total accuracy did not manage to detect any fraudulent transactions" (p.4) | VERIFIED. Four of five models caught none, not only two. |
| P3 | Recall (share of frauds caught) was 0.79-0.81 for the boosting and voting models and 0.8222 for the neural network. Precision was 0.64-0.79 and 0.8043. All used class weights. Logistic regression reached recall 0.8730 but precision only 0.0617. | Tables 4, 5: 8. Table 6: 9 | "we use class weight tuning hyperparameter" (p.5) | CORRECTED. The numbers are right. The plan implies that weighting caused the 80%, but no unweighted version of the same models is reported. The only comparison is another paper's method (recall 0.406, precision 0.973, p.9). |
| P4 | Proposes a system joining each user's own behaviour (local) with device behaviour across accounts (global: how many accounts one device opens). No detection rate, false-alarm rate or test table is given. The system was still being validated. | Design: 2-4. Status: 5 | "It is being validated and its parameters adjusted using a real-world transaction dataset" (p.5) | VERIFIED. "Global" means the device's activity across accounts, not "what is normal for everyone". It also claims a "low rate of false alarms" (p.5) with no figures. |
| P5 | Of all frauds: 49.2% caught by both systems, 16.8% by the new system (i-Alertor) only, 10% by the bank's rules only, 24% by neither. i-Alertor raised its 200 riskiest transactions a day. Data: a major Australian bank, 8,000,000 genuine transactions and 1,500 frauds. | Fig. 5, text: 24. Data: 23 | "49.2 % of fraud detected by both systems, while our system can detect an additional 16.8 % of fraud" (p.24) | VERIFIED. Totals (calc): i-Alertor 66.0%, rules 59.2%. The paper says "around 7 % higher detection rate". |
| P6 | Local (own habits), global (group) and temporal (own spending over time) profiles. A user with few transactions (threshold T = 3) is scored with their own profile and those of the k nearest similar users. Brand-new users are compared with all users. Test frauds were synthetic, injected into real bank data. | Profiles: 9-12. Few-history users: 11. Frauds: 13, 18 | "For under-trained users, we consider their global profile (see §4.2) and select a cluster of similar users" (p.11); "we had to resort to synthetically generated frauds" (p.18) | VERIFIED |
| P7 | Adding features on past spending raised savings by 201% on average over raw features; adding extended features, 252%; adding time-of-day habit features, 287%. The time-of-day features gave a further 13% on top of the other sets. | Features: 4-5. Results: 6-8 | "the performance increases by more than 200% compared to using only the raw transaction information" (p.8) | CORRECTED. Pp.4-5 only define the features; the evidence is on pp.6-8. The measure is money saved, not frauds caught. The time features "do not perform well when used only with raw features" (p.7). |
| P8 | Score = share of real frauds among the k riskiest transactions each day, where k is the number of alerts investigators can check. The experiments use k = 100. | Definition (Eq. 3): 3. k = 100: 5 | "what actually matters is to achieve the highest precision in At" (p.3; At = that day's alerts) | VERIFIED. Cite p.5, not p.3, for the figure of 100. |
| P9 | Train on the first six months, test on the last two. The threshold is set at a 5% false-positive rate and recall is measured there. Fairness = lowest group false-positive rate divided by the highest; groups are age over 50 and 50 or under. | 6 | "we select the threshold in order to obtain 5% false positive rate (FPR)" | VERIFIED |
| P10 | 800,000 simulated user sessions; 0.25% of samples are fraud. The printed scores do not fit that rate (see section 2). | Data: 7. Scores: 8 | "A dataset of 800,000 simulated user sessions was generated" (p.7) | VERIFIED. The results table is on p.8, not p.7. |
| P11 | Offline training of the Transformer model takes roughly two days on their dataset, using 2 GPUs. | 12 (GPUs also 11) | "Offline Training takes roughly two days on our dataset, using 2 GPUs" | VERIFIED |

### Why Islam's scores (P10) do not fit

From Islam et al.: fraud 0.25% (p.7); recall 96.5%, precision 92.0%, false-positive rate 1.6% (p.8 table). All three cannot hold at that fraud rate (calc):
- With recall 96.5% and a 1.6% false-positive rate, precision would be about **13%**, not 92%.
- With recall 96.5% and precision 92%, the false-positive rate would be about **0.02%**, not 1.6%.
- The three scores would fit only if about 16% of the test data were fraud. The paper reports no such test mix.
- The other four rows of the p.8 table have the same problem (implied precision about 3% to 11%, printed 65.1% to 90.5%).

The abstract (p.1) and conclusion (p.10) say "less than 1.6"; the table says 1.6%. Safe wording: "its printed precision and false-alarm rate cannot both be true at the stated 0.25% fraud rate".

### One critical weakness per paper (all VERIFIED at the page given)

| ID | Weakness | Page |
|---|---|---|
| P1 Ali | The paper-selection counts do not add up: 287 found minus 63 duplicates is 224, but it says 124 remained. It reviews 93 papers in the abstract and 87 in the conclusion. | 4; 1 and 18 |
| P2 Manorom | Only 27 frauds in 19,964 rows, and 8 in the test set, from simulated customers. The 5,899 test rows are also about 30% of the data, not the stated 20% (calc). | 2, 3 |
| P3 Hashemi | Random 5-fold split of two days of card data, so it does not test on later fraud. The printed recall and precision formulas are also wrong (recall is given as TP/(TP+TN)). | 7; data 3 |
| P4 Kovach | No test results; "very promising" is not backed by figures. It also needs software installed on each customer's device. | 5; 2 |
| P5 Wei | Model weights were set by "prediction accuracy on test data", so results may be optimistic. Private data; needs labelled fraud. | 23 |
| P6 Carminati | Made-up frauds. CORRECTED after review: Table 4, national stealthy frauds in bank transfers: users with few transactions (scored with similar users) 70% to 74% ranked correctly; brand-new users (compared with ALL users) 3% to 7%; well-trained users 20% to 28%. So the low figure is not evidence against peer groups. | 13, 18; Table 4: 17 |
| P7 Correa Bahnsen | Private data, tested on a chosen subset with 1.50% fraud against 0.025% stated for the full data. The impact of each feature could not be discussed. | 6; 8 |
| P8 Dal Pozzolo | Private card data. Assumes all missed fraud is reported within 7 days, and calls its own setup "a simplified description". | 3, 5 |
| P9 Jesus | Data is generated by a GAN (a model that makes synthetic data) from one bank's records. Only models with no fairness correction were tested. | 5; 9 |
| P10 Islam | Fully simulated users, and scores that contradict each other. No split is described. | 7, 8 |
| P11 Zhang | Random 8:1:1 split, not by time, on private company data. | 11 |
| Wiefling | One country and one type of service; three of the four attackers are simulated, and the fourth is only 87 cases. | 26; 9 |
| Freeman | Labels may be unrepresentative because LinkedIn's own login scoring was already blocking attacks. Accounts with no login history were left out. | 9 |

Smaller printed inconsistencies, useful only if those numbers are quoted:
- **Correa Bahnsen:** the time-feature gain is 13% in the text (pp.1, 7) but 16.4% in the Fig. 6 caption (p.8). The stated 50/25/25 split does not match Table 7, which is about 40/30/30 (p.6). 40,000 of 120,000,000 is 0.033%, not 0.025% (p.6).
- **Dal Pozzolo:** the 2014 data ends on 9 September in the text but 2014-10-09 in Table I (p.5).

### Wiefling: history size, thresholds, original vs released data

**Login history size**
- "Stable setup" means asking for re-authentication less than every second login (median rate below 0.5) (p.13).
- Eight stored logins are "sufficient for a stable RBA setup that blocks 99.5% of targeted attackers at this online service"; four to six for naive or VPN attackers (p.13).
- The very targeted attacker needed 18 logins at TPR 0.8276 (p.13).
- Daily users needed only four logins for the 99.5% targeted case; other users needed at least eight (p.13).
- At the average history of four logins, blocking at least 82.76% of very targeted attackers meant asking legitimate users at every login (p.10).
- Keep 6 to 12 months of history to block a high number of attackers (p.17); three months is possible for naive attackers only (pp.17, 28).

**Thresholds**
- The threshold is calibrated to a chosen share of blocked attackers (TPR) per attacker model (p.10). So **78.16% is one chosen setting, not the model's single score**; 0.8276, 0.8966 and 0.9425 are also reported (p.11).
- Risk scores fall as history grows, so they propose a dynamic threshold that "can be set higher at the beginning" and then falls (p.17). A higher threshold means fewer checks, so it is **looser** for new users.

**Original and released data**
- Original: 31.3M attempts (12.5M successful, 18.8M failed), 3.3M users (p.7). It was deleted after the research (pp.4, 8).
- Released: a synthesised copy "resembles the statistical properties" of the original (p.4). Values were replaced and timestamps given random noise (p.32). The authors checked it by recalculating the paper's results (p.32).
- The README says more than 33M attempts. I found **no explanation** of the gap between 31.3M and 33M in the pages I read (all except 2, 5, 23, 29 and 31) or in the README. Report both numbers and do not explain the gap.
- The 87 takeovers belong to the **original** data. I did not confirm the count in the released file; count it in the CSV.

### Main's synthesis notes

- **Closest prior design:** Carcillo et al. (2021, manuscript pp.5-6, 13, 20-21) already compare global, single-card and cluster views on card fraud. Do NOT claim that comparing everyone / person / group is new. They used the scores inside a supervised random forest, on private card data, and dropped cards with little history. What differs here: logins, public data, one label-free model, and separate results for new users.
- **Freeman on short histories (p.12):** users with fewer than 8 past logins were 73% of the data; compromised accounts were only slightly less likely to be caught (75% vs 77% at 10% FPR). So do not say personal scoring "fails" for new users.
- **Same dataset:** Sasikumar and Nagarajan (2026) use the RBA dataset with supervised models and a random split.

### Differences from cw-plan.md

1. **Section 3, Hashemi:** weighting is implied to be the cause of the 80%. Not shown (P3).
2. **Section 3, Correa Bahnsen:** cite pp.6-8 for the evidence (P7).
3. **Section 3, Wiefling:** "caught 78.16% ... while rarely asking real users" needs its condition: at a history of 12 logins, a median of 6 logins until re-authentication (p.11). It does not hold for the average user with about four logins (p.10).
4. **Section 7, new users:** it asks whether new users need a "stricter threshold" and cites Wiefling. Their dynamic threshold is looser at the start (p.17).
5. **Section 7, "reproduce a published number":** 78.16% is a chosen setting, so compare re-authentication rates at the same TPR instead. The released data is also not the original data.
6. **Sections 6.4 and 7, "only 87 real takeovers":** true of the original data, unconfirmed for the released file.
7. **Section 7, "top 100 alarms (Dal Pozzolo 2015, p.3)":** the 100 is on p.5.
8. **Section 2, dataset size:** unverified; unzipped may be nearer 9 GB.
9. **Section 3, Kovach:** "everyone's behaviour" should be "how many accounts each device accesses".
10. **Section 4, gap 3 ("Only Carminati gives a clear fix"):** too strong. Freeman backs off from an unseen IP to ISP, then country (row F3), and Wiefling studies history size. Say "few of the papers reviewed".

## T. Technique sources (checked by R2)

Page numbers are those of the version named in the reference (often a preprint).

### Autoencoder

#### Used on security or fraud data

| ID | Fact (hedges kept) | Page / URL | Quote | Status |
|---|---|---|---|---|
| T1 | Fuentes et al. (2025) trained autoencoders on one year of real logs from a financial institution, one model per staff role group (25,313 and 9,804 records). The 83 inputs include number of logins, time between logins and failed logins. This is staff monitoring, not customer account takeover. | 7-8, 10 | "a real-world cybersecurity use case in a financial institution" (p.16) | VERIFIED |
| T2 | The threshold was the 95th percentile of validation error. The models flagged 5.09% and 4.61% of test records against a 5% target. This shows the threshold was well set. It is **not** a detection rate. | 9, 10-11 (Table 4) | "Set threshold τ as the 95th percentile" (p.9) | VERIFIED |
| T3 | On the few real attacks, TPR was "close to 100%", but the authors say the very small number made this less informative. | 11 | "their very limited number made the evaluation less informative" | VERIFIED |
| T4 | On synthetic anomalies built from real attack data, detection was reliable above intensity 0.7 for all types. Login and antivirus anomalies were detected from much lower levels (above 0.2). | 12, 14 | "the models reliably detect anomalies when λ > 0.7 for all anomaly types" (p.14) | VERIFIED |
| T5 | The error of each feature helps explain an alarm. For login anomalies, the highest errors were in the antivirus and login variables. For harder (process) anomalies, per-feature error alone may not be enough. | 14 | "in the case of login anomalies, the highest errors are observed in the antivirus and login variables" | VERIFIED |
| T6 | Nguyen and An (2026, preprint): public card data (284,807 transactions, 492 frauds), split by time, trained on normal transactions only. At a 1% review budget a plain (dense) autoencoder reached recall 0.76 ± 0.04, precision 0.074 ± 0.012 and AUPRC 0.526 ± 0.134. | 4-5, 10 (Table 4) | "trained on the normal transactions of the training partition only" (p.5) | VERIFIED |
| T7 | Same test: Isolation Forest had about the same recall (0.77) but lower AUPRC (0.254). One-Class SVM had recall 0.82 and AUPRC 0.387. With 22 test frauds, one fraud changes recall by 0.045. | 9-10 | "in every run each detector recovers between 16 and 18 of the 22 frauds" (p.9) | VERIFIED |
| T8 | Le Borgne et al. (2022), simulated card data, no labels used in training: AE AUC 0.836, average precision 0.18, card precision@100 0.217, against 0.808 / 0.164 / 0.19 for Isolation Forest. These are validation scores. | Handbook, Autoencoders page | "decent AUC ROC but low precision-based metrics" | VERIFIED |

#### How it works, strengths, weaknesses

| ID | Fact | Page / URL | Quote | Status |
|---|---|---|---|---|
| T9 | An autoencoder is a neural network trained to copy its input to its output, through an encoder and a decoder. | Goodfellow p.499 | "a neural network that is trained to attempt to copy its input to its output" | VERIFIED |
| T10 | If the middle layer is smaller than the input, the network must keep the most important features. | Goodfellow p.500 | "forces the autoencoder to capture the most salient features of the training data" | VERIFIED |
| T11 | **Output:** a rebuilt copy of the input. The gap (reconstruction error) is the risk score. | Handbook, Autoencoders page | "The higher the error, the higher the risk score." | VERIFIED |
| T12 | **Why it works:** odd records are rare, so the model puts rebuilding normal records first. | Fuentes p.6 | "the model prioritises the reconstruction of normal samples, making the reconstruction error an effective anomaly score" | VERIFIED |
| T13 | **Strength:** no fraud labels are needed in training, which is useful when labelled fraud is scarce. | Oliveira p.18 | "requires no fraud labels during training" | VERIFIED |
| T14 | **Weakness:** it can also rebuild anomalies well, so a low error does not prove a record is normal. | Bouman and Heskes p.1 | "anomalies, lying far away from normal data, can be perfectly reconstructed in practice" | VERIFIED |
| T15 | The same authors conclude that the error is not a reliable proxy, but the problems do not appear in every case. | Bouman and Heskes p.9, 10 | "the reconstruction loss is not a reliable proxy for anomaly detection" (p.10) | VERIFIED |
| T16 | Real example of the weakness: six of 22 frauds were missed because their errors looked normal. This was the LSTM autoencoder, not the plain one. | Nguyen and An p.11 | "the six missed frauds lie inside the bulk of normal scores" | VERIFIED |
| T17 | **Weakness:** it struggles with fraud that looks like real behaviour. | Oliveira p.19 | "susceptibility to sophisticated fraud that closely resembles legitimate behavior in feature space" | VERIFIED |
| T18 | **Weakness:** a network with too much capacity can copy without learning anything useful. | Goodfellow p.501 | "copying task without extracting useful information about the distribution of the data" | VERIFIED |
| T19 | **Weakness:** false alarms on real but rare behaviour. | Handbook, Autoencoders page | "introduces a lot of false alerts (e.g. genuine transactions that have rare characteristics)" | VERIFIED |

### K-means clustering

#### Used on security or fraud data

| ID | Fact (hedges kept) | Page / URL | Quote | Status |
|---|---|---|---|---|
| T20 | **Best source for the peer-group idea.** Carcillo et al. (2021) used k-means to group *cardholders* by behaviour (average spend and number of transactions in the last 24 hours), then scored each transaction for oddness inside its group. | 6-7, 9 | "We use the k-means algorithm as it is simple to interpret, it runs fast with large datasets" (p.7; citation mark removed) | VERIFIED |
| T21 | Data: 76 million real Worldline card transactions over 334 days in 2016, 0.36% fraud, split by time with a one-week gap (p. 11). k was varied from 10 to 5,000. | 9, 11 | "It includes 76 million transactions and the percentage of frauds is 0.36%" (p.11) | VERIFIED |
| T22 | **Mixed result.** Adding *all* the cluster scores to a random forest made it worse. Adding *one* cluster score improved AUC-PR (called "significant", no test shown), but not Top100 card precision. | 13, 17, 20 | "there is no improvement for the Top100 Card Precision" (p.17) | VERIFIED. Results are only plotted, so **no exact figures can be quoted** |
| T23 | The authors still call the cluster level the most promising of the three (everyone, single card, cluster), and say the everyone and single-card results are "not convincing". | 20, 21 | "The cluster approach showed to be the most promising method" (p.20) | VERIFIED |
| T24 | Sasikumar and Nagarajan (2026) used k-means on the **same RBA login dataset as this project**, but only to set risk thresholds on the model's predicted probabilities. It did **not** group users. | 5-6, 11 | "selected for its simplicity, low computational cost, and ability to handle large-scale datasets" (p.11) | VERIFIED |
| T25 | In that paper, k-means thresholds cut refused logins from 101,867 to 2,436 and extra checks from 208,335 to 48,132. Accuracy stayed 97.77%. Table 7 credits clustering, but p.14 credits clustering plus fuzzy logic. That accuracy belongs to the supervised ensemble, not to k-means. | 14, 15 (Table 4), 20 (Table 7) | none; table figures | VERIFIED |
| T26 | Dlamini et al. (2018, preprint) clustered past login keystroke behaviour with k-means and measured a new login's distance to the nearest centre. All ten test impostors with correct passwords were refused. | 4-5 | see T27 | VERIFIED. Too small to use as evidence |
| T27 | Their own caution about T26. | 5 | "Our sample size of ten testing users is not in any way significant to draw conclusive results" | VERIFIED |
| T28 | Faryad (2026, preprint): at 0.173% fraud, two clusters cannot separate fraud from normal. | 3 | "no two-cluster method can isolate the minority class" | VERIFIED |
| T29 | But *distance to the centre* can still rank fraud: AUROC 0.949 in a sample with 0.10% fraud. This supports using the distance as a clue, not the cluster as a verdict (R2 note). | 8 | "plain distance to the centroid reaches 0.949" | VERIFIED |

#### Carminati et al. (2015): the answer to the open check

| ID | Fact | Page | Quote | Status |
|---|---|---|---|---|
| T30 | **It is not k-means.** User profiles are grouped with an iterative version of DBSCAN and the Mahalanobis distance. CBLOF then gives each profile an anomaly score. | 11 | "iterative version of the DBSCAN, using the Mahalanobis distance" | VERIFIED |
| T31 | Users with few transactions (3, set by experiment) are compared with a group of similar users. New users are compared with all users. | 11 | "consider their global profile (see §4.2) and select a cluster of similar users" | VERIFIED |
| T32 | "Up to 98%" detection is the best case only: information-stealing frauds on bank transfers. The frauds were synthetic. | 1, 13, 14, 18 | "we had to resort to synthetically generated frauds" (p.18) | VERIFIED |

#### How it works, strengths, weaknesses

| ID | Fact | Page / URL | Quote | Status |
|---|---|---|---|---|
| T33 | **k must be chosen in advance.** It scales well to many samples. | scikit-learn, Clustering, 2.3.2 | "This algorithm requires the number of clusters to be specified. It scales well to large numbers of samples" | VERIFIED |
| T34 | **Assumes roundish groups.** It handles long, thin groups badly. | scikit-learn, Clustering, 2.3.2 | "Inertia makes the assumption that clusters are convex and isotropic, which is not always the case." | VERIFIED |
| T35 | **Depends on the start.** It always stops, but maybe at a poor answer, depending on the first centres. | scikit-learn, Clustering, 2.3.2 | "K-means will always converge, however this may be to a local minimum." | VERIFIED |
| T36 | **Sensitive to outliers**, starting points and the choice of k. | Min et al. p.2 | "need a pre-defined k, badly impacted by outliers, sensitive to initial seeds" | VERIFIED |
| T37 | **Sensitive to scale.** It works badly if the axes have very different scales, or if the input is not continuous. Yes/no and category features are therefore a poor fit (R2 note). | Schubert p.5 | none; paraphrase only | VERIFIED |
| T38 | Scaling in general: a feature with much larger variance may dominate. The page's own examples are SVMs and linear models, not k-means, so use T37 for k-means. | scikit-learn, Preprocessing, 8.3.1 | "it might dominate the objective function" | VERIFIED |
| T39 | **Elbow method:** plot the within-cluster error against k and look for the bend. Schubert argues against using it. | Schubert p.1-2 | "a call to stop using the elbow method altogether, because it severely lacks theoretic support" (p.1) | VERIFIED |
| T40 | **Silhouette:** from -1 to 1. Near +1 = far from other clusters, 0 = on a border, negative = maybe in the wrong cluster. | scikit-learn, Silhouette example | "This measure has a range of [-1, 1]." | VERIFIED |
| T41 | Silhouette can mislead too: it chose k=3 on data with no clusters. Schubert recommends the variance ratio criterion (Calinski-Harabasz), BIC or the Gap statistic. | Schubert p.3 (Table 1), 5-6 | none; paraphrase only | VERIFIED |
| T42 | **It always returns k clusters**, even when none exist. | Schubert p.1 | "it will always produce a result with exactly k clusters, giving a (false) suggestion of success" | VERIFIED |

### Logistic regression

#### Used on login security and fraud data

| ID | Fact (hedges kept) | Page / URL | Quote | Status |
|---|---|---|---|---|
| T43 | **Freeman et al. (2016), WITHOUT LR** (label-free score, Eq. 7, IP + user agent, best smoothing): AUC 0.913, TPR 0.75 at 10% FPR. | 11 (Tables I-II) | none; table figures | VERIFIED |
| T44 | **WITH LR weights** (Eq. 13, same features and smoothing): AUC 0.955, TPR 0.89 at 10% FPR. LR therefore added 0.042 AUC and 14 percentage points of TPR. | 11 (Tables I-II) | "when the features are weighted via logistic regression they offer good detection capability" | VERIFIED. The "0.96" on p.2 is this figure, rounded |
| T45 | At 10% FPR the LR version caught 95% of a real botnet attack and 77% of confirmed compromised accounts. | 11-12 | none; figures only | VERIFIED |
| T46 | LR needs labels. LinkedIn's came from a team that investigates takeover reports by hand. | 2, 8 | "uses labeled data from a team that manually investigates reports of account takeover" (p.8) | VERIFIED |
| T47 | Test data: about 300,000 sampled legitimate logins, January to June 2015. LR was trained on 60% and tested on 40%. The 10% FPR is "an arbitrary yet reasonable baseline". | 9, 10 | "an arbitrary yet reasonable baseline" (p.9) | VERIFIED |
| T48 | Le Borgne et al. (2022), simulated card data, time-ordered: LR AUC 0.871, average precision 0.606, card precision@100 0.291. Random forest (0.658) and XGBoost (0.639) had better average precision. | Handbook, Baseline fraud detection system | "provide better performances (in terms of Average Precision) than logistic regression" | VERIFIED |
| T49 | Real Worldline data, tuned: LR AUC 0.816 ± 0.02 against 0.928 for XGBoost. | Handbook, Ch. 7 Real-world data | "all neural network-based models have better performance than the Logistic Regression" | VERIFIED |

#### How it works, strengths, weaknesses

| ID | Fact | Page / URL | Quote | Status |
|---|---|---|---|---|
| T50 | **Output is a probability**, turned into yes/no with a threshold (0.5 by default). | scikit-learn, Linear models, Logistic regression | "which is the predicted probability, can be used as a classifier by applying a threshold (by default 0.5)" | VERIFIED |
| T51 | **It is a linear model**, despite its name a classifier. | same | "it is implemented as a linear model for classification rather than regression" | VERIFIED |
| T52 | So it draws a straight boundary, which leans to the larger class when classes are unequal. | Handbook, Cost-sensitive learning, 2.1.2 | "Due to the class imbalance, we observe that the decision boundary slightly favors the majority class." | VERIFIED |
| T53 | **Imbalance:** it can underestimate the chance of rare events. | King and Zeng, PDF p.1 (printed 137) | "can sharply underestimate the probability of rare events" | VERIFIED |
| T54 | Large data does not always solve this. | King and Zeng, PDF p.17 (153) | "no sample size is large enough to evade finite sample problems if the events are sufficiently rare" | VERIFIED |
| T55 | Class weights can help, but not on every measure. Toy data (5% rare class): balanced accuracy rose from 0.641 to 0.899 while AUC stayed 0.937. Simulated card data: the strongest weighting (0.01) gave AUC 0.871 against 0.868 with no weighting, but average precision fell from 0.623 to 0.571. | Handbook, Cost-sensitive learning, 2.1.2 and 2.2.3 | "strongly dependent on the characteristics of a dataset and on the performance metric to optimize" | VERIFIED |
| T56 | Fraud example: Manorom et al. (2024) report 99.82% accuracy for LR, yet say all their models except Naive Bayes failed to detect fraud. Only 27 of 19,964 transactions were fraud. | 3, 4 | "these models did not manage to detect fraudulent transactions" (p.4) | VERIFIED |

### Training time and compute

| ID | Technique | What a source says | Page / URL | Status |
|---|---|---|---|---|
| T57 | LR | 1.57 s to train on 67,240 simulated transactions with 15 features, 0.01 s to predict. Random forest 2.06 s, XGBoost 6.96 s. | Handbook, Baseline fraud detection system | VERIFIED. Different data and machine |
| T58 | LR | On real data, random forest and XGBoost training is "close to 100 times longer than logistic regression" (20-core server). | Handbook, Ch. 3 Real-world data | VERIFIED |
| T59 | k-means | Cost grows as O(Nkdi): records x clusters x features x rounds. "one of the fastest clustering methods we have available". No seconds given. | Schubert p.1 | VERIFIED |
| T60 | AE | Trained on a CPU. The LSTM version "took about five times as long as the dense autoencoder". No seconds given. | Nguyen and An p.7 | VERIFIED |
| T61 | Freeman score | Under 10 milliseconds per user to score once data is in memory. This is scoring, not training. | Freeman p.8 | VERIFIED |

**No absolute training time was found for an autoencoder or for k-means.** Write `[TO FILL: measured time]` for both. For LR, T57 can support "seconds", but the project's own time is still `[TO FILL: measured time]`.
No source gives a *set-up* time for any technique. Present Low/Medium/High as our own judgement.
Do not use Carminati's "4 minutes" for k-means: it is the daily run time of the whole DBSCAN system.

### One critical weakness per source (VERIFIED at the page given)

| Source | Weakness | Page |
|---|---|---|
| Fuentes et al. (2025) | So few labelled anomalies that standard metrics and baseline comparisons were not possible. The data cannot be released. | 17 |
| Nguyen and An (2026) | One two-day dataset with 22 test frauds. Input features were chosen using labels. Preprint. | 5, 11 |
| Bouman and Heskes (2025) | Evidence is from 2-D synthetic data and digit images, not logins. Preprint. | 6, 8 |
| Goodfellow et al. (2016) | A textbook chapter: it explains the method but gives no fraud or login evidence. | 499-501 |
| Oliveira (2026) | A review: its autoencoder statements rest on other papers. | 18-19 |
| Carcillo et al. (2021) | **Only cards with at least 10 training transactions were kept, and cards new in the test period were removed**, so it says nothing about new users. | 10, 20 |
| Sasikumar and Nagarajan (2026) | Random 80/20 split, not by time. For the same 349,432 allowed logins, Table 4 gives 48,132 / 2,436 and Table 6 gives 49,106 / 1,462. | 7; 15; 18 |
| Dlamini et al. (2018) | Ten impostors and one trained legitimate user. | 5, 6 |
| Faryad (2026) | The main test used 15% fraud, which the author says "is not a realistic detection setting". Preprint. | 3 |
| Schubert (2023) | An opinion article tested on toy data. | 1-3 |
| Carminati et al. (2015) | Synthetic frauds, because no real labelled frauds were available. | 13, 18 |
| Min et al. (2021) | Names k-means limits in one sentence. Its own method is HDBSCAN. | 2 |
| Freeman et al. (2016) | The authors say their labels may not match real takeover attempts. Private data. | 9 |
| King and Zeng (2001) | Political-science data. The bias is in the probability, not necessarily the ranking (R2 note). | 1-2, 17 |
| Manorom et al. (2024) | The two detailed tables show only 8 frauds among 5,899 test transactions. | 3-4 |
| Le Borgne et al. (2022) | The baseline, cost-sensitive and autoencoder pages use simulated data. The real data cannot be shared. | pages named in T8, T48, T55 |
| scikit-learn | Software documentation, not research. Use it for how a method behaves, not for how well it works on fraud. | - |

### Build decisions (from `research/S1.2-build.md`, every source re-opened in a separate check)

| ID | Fact | Page | Quoted words | Status |
|---|---|---|---|---|
| B1 | m-estimate: k/n becomes (k + b x m)/(n + m), b = overall rate. With k = c, n = N, b = P this is my blend | Zadrozny and Elkan (2001), PDF p.2, https://cseweb.ucsd.edu/~elkan/calibrated.pdf | "m is a parameter that controls how much scores are shifted towards the base rate" | VERIFIED |
| B2 | Smoothing should pull towards the overall rate, not towards one half (as Laplace does) | same, p.2 | "smoothed towards the corresponding unconditional probability" | VERIFIED |
| B3 | Their rule for m; others had used cross-validation | same, p.2 | "we suggest using m such that bm = 10 approximately" | VERIFIED |
| B4 | They report that the effect of smoothing is "qualitatively similar" for a wide range of m; they plot m = 200 at a base rate of about 0.05 | same, p.3 | "the precise value chosen for m is unimportant" | VERIFIED |
| B5 | The category_encoders library uses the same idea with default m = 1.0 (a default, not a recommendation) | https://contrib.scikit-learn.org/category_encoders/mestimate.html (v2.13.0) | "Higher value of m results into stronger shrinking." | VERIFIED |
| B6 | One cut-off for everyone can be right on average and wrong for a group | Vovk (2012), PDF p.5 (printed 479), http://proceedings.mlr.press/v25/vovk12/vovk12.pdf | "both men and women can be unhappy with calling 5% the probability of error" | VERIFIED |
| B7 | Fix: compare each new case only with kept-aside cases of its own category. The error limit then holds within each category, if the data are exchangeable | same, eq. 8 and Proposition 3, PDF p.6 | "given the category" (Proposition 3) | VERIFIED |
| B8 | CH (Variance Ratio Criterion) is the spread between groups over the spread inside them, each divided by its degrees of freedom; higher is better | scikit-learn, https://scikit-learn.org/stable/modules/clustering.html#calinski-harabasz-index (1.10.0); Schubert (2023) eq. 4, PDF p.4 | "a higher Calinski-Harabasz score relates to a model with better defined clusters" | VERIFIED |
| B9 | On data with no groups CH still picked k: 9 and 20 (uniform, limits 10 and 25), 4 (normal) | Schubert, Table 1 and section 3.2, PDF p.3 | "when applied naively will still cluster the uniform data" | VERIFIED |
| B10 | Schubert accepts CH, BIC or the Gap statistic, and puts preparing the data first | same, section 3.7, PDF p.5 | "simply use one of these approaches to choose k" | VERIFIED |

## Harvard references

### From R1

- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026). [Added by C and Main. Year follows the linked article; not printed as a dataset date]

"Title page" = every detail is printed in our copy. Other details are marked.

- Ali, A., Abd Razak, S., Othman, S.H., Eisa, T.A.E., Al-Dhaqm, A., Nasser, M., Elhassan, T., Elshafie, H. and Saif, A. (2022) 'Financial Fraud Detection Based on Machine Learning: A Systematic Literature Review', *Applied Sciences*, 12(19), 9637. doi: 10.3390/app12199637. [Title page, except issue 19: from cw-plan.md, not confirmed]
- Carminati, M., Caron, R., Maggi, F., Epifani, I. and Zanero, S. (2015) 'BankSealer: A decision support system for online banking fraud analysis and investigation', *Computers & Security*, 53, pp. 175-186. doi: 10.1016/j.cose.2015.04.002. [Our copy is a preprint: it confirms authors, title and journal. Volume, pages and DOI come from a web search summary. Author order also from there; the preprint lists Zanero before Epifani. **Our page numbers are preprint pages, not journal pages.**]
- Correa Bahnsen, A., Aouada, D., Stojanovic, A. and Ottersten, B. (2016) 'Feature engineering strategies for credit card fraud detection', *Expert Systems with Applications*, 51, pp. 134-142. doi: 10.1016/j.eswa.2015.12.030. [Title page]
- Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C. and Bontempi, G. (2015) 'Credit card fraud detection and concept-drift adaptation with delayed supervised information', in *2015 International Joint Conference on Neural Networks (IJCNN)*. Killarney, Ireland, 12-17 July. IEEE, pp. 1-8. doi: 10.1109/IJCNN.2015.7280527. [Authors and title from our copy, which prints no venue. Venue, pages and DOI from a web search summary]
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240. [Title page]
- Hashemi, S.K., Mirtaheri, S.L. and Greco, S. (2023) 'Fraud Detection in Banking Data by Machine Learning Techniques', *IEEE Access*, 11, pp. 3034-3043. doi: 10.1109/ACCESS.2022.3232287. [Title page and last page]
- Islam, M.M., Parveen, R., Mim, S.S., Anika, A., Hassan, M.M. and Al Nahid, M.A. (2025) 'AI-Driven Fraud Detection and Prevention Using Human Behavior Analysis to Enhance US Social and Financial Security', *International Journal of Applied Mathematics*, 38(8s), pp. 861-871. doi: 10.12732/ijam.v38i8s.615. [Title page, except the DOI: web search summary only]
- Jesus, S., Pombal, J., Alves, D., Cruz, A.F., Saleiro, P., Ribeiro, R.P., Gama, J. and Bizarro, P. (2022) 'Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation', in *Advances in Neural Information Processing Systems*, 35, pp. 33563-33575. [Authors, title and NeurIPS 2022 track from the title page. Volume and pages from a web search summary]
- Kovach, S. and Ruggiero, W.V. (2011) 'Online Banking Fraud Detection Based on Local and Global Behavior', in *ICDS 2011: The Fifth International Conference on Digital Society*. IARIA, pp. 166-171. [Title page and last page. No DOI printed; ISBN 978-1-61208-116-8]
- Manorom, P., Detthamrong, U. and Chansanam, W. (2024) 'Comparative Assessment of Fraudulent Financial Transactions using the Machine Learning Algorithms Decision Tree, Logistic Regression, Naïve Bayes, K-Nearest Neighbor, and Random Forest', *Engineering, Technology & Applied Science Research*, 14(4), pp. 15676-15680. doi: 10.48084/etasr.7774. [Title page]
- Minastireanu, E.-A. and Mesnita, G. (2019) 'An Analysis of the Most Used Machine Learning Algorithms for Online Fraud Detection', *Informatica Economică*, 23(1), pp. 5-16. doi: 10.12948/issn14531305/23.1.2019.01. [Title page and last page. Not in the plan's list; add only if cited. I checked its reference details, not its findings]
- Wei, W., Li, J., Cao, L., Ou, Y. and Chen, J. (2013) 'Effective detection of sophisticated online banking fraud on extremely imbalanced data', *World Wide Web*, 16(4), pp. 449-475. doi: 10.1007/s11280-012-0178-0. [Authors, title and DOI from the title page. Our copy is the online-first version with 2012 copyright; year, volume and pages from a web search summary]
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069. [Title page]
- Zhang, Z., Yin, H., Rao, S.X., Yan, X., Wang, Z., Liang, W., Zhao, Y., Shan, Y., Zhang, R., Lin, Y. and Jiang, J. (2025) 'Identifying E-Commerce Fraud Through User Behavior Data: Observations and Insights', *Data Science and Engineering*, 10(1), pp. 24-39. doi: 10.1007/s41019-024-00275-6. [Title page]

**Errors in the plan's reference list:** no wrong entry found, but it is incomplete.
- Freeman's initials should be D.M.
- Wiefling lacks volume 26(1), Article 6.
- Every DOI except Wiefling's is missing.
- "et al." is used in the list itself for eight entries (Ali, Correa Bahnsen, Hashemi, Islam, Jesus, Manorom, Wei, Zhang); full author lists are above.
- Jesus lacks the proceedings volume and pages.

### From R2

- Bouman, R. and Heskes, T. (2025) 'Autoencoders for Anomaly Detection are Unreliable', *arXiv*, 2501.13864. Available at: https://arxiv.org/abs/2501.13864 (Accessed: 28 December 2026). [Preprint]
- Carcillo, F., Le Borgne, Y.-A., Caelen, O., Kessaci, Y., Oblé, F. and Bontempi, G. (2021) 'Combining unsupervised and supervised learning in credit card fraud detection', *Information Sciences*, 557, pp. 317-331. doi: 10.1016/j.ins.2019.05.042. [Read as the authors' manuscript of 1 April 2019: https://dipot.ulb.ac.be/dspace/bitstream/2013/289125/5/main_march19.pdf. **Our pages are manuscript pages.** Journal, volume, pages, year and DOI come from search results only]
- Dlamini, M.T., Eloff, J.H.P., Venter, H.S., Eloff, M.M., Henha Eyono, R.P.S. and Mosola, N.N. (2018) 'Behavioural Analytics: Beyond Risk-based MFA', *arXiv*, 1801.02332. Available at: https://arxiv.org/abs/1801.02332 (Accessed: 28 December 2026). [Year from the arXiv number; formal venue not confirmed]
- Faryad, M. (2026) 'Quantum Kernel k-Means for Credit-Card Fraud Detection: A Controlled Benchmark on Real Transaction Data', *arXiv*, 2608.15718. Available at: https://arxiv.org/abs/2608.15718 (Accessed: 28 December 2026). [Preprint]
- Fuentes, J., Ortega-Fernández, I., Villanueva, N.M. and Sestelo, M. (2025) 'Cybersecurity threat detection based on a UEBA framework using Deep Autoencoders', *AIMS Mathematics*, 10(10), pp. 23496-23517. doi: 10.3934/math.20251043. [Details printed on the arXiv copy, 2505.11542v2. **Our pages are arXiv pages**]
- Goodfellow, I., Bengio, Y. and Courville, A. (2016) *Deep Learning*. MIT Press, ch. 14. Available at: https://www.deeplearningbook.org/contents/autoencoders.html (Accessed: 28 December 2026). [Year and publisher from general knowledge, not read on the page]
- King, G. and Zeng, L. (2001) 'Logistic Regression in Rare Events Data', *Political Analysis*, 9(2), pp. 137-163. doi: 10.1093/oxfordjournals.pan.a004868. [Read at https://gking.harvard.edu/files/0s.pdf. Volume, issue and DOI from a search result only]
- Le Borgne, Y.-A., Siblini, W., Lebichot, B. and Bontempi, G. (2022) *Reproducible Machine Learning for Credit Card Fraud Detection - Practical Handbook*. Université Libre de Bruxelles. Available at: https://fraud-detection-handbook.github.io/fraud-detection-handbook/ (Accessed: 28 December 2026). [Confirmed on the Foreword page]
  - Baseline: `.../Chapter_3_GettingStarted/BaselineModeling.html`; real data, Ch. 3: `.../Chapter_3_GettingStarted/Baseline_RealWorldData.html`
  - Cost-sensitive: `.../Chapter_6_ImbalancedLearning/CostSensitive.html`
  - Autoencoders: `.../Chapter_7_DeepLearning/Autoencoders.html`; real data, Ch. 7: `.../Chapter_7_DeepLearning/RealWorldData.html`
- Nguyen, H.N. and An, L.T.T. (2026) 'Unsupervised LSTM-Autoencoder for Credit Card Fraud Screening under a Fixed Review Budget', *arXiv*, 2612.23676. Available at: https://arxiv.org/abs/2612.23676 (Accessed: 28 December 2026). [Preprint. The paper's own running head uses "H. N. Nguyen and L. T. T. An"]
- Sasikumar, K. and Nagarajan, S. (2026) 'A hybrid machine learning and explainable AI framework for optimizing risk-based authentication', *PLOS ONE*, 21(5), e0349095. doi: 10.1371/journal.pone.0349095.
- Schubert, E. (2023) 'Stop using the elbow criterion for k-means and how to choose the number of clusters instead', *ACM SIGKDD Explorations Newsletter*, 25(1), pp. 36-42. doi: 10.1145/3606274.3606278. [Read as arXiv 2212.12189v1. **Our pages are arXiv pages.** Volume, issue, pages and DOI from search results only]
- scikit-learn developers (no date) 'Clustering', 'Linear Models', 'Preprocessing data' and 'Selecting the number of clusters with silhouette analysis on KMeans clustering', *scikit-learn documentation*. Available at: https://scikit-learn.org/stable/modules/clustering.html ; https://scikit-learn.org/stable/modules/linear_model.html ; https://scikit-learn.org/stable/modules/preprocessing.html ; https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html (Accessed: 28 December 2026). [Split into one reference per page used. Version not identified]
- Carminati, Freeman, Manorom, Min and Oliveira: use the entries from r1.md / sources.md or cw-plan.md. Oliveira's copy prints DOI 10.66104/xkad2306, vol. 01.03, pp. 1-49 (p.24).

### Build decisions
- scikit-learn developers (no date) 'Clustering', *scikit-learn documentation*. Available at: https://scikit-learn.org/stable/modules/clustering.html (Accessed: 29 December 2026).
- category_encoders developers (no date) 'M-estimate', *Category Encoders documentation*. Available at: https://contrib.scikit-learn.org/category_encoders/mestimate.html (Accessed: 29 December 2026).
- Vovk, V. (2012) 'Conditional validity of inductive conformal predictors', *Proceedings of the Asian Conference on Machine Learning*, PMLR 25, pp. 475-490. Available at: http://proceedings.mlr.press/v25/vovk12/vovk12.pdf (Accessed: 29 December 2026).
- Zadrozny, B. and Elkan, C. (2001) 'Obtaining calibrated probability estimates from decision trees and naive Bayesian classifiers', *Proceedings of the 18th International Conference on Machine Learning*, pp. 609-616. Available at: https://cseweb.ucsd.edu/~elkan/calibrated.pdf (Accessed: 29 December 2026). Venue and pages confirmed on dblp.
