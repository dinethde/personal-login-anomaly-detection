# Aggarwal and Sathe (2015): average or maximum, when joining oddness scores without marks

**Full reference:** Aggarwal, C.C. and Sathe, S. (2015) 'Theoretical Foundations and Algorithms for Outlier Ensembles', *ACM SIGKDD Explorations Newsletter*, 17(1), pp. 24-47. doi: 10.1145/2830544.2830549. https://dl.acm.org/doi/pdf/10.1145/2830544.2830549
**Opened:** 30 December 2026, the PDF on the publisher's site (24 pages)
**Read:** PDF pages 1-4, 12-15, 19 and 20, as text. Not read: pages 5-11 (their new sampling methods), 16-18 (charts), 21-24.
**Used by card:** R1

## In short
Several detectors score how odd something is, and no marks exist. Should the scores be averaged, or should the highest one count? The average is safe but gives small gains. The maximum can find thieves that only one detector sees, but it also picks up random noise, mostly in small data. A mix of the two, for example "ignore low scores, then add the rest", was usually the best choice.

## What they did
- **Data:** nine small public datasets (148 to 5,803 rows) turned into "find the rare class" problems, with 1.2% to 9.6% rare rows (p. 14). Nothing about fraud or logins.
- **Thefts:** none in this source. The odd rows are a rare class of an ordinary dataset.
- **Method:** the same nearest-neighbour detector is run 100 times on random parts of the data. The 100 scores are put on one scale (z-score: distance from the average, in standard deviations) and joined in four ways (pp. 14, 15):
  1. *average*;
  2. *maximum*;
  3. *average of maximums* (highest within small groups, then the average);
  4. *threshold sum*: scores below average count as zero, the others are added.
- **Test:** AUC (how well odd rows are ranked above normal rows). The scores are not measured at a fixed false alarm rate.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Average: "low risk-low reward". Better than single detectors most of the time, but "significant improvements are usually not observed" | only in charts | 20 |
| Maximum: "high-risk-high-reward". Better than the average in most of the *larger* datasets, "rather poorly" in the smaller ones; sometimes worse than a single detector | only in charts | 19, 20 |
| Why the average can fail: if the odd point shows up in only one part, the other parts "dilute" it. With very many useless parts the average becomes a random guess (worked example) | chance of a wrong order goes to 0.5 | 13 |
| Why the maximum can fail: it picks the largest random error | not a number | 12, 13 |
| Obvious cases, seen by most detectors | the average "will almost always do better" | 13 |
| Hidden cases, seen by few detectors | the maximum "will have a clear advantage" | 13 |
| The two mixed ways | "almost always performed better than averaging" | 19 |
| Threshold sum: rewards an alarm by one part, and does not punish a login "too much" because another part finds it very normal | not a number | 14 |
| Detectors of different kinds must first be put on one scale | not a number | 12 |
| Ranks instead of scores: robust against extreme values, but some information is lost | "certainly not universal" | 13 |

## How far can we trust it?
**The authors say:** the best choice depends on the dataset; there is no clear winner between average and maximum (p. 13).

**We see:**
- The 100 parts are copies of one detector. We have three *different* specialists. The dilution example (p. 13) still fits, because each of our thieves shows up mainly in one score.
- AUC looks at the whole ranking. We only care about the top 1%.
- "Small" means a few hundred rows. We have millions of honest logins to set the scale, so the noise of the maximum may be a smaller problem for us. This is our guess.

## What we learn for version 3
- **Use:** the reason for "alarm if any specialist is very sure" is here: our thieves are hidden from two of the three specialists, and an average would dilute the alarm.
- **Use:** the *threshold sum* is a good simple third candidate for decision 6: count only what is above a normal level, then add. A specialist that sees nothing cannot cancel another one's alarm.
- **Use:** a logistic regression with weights of zero or more on such cut scores does the same thing, with learned weights.
- **Avoid:** the plain average of raw scores.
- **Against our plan:** the maximum is called risky: one noisy specialist can fill the whole 1% with false alarms.
- **Still open:** nothing on how to divide one false alarm limit.
