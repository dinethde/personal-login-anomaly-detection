# Part C: Implementation

## (a) System diagram

![Figure 1. System diagram](diagram.png)

*Figure 1. Planned system, from raw login data to evaluation.*

Figure 1 reads from top to bottom. The raw data is the RBA login dataset, a large table of login events. It will be read in chunks, and a sample of users will be saved as a small file.

The sample is then cleaned and turned into three sets of clues. Shared clues describe the login itself. Personal clues compare it with the user's own past. The group clue compares it with users who have similar habits, found with k-means.

Next, the logins are split by time. Earlier months are for training and later months are for testing. Figure 1 draws this split after the clues, but the split date is fixed before any clue is built (step 4 in Table 2), so that nothing is fitted on the test months.

The autoencoder is trained on normal logins only. It squeezes each row of clues through a small middle layer and rebuilds it. The rebuild error is the surprise score. A login above a set threshold raises an alarm, with the clues that caused it.

Logins from four attacker types are added at the test stage only. They go through the same clue step before they are scored. The evaluation compares versions A, B and C with two baselines, and checks alarm quality, fairness and energy use.

## (b) Input data and preprocessing

### The data and its format

The input is a table of login events. Each row is one login attempt, and the timestamps give the rows an order in time. The source is the public RBA dataset (das-group, 2022). RBA means risk-based authentication: asking for an extra check only when a login looks risky. The licence is CC BY 4.0, and Wiefling et al. (2022) must be cited.

The dataset holds more than 33 million login attempts by more than 3.3 million users (das-group, 2022). It is synthetic: it was made from the real logins of a Norwegian single sign-on service, where one account opens several services. The original data had 31.3 million attempts, recorded from February 2020 to February 2021 (Wiefling et al., 2022, pp. 6-7). The sources read do not explain why the released copy is larger. The authors call the released values "plausible, but still totally artificial" (das-group, 2022).

Some columns can be trusted more than others (das-group, 2022):

- **Stronger:** for category columns, such as country and browser, the probability of each value matches the original data, both overall and per user. The shared and personal clues depend on this.
- **Weaker:** timestamps contain randomness. Clues based on the hour or on recent logins may therefore carry little signal.
- **Weaker:** round-trip times (RTT, the network delay) look realistic but were randomly assigned among users in the same location.
- **Not used:** cities and regions do not keep their real logical relations.

*Table 1. The 15 columns. Types and listed values are from das-group (2022).*

