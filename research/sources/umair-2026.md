# Umair (2026): 50,000 made-up logins with an "anomaly" mark

**Full reference:** Umair, M. (2026) *Login Anomaly Dataset*. Kaggle. Available at: https://www.kaggle.com/datasets/mmumairkhattak/login-anomaly-dataset (Accessed: 30 December 2026). The page shows "updated 5 months ago", so the year is worked out, not printed.
**Opened:** 30 December 2026, the Kaggle page
**Read:** the whole data card. It shows no discussion. Not read: the files (not downloaded).
**Used by card:** R7

## In short
50,000 generated logins with a user, a time, a country, a device, a system, a browser and a mark "suspicious or not". On paper it looks like our file. But it is fully made up, and the mark is made up too. The page does not say how the mark was decided.

## What they did
- **Data:** 50,000 rows, "fully synthetic", made for learning and portfolios. Years: Not said in the source.
- **Thefts:** none. The mark means "suspicious login", and the number of marked rows is not said in the source.
- **Method:** Not said in the source.
- **Test:** none.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Columns: user, time, country, device, system, browser, success, failed tries, VPN, new device, risk score, anomaly mark | 12 named; no network number (ASN) | Kaggle data card |
| It "does not represent any real organization or user activity" | no number | Kaggle data card |
| Licence | MIT | Kaggle data card |

## How far can we trust it?
**Limits the author names:** made up, for education.
**Limits we see:** it holds a ready "risk score" beside the mark. If the mark was made from that score, any model would find it at once. We cannot tell from the page.

## What we learn for version 3
- **Use:** nothing.
- **Avoid:** calling it a second real dataset. It has no thefts and no network number.
- **Against our plan:** none found.
- **Still open:** how the mark was made.
