# Shrivasta (2026): a small made-up login fraud table on Kaggle

**Full reference:** Shrivasta, K. (2026) *Login Fraud Detection Dataset*, version 2.0. Kaggle. Available at: https://www.kaggle.com/datasets/karanamshrivasta/login-fraud-detection-dataset (Accessed: 30 December 2026). The page shows "updated 9 months ago", so the year is worked out, not printed.
**Opened:** 30 December 2026, the Kaggle page
**Read:** the whole data card. It shows no discussion. Not read: the file and its 25 column names (not downloaded).
**Used by card:** R7

## In short
A table of 450 made-up logins, 180 of them called fraud. The maker says that every value came from Python's random number tools. It is meant for learning, and it says nothing about real thieves.

## What they did
- **Data:** 450 rows, 25 columns, fully synthetic. "No real user data, no real IPs, no real sessions."
- **Thefts:** 180 made-up rows, meant to copy password guessing, takeover, bots and phishing. Nobody was robbed.
- **Method:** Not said in the source, beyond "Python numpy and random libraries".
- **Test:** none.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Rows, and how many are fraud | 450, of which 180 (40%) | Kaggle data card |
| Each row is one login session | No history of a person is promised | Kaggle data card |
| Licence | CC BY-NC-SA 4.0 | Kaggle data card |

## How far can we trust it?
**Limits the author names:** education only; does not represent any real person or network.
**Limits we see:** 40% fraud is far from real life. With random values, a model only finds the maker's own rules again.

## What we learn for version 3
- **Use:** nothing.
- **Avoid:** a high score on a set like this. It would look good and prove nothing.
- **Against our plan:** a mild warning. Our simulated thieves are made up as well. They are built from real-looking logins and compared with them, but a model can learn our rules in the same way.
- **Still open:** the column names.