| Column | Type | Example or range | Use in this project |
|---|---|---|---|
| IP Address | String | 0.0.0.0 to 255.255.255.255; 10.0.0.0/8 holds placeholders | Not used as a clue |
| Country | String | US | Clue; attacker building |
| Region | String | New York | Not used |
| City | String | Rochester | Not used |
| ASN (network number) | Integer | 0 to 600,000; 500,000 or more is a placeholder | Clue, treated as a category |
| User Agent String | String | Mozilla/5.0 (Windows NT 10.0; Win64; ... | Not used; the next three columns are used instead |
| OS Name and Version | String | Windows 10 | Clue |
| Browser Name and Version | String | Chrome 70.0.3538 | Clue; attacker building |
| Device Type | String | mobile, desktop, tablet, bot, unknown | Clue; attacker building |
| User ID | Integer | More than 3.3 million users | ID: links a user's logins |
| Login Timestamp | Integer | 64-bit timestamp. [TO FILL: unit, checked in the CSV] | Clues (hour, weekday, recent logins); time split |
| Round-Trip Time (ms) | Integer | 1 to 8,600,000 | Clue |
| Login Successful | Boolean | True or false | Selects normal logins |
| Is Attack IP | Boolean | True or false | Attacker building; removed from normal logins |
| Is Account Takeover | Boolean | True or false | Label: very targeted attacker; removed from normal logins |

The full dataset is far above the required 1,000 data points, and the sample will also be kept above it. The full file will not be submitted. The notebook will instead load a small sample file saved beside it, which CC BY 4.0 allows with credit. [TO FILL: sample rows, users, file size, takeover rows, attack-IP rows]. The original data had 87 identified takeovers (Wiefling et al., 2022, p. 7). The number in the released file still has to be counted.

### Preprocessing

*Table 2. Preprocessing steps, in order.*

| Step | What will be done | Reason |
|---|---|---|
| 1. Read in chunks | Read the CSV part by part | The full file may not fit in memory. [TO FILL: unzipped file size] |
| 2. Sample users | Choose users at random within bands of login count (a stratified sample), as Wiefling et al. (2022, p. 10) did. [TO FILL: bands and share of users] | Keeps both infrequent and frequent users |
| 3. Keep whole histories | Keep every login of each chosen user | Personal clues need the user's past |
| 4. Fix the time split | Earlier months for training, later months for testing. [TO FILL: split date] | Copies real use, where a model scores future logins (Jesus et al., 2022, p. 6, also split by time) |
| 5. Select normal logins | Keep successful logins that are not from an attack IP and not marked as takeover. Use the same rule for the normal logins in the test months | The model should learn normal behaviour only. The flags only remove rows; they are not a training target |
| 6. Clean values | Put the empty device types (1,526 in the full dataset; das-group, 2022) under "unknown". Keep placeholder ASNs as ordinary categories, and never look them up elsewhere. [TO FILL: empty values in other columns] | Keeps the rows, without treating artificial values as real networks |
| 7. Shared clues | Turn each category into its share of all training logins. [TO FILL: confirm this choice for version A] | An autoencoder needs numbers |
| 8. Hour and weekday | Place the hour on a clock face, using its sine and cosine. Add the weekday. | 23:00 and 01:00 become close, although 23 and 1 are far apart as numbers |
| 9. Personal ratios | Turn each category into a smoothed ratio, explained below | Compares everyone with this user |
| 10. New-for-this-user flags | Mark a country, network, device type, operating system or browser the user has not used before. [Student to confirm: the plan names only device, country and network] | A new value is a simple warning sign |
| 11. Login counts | Count earlier logins, and compare the last 24 hours with the user's normal rate | Shows how much history supports the ratios, and sudden bursts |
| 12. Group clue | Group users with k-means, then measure how odd the login is for that group. [TO FILL: formula] | Adds evidence for users with little history |
| 13. Scale | Put all numeric clues on a similar scale. [TO FILL: scaling method] | Large numbers would otherwise dominate; k-means also works badly with very different scales (Schubert, 2023, p. 5) |

**From category to ratio.** The ratio is based on the score of Freeman et al. (2016, p. 3), without its attack terms:

ratio = smoothed share of the value among everyone / smoothed share of the value for this user

Both shares are smoothed, so that neither is zero (Freeman et al., 2016, p. 4). For the user's share, c is how often the user has had this value, N is the user's number of earlier logins, and M is the assumed number of unseen values:

- value seen before: (c / N) x (1 - M / (N + M))
- value not seen before: 1 / (N + M)

**Worked example (all numbers are made up).** A user has 18 earlier logins, all on Firefox, and M is 2.

| Browser at this login | Smoothed share for everyone | Smoothed share for this user | Ratio |
|---|---|---|---|
| Firefox (seen) | 0.09 | (18 / 18) x (1 - 2 / 20) = 0.90 | 0.09 / 0.90 = 0.1 |
| Chrome (new) | 0.40 | 1 / 20 = 0.05 | 0.40 / 0.05 = 8 |
| Rare browser (new) | 0.01 | 1 / 20 = 0.05 | 0.01 / 0.05 = 0.2 |

Chrome gets a much higher ratio than Firefox, as intended. The last row shows a limit. A new value that is rare for everyone can still get a low ratio, so the ratio alone does not prove that a value is usual. The new-for-this-user flags and the shared clues are kept beside it for this reason. The ratio also says little about a user with no earlier logins, because every value then gets the same smoothed share, 1 / M. The count of earlier logins (step 11) lets the model see this. The value of M is not yet set: [TO FILL: M].

**Avoiding leakage.** Leakage means that a model sees information it would not have in real use. Two rules prevent this. First, the personal clues of each login use only that user's earlier logins. Second, the counts for everyone, the k-means groups and the scaler are fitted on the training months only, then applied unchanged to the test months.

## (c) Prototype plan

The prototype will be one notebook that runs from top to bottom. No results exist yet. The steps follow the order of the notebook.

**Input data and preprocessing**

1. **Load the data.** Load the sample file and show its size, columns and label counts.
2. **Build the clues.** Apply the steps in Table 2. Small tests will check them, for example that 23:00 and 01:00 are close.

**Technique**

3. **Form peer groups.** K-means will group users by number of devices, countries and networks, logins per week, and main device type. The elbow and silhouette methods will guide the number of groups, k. Schubert (2023, pp. 1, 3) argues against the elbow and shows that silhouette can mislead, so each group will also be described in plain words. [TO FILL: k]. [TO FILL: how users with no training logins get a group].
4. **Train the autoencoder.** It will learn from normal training logins only, with fixed random seeds. Early stopping will end training when the error on held-out training logins stops improving. [TO FILL: layer sizes, middle layer size, learning rate, held-out share].
5. **Train three versions.** Version A uses shared clues. Version B adds personal clues. Version C adds the group clue.
6. **Run the baselines.** These are the Freeman score and a quick logistic regression. [TO FILL: labelled takeovers used to train logistic regression].

**Output and visualisation**

7. **Score and explain.** Each test login will get a surprise score, and logins will be ranked. Each alarm will list the clues with the largest errors, such as "new country and new network". The alarm threshold will be set on held-out training logins, never on the test months. [Student to confirm this choice].
8. **Test against four attacker types.** Table 3 shows how each is built. Results will be kept separate for each type, and for new and long-time users.
9. **Measure and plot.** The planned charts are:
   - k-means elbow and silhouette plots
   - precision-recall curves for each version and baseline
   - bars of the catch rate at 5% false alarms (as in Jesus et al., 2022, p. 6), by version and attacker type
   - extra checks for real users when 99% of attackers are caught (the re-authentication rate)
   - catch rate by number of earlier logins
   - the clues that cause most alarms

   Tables will give PR-AUC (one number for the precision-recall curve), precision among the top 100 alarms (Dal Pozzolo et al., 2015, pp. 3, 5), false alarms by user group, run time and energy use.

*Table 3. The four attacker types. The first three are simulated.*

| Attacker | How Wiefling et al. (2022, p. 9) built it | How this project will build it |
|---|---|---|
| Naive: knows only the password | Random IP from anywhere, from failed logins on known attack IPs | Rows marked as attack IP, spread across countries and networks so that one network does not dominate |
| VPN: also knows the country | Attack IPs in the main country, with popular user agents | Attack-IP rows in the victim's country, with popular browsers |
| Targeted: also knows the device and browser | Attack IPs in the main country, with the most frequent IPs and user agents of failed logins | Attack-IP rows in the victim's country, with the victim's likely device and browser |
| Very targeted: knows everything gathered about the victim | Replay of the 87 real takeovers | Rows marked as takeover in the released, synthetic data. [TO FILL: number in the test months] |

[TO FILL: number of simulated attacks of each type, and how each gets a victim and a login time].

**What counts as success.** The prototype works if the notebook runs without changes, normal logins rebuild better than shuffled ones, and naive attackers rank above normal logins. The idea succeeds if B or C catches more takeovers than A by more than the spread over five random seeds, and also beats the Freeman score. For this comparison, every model is read at the point where 5% of normal test logins raise an alarm. The alarm threshold in step 7 is separate. [TO FILL: which attacker types must improve]. If not, the report will say so, because that still answers the question.

[Student to confirm before submitting: the domain (data mining) and the techniques (autoencoder and k-means) differ from those in your final year project, as the brief requires (p. 3). Then delete this note.]

## References (Part C)

Page numbers for Schubert refer to the arXiv version that was read, not the journal pages.

- Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C. and Bontempi, G. (2015) 'Credit card fraud detection and concept-drift adaptation with delayed supervised information', in *2015 International Joint Conference on Neural Networks (IJCNN)*. Killarney, Ireland, 12-17 July. IEEE, pp. 1-8. doi: 10.1109/IJCNN.2015.7280527.
- das-group (2022) *Login Data Set for Risk-Based Authentication*, GitHub repository. Available at: https://github.com/das-group/rba-dataset (Accessed: 28 December 2026).
- Freeman, D.M., Jain, S., Dürmuth, M., Biggio, B. and Giacinto, G. (2016) 'Who Are You? A Statistical Approach to Measuring User Authenticity', in *Proceedings of the Network and Distributed System Security Symposium (NDSS '16)*. San Diego, CA, 21-24 February. Internet Society. doi: 10.14722/ndss.2016.23240.
- Jesus, S., Pombal, J., Alves, D., Cruz, A.F., Saleiro, P., Ribeiro, R.P., Gama, J. and Bizarro, P. (2022) 'Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation', in *Advances in Neural Information Processing Systems*, 35, pp. 33563-33575.
- Schubert, E. (2023) 'Stop using the elbow criterion for k-means and how to choose the number of clusters instead', *ACM SIGKDD Explorations Newsletter*, 25(1), pp. 36-42. doi: 10.1145/3606274.3606278.
- Wiefling, S., Jørgensen, P.R., Thunem, S. and Lo Iacono, L. (2022) 'Pump Up Password Security! Evaluating and Enhancing Risk-Based Authentication on a Real-World Large-Scale Online Service', *ACM Transactions on Privacy and Security*, 26(1), Article 6, pp. 1-35. doi: 10.1145/3546069.

<!--
Check before submitting:
- das-group (2022): the year and the title were not confirmed on the repository page. sources.md has no entry for the README, so this one was made for Part C.
- Dal Pozzolo et al. (2015): venue, pages and DOI come from a web search summary.
- Jesus et al. (2022): volume and pages come from a web search summary.
- Schubert (2023): volume, issue, pages and DOI come from search results only. Pages cited in the text are arXiv pages.
-->
