# Sasikumar and Nagarajan (2026): boosting, SVM and fuzzy rules on the same login dataset as ours

**Full reference:** Sasikumar, K. and Nagarajan, S. (2026) 'A hybrid machine learning and explainable AI framework for optimizing risk-based authentication', *PLOS ONE*, 21(5), e0349095. doi: [10.1371/journal.pone.0349095](https://doi.org/10.1371/journal.pone.0349095)
**Opened:** 30 December 2026, the open web page https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0349095 (a web page has no page numbers, so sections and tables are given)
**Read:** abstract, sections 3.1 to 3.5.1, 3.6, 4.1 to 4.5 (4.5 only in part), parts of 5 and 6, and the pictures of Table 3, Table 6 and Figure 7. Not read: introduction, related work, 3.7 to 3.9 in full, Table 8, references
**Used by card:** R4

## In short
The authors train tree models, an SVM and neural networks on the Norway login dataset, the one we use, to tell takeovers from normal logins.
They report 97.77% accuracy for three models that vote together and say that voting beats every single model.
The numbers do not answer our question: the bigger class is counted as "positive", the split is random and not by date, and no false alarm rate is given.
Their own table of right and wrong answers shows that about 4 in 10 logins of the smaller class are missed.

## What they did
- **Data:** the login dataset of Wiefling et al. (section 3.1): random parts of 2 to 30 million logins (Table 6). Made up from real logins by the dataset's authors.
- **Thefts:** the column "Account Takeover" is named as the target (section 3.1). How many takeovers were in training and test is not said in the source. Nor is there a word about adding or removing rows to balance the classes in the parts we read.
- **Method:** raw columns are used as clues: country, region, city, browser text, system, device, network number, hour, weekday (section 3.4). There is **no clue about the person's own habits**. The network number is treated as an ordinary number and scaled, although it is only a name. The best model averages the chances of gradient boosting, an SVM and XGBoost.
- **Test:** a random 80 to 20 split that keeps the class shares (section 3.4), repeated runs and five-fold cross-validation (4.1). Logins of one person, and of one attack, can be on both sides. Not split by date.

## What the source says

| Finding | Number | Where |
|---|---|---|
| Voting of gradient boosting, SVM and XGBoost, 2 million logins | accuracy 97.77%, precision 99.41%, recall 98.04% | Table 3 |
| Gradient boosting alone | accuracy 84.3% | Table 3 |
| SVM alone | accuracy 84.1% | Table 3 |
| XGBoost alone / random forest alone | 81.87% / 81.6% | Table 3 |
| The same voting model on 4 million logins | accuracy 79.9% | Table 6 |
| The same voting model on 30 million logins | accuracy 96.48% | Table 6 |
| Right and wrong answers at 30 million: true "positive" answered right / wrong | 5,626,872 / 122,314 | Figure 7 |
| Right and wrong answers at 30 million: true "negative" answered right / wrong | 148,415 / 102,399 | Figure 7 |

Logistic regression is not in Table 3 as a model of its own. A single decision tree is not there either.

**What we work out from Figure 7 (our sums, not theirs):** 5,749,186 of 6,000,000 test logins (95.8%) are "positive", so "positive" cannot be the takeovers. Of the 250,814 "negative" logins, 148,415 (59.2%) are found and 102,399 (40.8%) are missed. Of the 5,749,186 "positive" logins, 122,314 (2.1%) are put in the wrong class.
Always answering "positive" would already give 95.8% accuracy, against 96.48% for the model.

## How far can we trust it?
**Limits the authors name**
- Results move with the size of the data, "primarily influenced by differences in data distribution, class balance, and sample representation" (4.3).
- They leave a lighter and faster model for later (section 6).

**Limits we see**
- The whole dataset marks only 141 takeovers. A class of 250,814 logins in the test part cannot be those. What this class really is, is not said in the source. It may be another column or changed data. So **we do not know what was detected**.
- Accuracy, precision and recall are for the big class. They look good for almost any model.
- A random split lets the model see other logins of the same attack, on the same network, before the test.
- The jump from 84% for each single model to 98% for their average is very large and not explained.

## What we learn for version 3
- **Use:** as the clearest warning example for Part A and Part D: a paper on our own dataset whose headline number hides 4 missed in 10. It is why we report thieves caught at 1% false alarms, as "x of y".
- **Use:** keep the split by date, and clues that compare a login with the person's own past.
- **Avoid:** using this paper as proof that boosting or voting is better on our data. The test cannot show it.
- **Avoid:** putting a network number into a model as if it were a quantity. A tree can still cut on it and learn "network between 197000 and 198000" by heart.
- **Against our plan:** on the face of it, joined models beat single ones by far, and gradient boosting was a little better than the other single models. We give this little weight, for the reasons above.
- **Still open:** how regression, one tree and many trees compare on this dataset with a fair test. This paper does not answer it.

This part is our own thinking, not the source's.
