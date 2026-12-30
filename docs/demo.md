# The demo

Notes for the owner. Practise the answers **in your own words**. Not having a demo costs 50% of the marks.

## What to show, about eight minutes
Run the notebook before the demo: a full run takes several minutes. Then scroll and explain.

| Minute | Show | Say in one or two sentences |
|---|---|---|
| 1 | Title and Figure 1 | A thief with the right password looks like a customer. Thieves differ, so three small specialists each look for one kind |
| 2 | Section 1, one row before and after cleaning | Data from a Norwegian service, with artificial values. Code cleans it, and it is split by date |
| 3 | Section 2, table of clues and formula | Two questions: is it rare for everybody, and is it unusual for this person? Only earlier logins count |
| 4 | Section 3, the five simulated thieves | Real thefts are too few to train on. Two kinds stay hidden until the test |
| 5 | Section 6, weights and one score added up | Regression gives each clue a weight and adds up. Boosting was tried and lost on later months |
| 6 | Section 7, one login from row to decision | Three scores, the highest counts, one line for everybody, and a reason in words |
| 7 | Section 9, table of the rule | I fixed four conditions before the test and missed one. I say so |
| 8 | Section 10 and the chart of countries | I tried to improve it, and the last test said no. Small countries still pay most |

## Ten likely questions

**1. Why logistic regression?**
It is taught in the module, every alarm can be explained as a sum of points, and it caught more than boosting on later months (23 against 18 of 38 marked thefts).

**2. How does it learn?**
It sees honest logins and simulated thieves. It looks for weights that separate the two sides, and a penalty keeps the weights small.

**3. Why not k-means?**
I built it. It measures the distance to the nearest group, but "far from a group" is not "rare". A simple rule caught 27 of 38 marked thefts, k-means 5.

**4. Why did you make up thieves?**
Only 141 logins of 31 million are marked as thefts. Simulated ones give enough examples to learn from. They show which tricks the system can see, not how often real thieves use them.

**5. How do you know that nothing looks into the future?**
Clues use strictly earlier logins, and the split is by date. I also changed all logins from June on, and no clue before June changed.

**6. What does the 1% line mean?**
At most 1 in 100 honest logins of the month before may get an alarm. In the tests it was between about 0.7% and 1.1%, because every month is a little different.

**7. Is it better than your earlier version?**
It catches more of the simulated thieves from the victim's own country and of the hidden kinds, and 37 against 31 of 38 marked thefts. But I missed one of my four conditions in the first final test, and 37 against 31 may still be luck.

**8. What is its biggest weakness?**
Honest people in small countries are stopped far too often: 20.37% in December and January. Also, most simulated copycats still get in.

**9. Why did your improvement fail?**
Adding up the warnings helped in the practice months. In February it caught far fewer home-network thieves (simulated): a careful thief worries only one specialist, and one voice counts for less in a sum. That is my reading.

**10. What did the AI assistant do, and what did you do?**
Say it honestly, as in the table in Part A: the assistant did most of the work and I made the decisions. Then show that you can explain the code.

## Before handing in
1. Put the report in your own words, and fill in "My part" in Part A.
2. Run `.venv/bin/python build_notebook.py --run`.
3. Copy `cw1.ipynb` **outside this repo**, name it as the brief asks (`Cw1_StudentNumber_FullName.ipynb`), and put your number and name in the first cell of the copy. This repo is public, so they must not go in here.
4. Upload before **6 January 2027, 1:00pm IST**. Download it again and check that it opens.
