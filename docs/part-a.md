# Part A: Application area review

## Introduction

Data mining means finding useful patterns in large amounts of data. This review examines how it is used to protect online accounts and payments from fraud. The problem often begins with a stolen password. In one year, Thomas et al. (2017, pp. 1, 9) found 1.9 billion leaked usernames and passwords. When a Google user's password had been taken through a fake login page, it still opened the account in 24.8% of cases.

Because such a login looks correct, services must study behaviour instead: where people log in, what device they use, and how they pay. Two difficulties shape all the methods below. Fraud is very rare, and honest people also change their behaviour. Stopping an honest person by mistake is called a false alarm.

## Rules and personal profiles

The oldest approach is a rule written by an expert, such as an alarm when somebody appears to travel impossibly fast. Rules are easy to understand and need no training data, but one sign is often too weak. At a research laboratory, this rule alone raised too many alarms, while any two of three signs together gave 89 in seven months (Javed, 2016, pp. 73, 79).

Personal profiles go further by learning what is normal for each user. Freeman et al. (2016, pp. 3, 11) compare how common a value is among all users with how common it is for one person. On LinkedIn logins, this caught 75% of attacks at 10% false alarms. Profiles need history, however. On a Norwegian service, the median user had only two logins (Wiefling et al., 2022, p. 7).

## Clustering and anomaly detection

When no examples of fraud are available, unsupervised methods can search for unusual cases. Clustering places similar cases in groups. Yen et al. (2013, p. 7) used a method close to **k-means** on company computers, and 25.25% of its 784 alarms were harmful software or suspicious activity. At a bank, Carminati et al. (2015, pp. 11, 17) used DBSCAN, which finds dense groups, to compare customers with similar ones. For one kind of simulated fraud, they detected 84% for well-known customers but 42% for new ones.

Neural networks offer another route. An autoencoder learns to copy normal behaviour, so a badly copied case is suspicious. Cain et al. (2024, pp. 10, 14) trained one for each of 18 employees and found nearly all simulated logins from distant places for 13 of them. They did not test real thefts. The shared weakness of these methods is that unusual behaviour is not always criminal.

## Classification from known fraud

When confirmed cases exist, supervised methods can learn the difference between honest and criminal behaviour. Many techniques have been tried. **Logistic regression** gives each sign a weight, and raised the LinkedIn result from 75% to 89% at the same false alarms (Freeman et al., 2016, p. 11). Random forests and **gradient boosting** combine many decision trees, which ask a series of yes-or-no questions. Neural networks learn more complex patterns, but are harder to explain.

No technique wins everywhere. On stolen accounts at a car marketplace, Kawase et al. (2019, p. 7) found that naive Bayes, a simple probability model, was best in one period and a linear model in the next. Both tree methods missed more thefts. On 492 real card frauds, however, one boosting model ranked payments slightly better than logistic regression (Hashemi et al., 2023, pp. 3, 8).

## Analysis of connections

The methods above judge each case mainly by its own details. Network analysis also asks what it is connected to. Van Vlasselaer et al. (2015, pp. 7-9) linked cards and shops through 3.3 million payments and let suspicion spread from known frauds. Adding these connections improved a random forest from 0.953 to 0.986 on AUC, a ranking measure where 1 is perfect.

Logins have connections too, because thieves may reuse an address or network. Without a list of risky addresses, detection of stolen LinkedIn accounts fell from 77% to 60% (Freeman et al., 2016, p. 12). The danger is guilt by association, since a whole network "may be too broad" a group to judge (West et al., 2010, p. 5).

## Combined systems

Since fraudsters behave in different ways, several methods can be joined, so that one may notice what another misses. Wei et al. (2013, pp. 21-24) combined fraud patterns, a neural network and decision trees at a bank, and found "around 7%" more fraud than its rules. Combining does not always help, however, and it makes a system harder to build and explain. Across 30 general datasets, trained combinations did at best about as well as choosing the best single model (Džeroski and Ženko, 2004, p. 1).

## Comparison of the studies

Table A1 compares one or two studies from each group.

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

The studies disagree on the best technique. Random forest led clearly for Van Vlasselaer et al., but was among the weaker models for Kawase et al. The data, the signs available and the alarm levels all differ, so the results cannot be ranked directly.

High scores also need care. Sasikumar and Nagarajan (2026, Table 6) report 96.48% accuracy on the dataset used in this project. By my calculation from their Figure 7, always choosing the more common class would already reach 95.8%.

## Direction for this project

The review suggests that no single method is enough, and that simple methods remain competitive. It also leaves a gap, because no study found here compares different techniques on stolen logins when only 1% of honest logins may be stopped. Part B makes such a comparison with one unsupervised technique, k-means, and two supervised ones, logistic regression and gradient boosting.

## Use of large language models
