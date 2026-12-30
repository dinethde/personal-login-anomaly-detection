# Dwork et al. (2015): using a test set more than once

**Full reference:** Dwork, C., Feldman, V., Hardt, M., Pitassi, T., Reingold, O. and Roth, A. (2015) *Generalization in Adaptive Data Analysis and Holdout Reuse*. arXiv:1506.02629v2. Available at: https://arxiv.org/abs/1506.02629 (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from arXiv, version 2, as extracted text
**Read:** pp. 1 to 5 and 19 to 22, and the first lines of p. 23. Not read: the mathematical part, pp. 6 to 18, the references and appendices.
**Used by card:** R7

## In short
A test set is only fair while your choices do not depend on it. If you look, change something and look again, you slowly fit your model to that test set. The authors show this with made-up data that holds no pattern at all: the test still reports 63% right where 50% is the truth. They offer a method that lets you ask the test set many times by giving very short, slightly blurred answers.

## What they did
- **Data:** made-up numbers only: 10,000 cases with 10,000 clues (p. 21).
- **Thefts:** none.
- **Method:** "Thresholdout". You see your learning score. The hidden test only says whether it is close enough. If not, you get an answer with some random noise added, and there is a limit on how many such answers you may have (p. 3).
- **Test:** choose clues with the help of the test set, then measure on the same test set and also on fresh data. This was repeated 100 times (p. 21).

## What the source says

| Finding | Number | Page |
|---|---|---|
| With no real pattern, choosing 500 clues with the help of the test set | The test set says over 63% right. The truth is 50% | p. 21 |
| Other ways a test set is worn out: choosing settings, choosing clues, choosing when to stop, a person deciding after a look | no number | p. 2 |
| Cross-validation and the bootstrap (ways to re-use data by splitting or redrawing it) do not solve this | no number | pp. 21 to 22 |
| Before this method, "the only known safe approach" was a fresh test set each time | no number | p. 22 |
| With their method the reported score stayed close to the truth in the experiment | settings 0.04 and 0.01, less strict than the proof asks for | p. 21 |

## How far can we trust it?
**Limits the authors name:** the settings in the experiment are lower than those needed for the proof, and more practical work is needed (pp. 21, 22).
**Limits we see:** made-up data only. The experiment uses 10,000 test cases and 10,000 clues. We have 34 thefts and some 20 clues: fewer choices, but also far fewer cases. We did not read the proofs.

## What we learn for version 3
- **Use:** the simple half of the idea. Look at the final test once, write down the rules before, and keep a list of every look that was already taken.
- **Avoid:** the method itself. The proof needs many cases, and with 34 thefts the noise would hide the answer. It is also hard to explain in a demo. This is our own judgement.
- **Avoid:** saying that drawing people again (bootstrap) repairs months we have seen. It shows luck, not the effect of having looked.
- **Against our plan:** each decision that we took from the September to November results already uses them up, also "add a far-away part because version 2 missed those". Going month by month does not undo that.
- **Still open:** how large the effect is for us. Nobody can measure it without new thefts.
