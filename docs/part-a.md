# Part A: Application area review

## Introduction

A password is meant to prove who a person is, but it only proves that somebody knows it. When a thief logs in with a stolen password, the service sees a correct login. This problem is called account takeover, and it is one form of online fraud. The chosen domain is data mining, which means finding useful patterns in large amounts of data, here the records of logins and payments.

These records hold other signs, such as the country, network and device of each login. However, honest people also travel and buy new phones. Stopping them by mistake is a false alarm. A method must therefore find thieves without disturbing many honest people.

## From fixed rules to personal scores

The simplest way to use these signs is a fixed rule written by an expert. Rules are easy to understand, but one sign can be too weak. At a research laboratory, a rule for impossible journeys alone raised too many alarms, while any two of three signs together gave 89 in seven months (Javed, 2016, pp. 73, 79).

A rule only answers yes or no, while a score shows how unusual a login is. Freeman et al. (2016, p. 3) compare how common a value is among all users with how common it is for this person. On LinkedIn logins, this caught 75% of attacks at 10% false alarms, without learning from confirmed thefts (p. 11).

Such a score depends on the person's past, which is often short. In a Norwegian service, the median user had two logins (Wiefling et al., 2022, p. 7). For users with four earlier logins, catching at least 82.76% of 87 real thefts meant questioning honest users at every login (p. 10).

## Learning without confirmed thefts

These scores are designed by hand, while machine learning finds patterns in the data itself. Since confirmed thefts are rare, a method that does not need them is a natural starting point.

Clustering places similar cases in groups, so a case far from every group is unusual. Yen et al. (2013, p. 7) used a method close to **k-means** on company computers, and 25.25% of its 784 alarms were harmful software or suspicious activity. Groups can also support people with a short past. Carminati et al. (2015, pp. 11, 17) used DBSCAN, which finds dense groups, to compare bank customers with similar ones. Even so, they found 84% of one kind of simulated fraud for well-known customers, but 42% for new ones.

Neural networks offer another way. An autoencoder learns to copy normal behaviour, so a badly copied login is suspicious. Cain et al. (2024, pp. 10, 14) trained one for each of 18 employees and found nearly all simulated logins from distant places for 13 of them. Still, unusual behaviour is not always criminal.

## Learning from confirmed thefts

To separate the criminal from the unusual, a model needs examples of both. **Logistic regression** learns from them how much weight each sign deserves. At LinkedIn, it raised the share of attacks caught from 75% to 89% at the same false alarms (Freeman et al., 2016, p. 11).

Other models can also learn how signs act in combination. Random forests and **gradient boosting** do this with many small decision trees. The evidence for them is mixed. On takeovers at an online car marketplace, Kawase et al. (2019, p. 7) found that naive Bayes, a simple probability model, was best in one period and a linear model in the next, while both tree methods missed more thefts. On 492 real card frauds, however, one boosting model ranked payments slightly better than logistic regression (Hashemi et al., 2023, pp. 3, 8).

## Learning from connections

So far, each case is judged mainly by its own details. Confirmed thefts can also reveal what a case is connected to. Van Vlasselaer et al. (2015, pp. 7-9) linked cards and shops through 3.3 million payments and let suspicion spread from known frauds. This improved a random forest from 0.953 to 0.986 on AUC, a ranking measure where 1 is perfect.

Logins are connected through addresses and networks. Without a list of risky addresses, detection of stolen LinkedIn accounts fell from 77% to 60% (Freeman et al., 2016, p. 12). However, a whole network "may be too broad" a group to judge, as West et al. (2010, p. 5) warn for junk mail.

## Combining detectors

Since each approach sees something different, they could be combined. At a bank, Wei et al. (2013, pp. 21-24) joined fraud patterns, a neural network and decision trees, and found "around 7%" more fraud than the bank's rules. Across 30 general datasets, however, trained combinations did at best about as well as choosing the best single model (Džeroski and Ženko, 2004, p. 1). Each part must therefore prove its worth.

## Comparison of the studies

Table A1 brings together one or two studies from each of these approaches.

*Table A1. Eight studies compared.*

| Study | Approach | Data | Notable result | Main weakness |
| --- | --- | --- | --- | --- |
| Freeman et al. (2016) | Personal score, then logistic regression | Real logins; real and simulated attacks (pp. 8, 9, 11) | 75% of attack logins caught, 89% with regression, at 10% false alarms (p. 11) | Many false alarms; people without history left out (p. 9) |
| Carminati et al. (2015) | Personal profiles and DBSCAN | Real bank payments, simulated frauds (pp. 4, 12) | 84% found for well-known customers, 42% for new ones, for one kind of fraud (p. 17) | No real fraud to test on |
| Yen et al. (2013) | Groups, close to k-means | Real computer logs, no logins of thieves (pp. 6, 7) | 25.25% of 784 alarms were bad software or suspicious (p. 7) | Nobody knows what was missed (p. 3) |
| Cain et al. (2024) | One autoencoder for each person | Real logins of 18 employees, simulated odd logins (pp. 6, 10) | F1 of 0.97 or more for 13 of 18 people (p. 14) | Alarm level chosen on the test logins (p. 10) |
| Kawase et al. (2019) | Naive Bayes, random forest, boosting and a linear model | Real takeovers, number not given (pp. 3, 7) | Best F1: naive Bayes 0.84, then linear model 0.83. Boosting 0.75, then 0.70 (p. 7) | Models compared at different alarm levels |
| Van Vlasselaer et al. (2015) | Network analysis with three classifiers | 3.3 million real card payments (p. 7) | At 1% false alarms: random forest 87.4%, neural network 76.8%, logistic regression 75.7% (p. 8) | Only five weeks of data (p. 7) |
| Wei et al. (2013) | Three models combined | 8 million payments and 1,500 real frauds (p. 23) | "Around 7%" more fraud found than by rules (p. 24) | Weights set on test data (p. 23) |
| Sasikumar and Nagarajan (2026) | Boosting and voting models | Artificial copy of real logins (section 3.1) | Accuracy 84.3% for boosting, 97.77% for the vote (Table 3) | Random split (section 3.4); accuracy hides missed cases |

*F1 combines how many frauds are found with how many alarms are correct, and 1 is perfect.*

The studies disagree on the best technique. Random forest led clearly for Van Vlasselaer et al. (2015), but was among the weaker models for Kawase et al. (2019). Because their data, attacks and alarm levels differ, the studies cannot be ranked directly.

A high score can also mislead. Sasikumar and Nagarajan (2026, Table 6) report 96.48% accuracy on the dataset used in this project. By my calculation from their Figure 7, always choosing the more common class would already reach 95.8%.

## Direction for this project

The review shows that no single method wins everywhere and that simple methods remain competitive. No study found here compares different techniques on stolen logins at 1% false alarms. Part B fills this gap with one technique that needs no confirmed thefts, k-means, and two that learn from examples, logistic regression and gradient boosting.

## Use of large language models
