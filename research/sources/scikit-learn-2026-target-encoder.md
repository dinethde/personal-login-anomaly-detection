# scikit-learn (2026): turning a network into a fair risk number

**Full reference:** scikit-learn developers (2026) *TargetEncoder* (API page), *Preprocessing data: Target Encoder* (user guide) and *Target Encoder's Internal Cross fitting* (example), version 1.9 or later (the page speaks of changes in 1.9). https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html
**Opened:** 30 December 2026, the three web pages. The method goes back to Micci-Barreca (2001), whose paper has its own file: [micci-barreca-2001](micci-barreca-2001.md)
**Read:** the API page to the start of the examples; section "Target Encoder" of https://scikit-learn.org/stable/modules/preprocessing.html with the formula for yes/no targets; the whole example https://scikit-learn.org/stable/auto_examples/preprocessing/plot_target_encoder_cross_val.html
**Used by card:** R3

## In short
This is the manual of the tool we already use. It explains how to replace a name (a network, a postcode) by its share of "yes" cases (thefts). Two dangers are treated. A group with few cases gets an unreliable share, so it is pulled towards the average of everybody; this is **shrinking**. And a row must not help to make its own number, because then the answer leaks into the clue.

## What they did
- **Data:** the example uses 50,000 made-up rows with one useful and two useless columns.
- **Thefts:** none.
- **Method:** new share = w x (share in this group) + (1 - w) x (share of everybody), with w = n / (n + m). Here n is the number of rows in the group and m is how strongly we pull (user guide). With "auto", m is worked out from the data.
- **Test:** a simple model with and without the protection against leaking, on training rows and on fresh rows.

## What the source says

| Finding | Number | Page |
|---|---|---|
| Larger m | more pull towards the average of everybody | user guide; API page, "smooth" |
| A group never seen before | gets the average of everybody | API page; user guide |
| Each row is coded from the **other** parts of the data (**cross-fitting**) | 5 parts as standard | user guide |
| Using all rows, the row itself included | "can introduce data leakage"; worst for groups with few rows | user guide |
| Made-up test, with the protection | score 0.80 on training rows, 0.79 on fresh rows (1 is perfect) | example |
| Made-up test, without the protection | 0.86 on training rows, but 0.63 on fresh rows | example |

## How far can we trust it?
- **Limits the source names:** the test is made up to show the problem.
- **Limits we see:** the cross-fitting mixes earlier and later rows. For us that would let the future in. The numbers are for a normal target, not for rare thefts. "Auto" was not tested here with 141 thefts in millions of rows.

## What we learn for version 3
- **Use:** the formula. Small example (our own numbers): 1 theft in 2 logins is a plain share of 50%. With m = 1,000 and an average of 0.001% it becomes about 0.1%. With 10 thefts in 10,000 logins it is about 0.09%.
- **Use:** the row never counts itself. We get this by counting only **confirmed earlier** thefts, not by cross-fitting.
- **Use:** a network never seen before gets the average, which means "we do not know", not "safe".
- **Avoid:** calling TargetEncoder on our data as it is; it does not know about time.
- **Against our plan:** shrinking towards an average close to zero makes one theft on a small network nearly invisible. If thieves use small networks, plain counting could find more.
- **Still open:** the size of m. It is our own choice, made on early months.

This part is our own thinking, not the source's.
