# Lopez-Paz and Oquab (2017): can a model tell the two groups apart?

**Full reference:** Lopez-Paz, D. and Oquab, M. (2017) 'Revisiting Classifier Two-Sample Tests', *ICLR 2017*. https://arxiv.org/abs/1610.06545
**Opened:** 30 December 2026, the arXiv PDF (15 pages)
**Read:** pages 1 and 2 (most), the first two thirds of 3, the first half of 4. Not read: the experiments (5 to 9), the appendix
**Used by card:** R6

## In short
A simple test for "do these two groups come from the same source?": mix them, train a model to say which group each row is from, and test it on rows it has not seen.
If it does no better than guessing, no difference was found. If it does better, the model also shows where the difference is.
This is a sound way to look for give-aways in simulated thieves.

## What they did
- **Data:** made-up and image data; no logins, no thefts. We read the method, not the experiments.
- **Method (p.3), five steps:** take equal numbers from both groups; shuffle and split into training and test; train a yes-or-no model; measure its accuracy on the test part; compare with what pure chance would give.

## What the source says

| Finding | Page |
|---|---|
| If both groups are the same, accuracy stays "near chance-level" (50% with equal groups) | p.1, 3 |
| The model can help to show *where* the groups differ | p.1 |
| Two ways to be wrong: a difference that is not there, and a real difference that is missed | p.2 |
| A simple model may miss crooked patterns, a flexible one needs more data | p.4 |

## How far can we trust it?
**Limits the authors name**
- The power of the test depends on the size of the test part and on the model (p.4).

**Limits we see**
- "Not better than chance" does not prove that the groups are the same. With few rows it means little.
- The test does not know *which* differences are wanted. A thief should differ from the owner somewhere.

## What we learn for version 3
- **Use (R6, question 3):** a give-away test in three comparisons.
  1. Simulated thieves against honest logins, **using only things a thief should not change** (hour, weekday, month, number of earlier logins, missing values, how common the browser is). Wanted: about 50%.
  2. Simulated thieves against honest logins **that also have a new address**. This shows if the thief is found by more than "new address".
  3. Simulated thieves of the easy kind against the marked thefts, as a rough look. There are only 141, so this proves little.
- **Use:** split by person, so that the same person is not on both sides.
- **Avoid:** demanding 50% on all clues. Then the thief would be the owner, and nothing could be found.
- **Against our plan:** a table of averages, as in version 2, can miss give-aways that need two columns together. A model can see them.
- **Still open:** how much above 50% is too much. Fix the limit before looking.

This part is our own thinking, not the source's.
