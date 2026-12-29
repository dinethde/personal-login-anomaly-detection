# Is this login strange for this person?

**Spotting account takeover from surprising logins**

6COSC020W Applied AI, Coursework 1 (2026/27)

[TO FILL: student number and full name]

This notebook holds the whole submission: the report (Parts A to E), the code and the data. It needs no other file and no internet. It runs from top to bottom in about a minute. The packages are numpy 2.6.0, pandas 3.1.2, scikit-learn 1.10.0 and matplotlib 3.11.2, on Python 3.14.

| Part | What it holds |
|---|---|
| A | How AI is used against account theft and fraud, and how I used LLMs |
| B | Three techniques compared, and my choice |
| C | The system, the data and the code, in 12 sections |
| D | Tests, results, and what they mean |
| E | Fairness and sustainability |

**The result in short.** I asked four methods to spot simulated thieves who copy the victim's country, browser, system and device. Each method was allowed to raise a false alarm on 1% of honest logins. The people tested have at least 10 earlier logins, which is rare: about 4% of the people in the full file. On three months opened only once, my main method, logistic regression, caught 54.7% of them, and one simple network score caught 51.1%. Logistic regression was ahead in all five repeats, which was the rule I had fixed for a win. Two results speak against it: a small decision tree caught more of these thieves (57.4%), and on 34 thefts marked in the data, from months already seen, logistic regression caught the fewest.
