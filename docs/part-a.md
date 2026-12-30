# Part A: Application area review

My domain is data mining, applied to login security and fraud. The problem is account takeover: a thief logs in with a stolen password. The password is right, so the service must look for other signs. An honest login that is stopped by mistake is a false alarm.

## Rules and scores on a person's past

Simple rules are in real use. Okta checks whether a country is missing from a user's last 10 successful logins, but its pages show no test results (Okta, 2026, page 1). At a laboratory, Javed (2016, pp. 73, 79) found that one sign alone, an impossible journey, rang too often. Any two of three signs together gave 89 alarms in seven months and caught the only known theft (p. 82). One theft is not a catch rate.

Freeman et al. (2016, p. 3) use a score instead: how common is a value, such as an address, for everybody, and how common is it for this person? On LinkedIn logins this caught 75% of attack logins at 10% false alarms, without using marked thefts (p. 11). Wiefling et al. (2022, p. 6) used the same score on a Norwegian service. For people with four earlier logins, catching at least 82.76% of 87 real thefts meant asking honest users for a second proof at every login (p. 10).

One likely reason is short history. The middle Norwegian user had only two logins (Wiefling et al., 2022, p. 7), while Freeman et al. (2016, p. 9) left out accounts with no history. Bank data shows the same gap. For one kind of made-up fraud, Carminati et al. (2015, p. 17) found 84% for customers with a long history and 42% for new ones.

## Groups and oddness, without marked thefts

**K-means** puts similar cases into groups, and a case far from every group is odd. Yen et al. (2013, p. 7) used a method close to k-means on a company's computers. Of 784 alarms, 25.25% were bad software or suspicious, but 35.33% were probably harmless. Carcillo et al. (2021, pp. 8, 11, 18) grouped payment cards with k-means, on 76 million real payments. One group score helped over all alarm levels, but not among the 100 riskiest cards a day. I found no published test of k-means on stolen logins.

An autoencoder, a neural network that learns to copy normal cases, looks better at first. Cain et al. (2024, p. 14) report an F1 of 0.97 or more for 13 of 18 people. F1 joins how many thefts were found and how many alarms were right. But the odd logins were made up, and the alarm line was chosen on the same logins (p. 10). Odd does not mean stolen.

## Learning from marked thefts

**Logistic regression** learns one weight for each clue. In the LinkedIn study it raised the catch from 75% to 89% at the same false alarms (Freeman et al., 2016, p. 11).

**Gradient boosting** builds many small trees, each repairing the mistakes of the earlier ones. The evidence for it is mixed:

- On real takeovers at a car marketplace, its F1 was 0.75 and later 0.70. A linear model, a close relative of logistic regression, had 0.77 and later 0.83 (Kawase et al., 2019, p. 7).
- On 492 real card frauds, one kind of boosting ranked payments slightly better than regression: an AUC-PR of 0.766 against 0.736, where 1 is perfect (Hashemi et al., 2023, pp. 3, 8).

The two do not settle the question. Kawase et al. compare the models at different alarm levels, and Hashemi et al. (2023, p. 7) mix the dates at random.

Marked cases can also give the *other side* a bad name. The earlier risk of the shop was the strongest clue for Carcillo et al. (2021, pp. 14, 18). Without a list of risky addresses, the catch of stolen LinkedIn accounts fell from 77% to 60% (Freeman et al., 2016, p. 12). But a whole network "may be too broad" a group to judge, as West et al. (2010, p. 5) found for junk mail.

## Joining several detectors

Wei et al. (2013, pp. 21-24) joined three models at a bank. The share of fraud found was "around 7%" higher than with the bank's rules. However, they set the weights on test data (p. 23). Džeroski and Ženko (2004, p. 1) found that, on 30 general datasets, the usual trained ways of joining did at best about as well as picking the best single model. This speaks against my own design, which joins three detectors.

## How fair the tests are

