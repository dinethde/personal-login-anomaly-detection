# Part A: Application area review

## Introduction

A password is meant to prove who a person is, but it only proves that somebody knows it. When a thief logs in with a stolen password, the service sees a correct login. This problem is called account takeover. The chosen domain is data mining, which means finding useful patterns in large amounts of data, here the record of past logins.

These records hold other signs, such as the country, network and device of each login. However, honest people also travel and buy new phones. Stopping them by mistake is a false alarm. A method must therefore find thieves without disturbing many honest people.

## From fixed rules to personal scores

The simplest way to use these signs is a fixed rule, but one sign can be too weak. At a research laboratory, a rule for impossible journeys alone raised too many alarms, while any two of three signs together gave 89 in seven months (Javed, 2016, pp. 73, 79).

A rule only answers yes or no, while a score shows how unusual a login is. Freeman et al. (2016, p. 3) compare how common a value is among all users with how common it is for this person. On LinkedIn logins, this caught 75% of attacks at 10% false alarms, without learning from confirmed thefts (p. 11).

Such a score depends on the person's past, which is often short. In a Norwegian service, the median user had two logins (Wiefling et al., 2022, p. 7). For users with four earlier logins, catching at least 82.76% of 87 real thefts meant questioning honest users at every login (p. 10). In online banking, 84% of one kind of simulated fraud was detected for customers with a long history, but 42% for new ones (Carminati et al., 2015, p. 17).

## Learning without confirmed thefts

These scores are designed by hand, while machine learning finds patterns in the data itself. Since confirmed thefts are rare, a method that does not need them is a natural starting point.

**K-means clustering** places similar cases in groups, so a case far from every group is unusual. Yen et al. (2013, p. 7) applied a similar method to company computers. Of 784 alarms, 25.25% were harmful software or suspicious activity, but 35.33% were probably harmless. Carcillo et al. (2021, pp. 8, 11, 18) grouped payment cards, using 76 million real payments. Their group score improved fraud detection overall, but not among the 100 riskiest cards of each day. Unusual behaviour is therefore not always criminal.

## Learning from confirmed thefts

To separate the criminal from the unusual, a model needs examples of both. **Logistic regression** learns from them how much weight each sign deserves. At LinkedIn, it raised the share of attacks caught from 75% to 89% at the same false alarms (Freeman et al., 2016, p. 11).

**Gradient boosting** can also learn how signs act in combination. It builds many small decision trees, each correcting errors of the earlier ones. The evidence for it is mixed. On takeovers at an online car marketplace, boosting reached an F1 of 0.75 and later 0.70, while a linear model, closely related to logistic regression, reached 0.77 and later 0.83 (Kawase et al., 2019, p. 7). F1 combines how many thefts are found with how many alarms are correct, and 1 is perfect. On 492 real card frauds, one boosting model ranked payments slightly better than logistic regression, with 0.766 against 0.736 where 1 is perfect (AUC-PR, Hashemi et al., 2023, pp. 3, 8).

Confirmed thefts can also reveal risky places. Without a list of risky addresses, detection of stolen LinkedIn accounts fell from 77% to 60% (Freeman et al., 2016, p. 12). However, a whole network "may be too broad" a group to judge, as West et al. (2010, p. 5) warn for junk mail.

## Combining detectors

Since each approach sees something different, they could be combined. At a bank, three joined models found "around 7%" more fraud than the bank's rules, although their weights were set on test data (Wei et al., 2013, pp. 21-24). Across 30 general datasets, however, trained combinations did at best about as well as choosing the best single model (Džeroski and Ženko, 2004, p. 1). Each part must therefore prove its worth.

## Comparison of the studies

Table A1 brings together the six studies closest to this project.

*Table A1. Six studies compared.*

| Study | Approach | Data | Notable result | Main weakness |
| --- | --- | --- | --- | --- |
| Freeman et al. (2016) | Personal score, then logistic regression | Real logins; real and simulated attacks (pp. 8, 9, 11) | 75% of attack logins caught, 89% with regression, at 10% false alarms (p. 11) | Many false alarms; people without history left out (p. 9) |
| Wiefling et al. (2022) | Personal score | Real logins; 87 real thefts, other attackers simulated (pp. 7, 9) | At 12 earlier logins, 78.16% of real thefts caught with a median of 6 logins between questions (p. 11) | Few real thefts; one service in one country |
| Yen et al. (2013) | Groups, close to k-means | Real computer logs, no logins of thieves (pp. 6, 7) | 25.25% of 784 alarms were bad software or suspicious (p. 7) | Nobody knows what was missed (p. 3) |
| Kawase et al. (2019) | Four models, with boosting | Real takeovers, number not given (pp. 3, 7) | F1 of boosting 0.75, then 0.70; linear model 0.77, then 0.83 (p. 7) | Models compared at different alarm levels |
| Hashemi et al. (2023) | Logistic regression and boosting | 492 real card frauds (p. 3) | 0.736 for regression, up to 0.766 for one boosting model (p. 8) | Random split of only two days (pp. 3, 7) |
| Sasikumar and Nagarajan (2026) | Boosting and voting models | Artificial copy of real logins (section 3.1) | Accuracy 84.3% for boosting, 97.77% for the vote (Table 3) | Random split (section 3.4); accuracy hides missed cases |

The studies disagree on the best technique. Hashemi et al. (2023) found one boosting model slightly better than logistic regression, while Kawase et al. (2019) found a linear model stronger than boosting. Their tests may explain part of this difference. Hashemi et al. divided their payments at random (p. 7), so a model could learn from later payments and be tested on earlier ones. Kawase et al. gave each model its own alarm level (p. 7). It is therefore unclear which would lead if all models disturbed the same number of honest people.

A high score can also mislead. Sasikumar and Nagarajan (2026, Table 6) report 96.48% accuracy on the dataset used in this project. By my calculation from their Figure 7, always choosing the more common class would already reach 95.8%, and the model missed 40.8% of the smaller class.

The two studies of personal scores also leave questions open. Freeman et al. (2016) allowed 10% false alarms, which would disturb many honest people, and Wiefling et al. (2022) had only 87 real thefts from one service.

Because their data, attacks and alarm levels differ, the studies cannot be ranked directly. This project therefore tests its techniques on later months, at one shared alarm level, and reports thieves caught and honest people stopped instead of accuracy.

## Direction for this project

K-means, logistic regression and gradient boosting are all promising, but no study found here compares the three on stolen logins at 1% false alarms. Part B fills this gap and reports simulated thieves separately from confirmed thefts.

## Use of large language models
