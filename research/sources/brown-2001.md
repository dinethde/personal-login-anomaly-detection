# Brown, Cai and DasGupta (2001): an honest range around "x of y"

**Full reference:** Brown, L.D., Cai, T.T. and DasGupta, A. (2001) 'Interval Estimation for a Binomial Proportion', *Statistical Science*, 16(2), pp. 101-133. Available at: https://projecteuclid.org/journals/statistical-science/volume-16/issue-2/Interval-Estimation-for-a-Binomial-Proportion/10.1214/ss/1009213286.full (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from Project Euclid, as extracted text. PDF page 1 is printed page 101.
**Read:** PDF pp. 1 to 4, the part on the "exact" interval on p. 13, and the conclusions on p. 15. Not read: the rest, including the comments by other authors.
**Used by card:** R7

## In short
If 29 of 34 thefts are caught, the true catch rate could be a bit lower or higher. A range ("confidence interval") says how much luck allows. The authors show that the formula in most textbooks gives ranges that are wrong too often, and not only for small tests. For 40 cases or fewer they advise the Wilson range or the Jeffreys range.

## What they did
- **Data:** none; they calculate directly how often each range holds the true value.
- **Thefts:** none.
- **Method:** compare the textbook range with several others.
- **Test:** a "95%" range should hold the true value 95 times in 100. They check whether it does, for many sizes and true values, and how wide the range is.

## What the source says

| Finding | Number | Page |
|---|---|---|
| The textbook range can miss too often, also with many cases | true value 0.5 and 40 cases: 91.9% instead of 95% | pp. 2, 4 |
| It should not be used at all | no number | p. 15 |
| Advice for 40 cases or fewer | Wilson or Jeffreys, "depending on taste" | pp. 2, 15 |
| Advice for more than 40 cases | Wilson, Jeffreys and Agresti-Coull are alike; the last is the easiest to show | pp. 3, 15 |
| The "exact" (Clopper-Pearson) range is wider than needed | "wastefully conservative" | p. 13 |

## How far can we trust it?
**Limits the authors name:** the sizes and values in their examples are chosen, but they say the same pattern holds in general (p. 15).
**Limits we see:** a well-known statistics journal. The method counts every case as independent. Our thefts are not: one thief can take several accounts from one network. So our true uncertainty is larger than the Wilson range says.

## What we learn for version 3
- **Use:** the Wilson 95% range beside every "x of y". It fits 34 thefts and also 87.
- **Avoid:** "plus or minus" ranges from the textbook formula.
- **Against our plan:** the ranges are wide. Our own sum for 29 of 34: 70% to 94%. A few more thefts caught is not proof of a better model.
- **Still open:** how to widen the range for thefts that come from one attacker. Drawing people or networks again (bootstrap) is a way to look at that; it is not in the pages we read.