Arp et al. (2022, p. 8) found at least three of ten common mistakes in all 30 security papers they checked. Three weak points matter here:

- **Mixed dates.** For one detector of bad phone apps, F1 fell from 0.91 to 0.58 when it was tested on later data (Pendlebury et al., 2019, p. 6).
- **Made-up attacks.** AL-Smadi (2026, pp. 1, 11) reached almost perfect scores on simulated hijacks, and warns that these "can overstate achievable accuracy". In a factory network, a forest of trees found 97.8% of one attack group, but only 2.2% without that group in training (Kus et al., 2022, p. 7).
- **Accuracy on rare cases.** Sasikumar and Nagarajan (2026, Table 6) report 96.48% accuracy on the dataset I use. From their Figure 7, I calculate that always giving the more common answer would reach 95.8%, and that 40.8% of the smaller class was missed.

*Table A1. Six studies compared.*

| Study | Approach | Data | Notable result | Main weakness |
|---|---|---|---|---|
| Freeman et al. (2016) | Personal score, then logistic regression | Real logins; real and simulated attacks (pp. 8, 9, 11) | 75% caught, 89% with regression, at 10% false alarms (p. 11) | Many false alarms; people without history left out (p. 9) |
| Wiefling et al. (2022) | Personal score | Real logins; 87 real thefts, other attackers simulated (pp. 7, 9) | At 12 earlier logins, 78.16% of real thefts caught with a median of 6 logins between questions (p. 11) | Few real thefts; one service in one country |
| Yen et al. (2013) | Groups, close to k-means | Real computer logs, no logins of thieves (pp. 6, 7) | 25.25% of 784 alarms were bad software or suspicious (p. 7) | Nobody knows what was missed (p. 3) |
| Kawase et al. (2019) | Four models, with boosting | Real takeovers, number not given (pp. 3, 7) | F1 of boosting 0.75, then 0.70; linear model 0.77, then 0.83 (p. 7) | Models compared at different alarm levels |
| Hashemi et al. (2023) | Logistic regression and boosting | 492 real card frauds (p. 3) | 0.736 for regression, up to 0.766 for one boosting model (p. 8) | Random split of only two days (pp. 3, 7) |
| Sasikumar and Nagarajan (2026) | Boosting and voting models | Artificial copy of real logins (section 3.1) | Accuracy 84.3% for boosting, 97.77% for the vote (Table 3) | Random split (section 3.4); accuracy hides missed cases |

These results cannot be ranked, because the data, the attacks and the alarm levels differ.

## What I take into Part B

I compare **k-means**, **logistic regression** and **gradient boosting**. No study I read tests all three on stolen logins at 1% false alarms, so I test them myself: on later months, at the same limit, beside a simple rule. I report simulated thieves apart from the thefts that the company marked. Joining detectors may add nothing, so each must earn its place.

## Use of large language models

I used Claude Code, an AI assistant made by Anthropic that runs Claude models, for most of the work on this coursework (26 to 30 December 2026).

| Work | What the LLM did | My part |
|---|---|---|
| Research | Searched for sources, took notes with page numbers, and had a second agent check them | Chose the topic, and asked for deep notes on every source |
| Design | Listed options, their weak points and a recommendation | Chose several specialists, one for each kind of thief, and made the ten main decisions |
| Code | Wrote all code and tests, and ran them | Approved the plan and the task cards |
| Final test | Wrote down the rule for winning before the test, and ran the test | Decided to hand in this version although one condition was missed |
| Improvement | Reviewed the model, built two ideas and tested them on February | Approved in advance that the two best ideas are tried, and that February is opened once |
| Report | Wrote the first draft of Parts A to E, drew the diagram, and compared numbers and sources with the saved results and notes | [STUDENT TO CONFIRM: what I changed and checked myself] |

Two earlier versions of this project were made with the same help. An LLM can be wrong. So the code was tested with examples worked out by hand and with slow recounts (Part D). The full log is in the project's repository.
