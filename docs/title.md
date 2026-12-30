# Three specialists against stolen accounts

**Spotting account takeover: the far-away thief, the risky network and the careful thief**

6COSC020W Applied AI, Coursework 1 (2026/27)

[TO FILL: student number and full name]

This notebook holds the whole submission: the report (Parts A to E), the code and the data. It runs without any other file and without internet. It runs from top to bottom in about eight minutes. The packages are numpy 2.6.0, pandas 3.1.2, scikit-learn 1.10.0 and matplotlib 3.11.2, on Python 3.14.

| Part | What it holds |
|---|---|
| A | How AI is used against account theft and fraud, and how I used LLMs |
| B | Three techniques compared, and my choice |
| C | The system, the data and the code, in 10 sections |
| D | Tests, results, and what they mean |
| E | Fairness and sustainability |

**The result in short.** Thieves differ, so three small specialists each look for one kind, and one alarm line keeps false alarms near 1% of honest logins. On two months opened only for the final test, the system caught many more simulated thieves from the victim's own country than the best method of my earlier version, and about as many from far away. In earlier months it caught 37 of 38 marked thefts, against 31. Those thefts were known before, and this gap may still be luck. It narrowly **missed one of the four conditions I had fixed before the test**: it stopped 1.06% to 1.08% of honest logins, and at most 1.05% was allowed. I then tried two ideas to improve it. On a last month, February 2021, the improved version was not better, so the first version stays. There it met all four conditions, with 0.71% to 0.72% stopped. It still misses most simulated thieves who copy the victim well.
