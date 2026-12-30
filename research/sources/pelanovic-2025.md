# Pelanovic (2025): a student thesis that trains detectors on our dataset

**Full reference:** Pelanovic, E. (2025) *Verwendung von KI im Kontext von SIEM-Systemen: Der Einfluss von KI auf die Arbeit im Incident Handling*. Master's thesis, Hochschule Campus Wien (supervisor: M. Koschuch). In German. https://pub.hcw.ac.at/obvfcwhsacc/content/titleinfo/12164757
**Opened:** 30 December 2026, the free PDF of the university library (88 pages). Pages below are PDF pages; the printed number is 8 lower
**Read:** pages 4, 10, 25, 26, 37 to 40, 42 to 48, 52 to 58, 70, most of 71, and the code on 80 to 88, as text. The whole text was searched for "K-Means". Not read: the general chapters and the part on ChatGPT. Figures were not looked at
**Used by card:** R2

## In short
A student used the same public login data as we do. The student trained models **with marks** to find "anomalous" logins: random forest, XGBoost and logistic regression. K-means is explained as background, but it was **not run**. The mark used is almost only "the address is on a list of attackers", not "the account was stolen". So the good scores say nothing about finding stolen accounts, or about k-means.

## What they did
- **Data:** the public login data of Wiefling et al. (2022), from Kaggle (p.37). The thesis says about 1.5 million logins; the makers of the data say more than 33 million attempts.
- **Thefts:** not studied alone. A login counts as "anomalous" if it was successful **and** (attack address **or** account takeover) (p.43, code p.80). This gives 804,555 anomalous logins (p.46). Our file has 141 marked thefts, so nearly all of them must be attack addresses (our conclusion).
- **Method:** (1) a random forest inside the program Splunk that predicts "attack address" (p.39). (2) Python: random forest, XGBoost, logistic regression (p.47, 57, code p.86). Clues: browser, system, region, device, network number, response time, login time, country and user number (p.46). No clue about the person's own past.
- **Test:** honest logins were cut down by chance until both groups were equally large (p.46). Then a random split, not by time (code p.86).

## What the source says

| Finding | Number | Page |
|---|---|---|
| K-means | explained in general, no result | p.25, 26 |
| Python, equal groups: AUC (0.5 is guessing, 1 is perfect) of random forest / XGBoost / logistic regression | 0.955 / 0.945 / 0.802 | p.57 |
| Random forest on the last 10%: anomalous logins found | 94.9% | p.57, 58 |
| Same table: honest logins stopped | 9,679 of 80,230, about 12% (our sum) | p.58 |
| Splunk model, first data: anomalies found / honest logins stopped | 80.1% / 71,048 of 405,981, about 17.5% (our sum) | p.54, 55 |
| For the future, methods without marks would be "especially interesting" (our translation) | not tested | p.71 |

## How far can we trust it?
- **Limits the author names:** not tested in a live system; marks are hard to get in practice (p.71).
- **Limits we see:** the mark is the main problem (see above). The random split lets the same user, network and address block stand on both sides, and the user number is a clue. The false alarms are about 12 to 18 times our 1%. For the "new data" the text says 250,000 logins, but the table adds up to 300,000; the text gives 0.84 found, the table gives 94.9% (p.55, 56). Not reviewed by a journal.

## What we learn for version 3
- **Use:** an example of what to avoid, on our own data.
- **Avoid:** mixing "attack address" with "stolen account"; random splits; the user number as a clue; equal groups in the **test**.
- **Against our plan:** nothing. It has no simple rule, no k-means and no autoencoder.
- **Still open:** we found no published k-means test on stolen logins, here or elsewhere.

This part is our own thinking, not the source's.
