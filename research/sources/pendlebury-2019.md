# Pendlebury et al. (2019): testing fairly over time (TESSERACT)

**Full reference:** Pendlebury, F., Pierazzi, F., Jordaney, R., Kinder, J. and Cavallaro, L. (2019) 'TESSERACT: Eliminating Experimental Bias in Malware Classification across Space and Time', *28th USENIX Security Symposium*, pp. 729-746. Available at: https://www.usenix.org/system/files/sec19-pendlebury.pdf (Accessed: 30 December 2026)
**Opened:** 30 December 2026, the PDF from USENIX, as extracted text. Page numbers below are PDF pages; PDF page 2 is printed page 729.
**Read:** pp. 2 to 15. Not read: the references and appendices, pp. 16 to 19. The figures were read only through their captions and the text.
**Used by card:** R7

## In short
Many studies say they find almost all bad Android apps. The authors show that part of this comes from unfair tests: the model had already seen the future, or the test held far more bad apps than real life does. They give three rules for a fair test and one number that sums up how a model holds up month after month. When the rules are followed, the scores fall and even the order of the methods changes.

## What they did
- **Data:** 129,728 real Android apps from January 2014 to December 2016, of which 12,735 are bad (pp. 4 to 5).
- **Thefts:** none; this is about bad apps. An app counts as bad if at least 4 virus scanners say so, and as good if none does. Those in between were left out (p. 4).
- **Method:** three known detectors were built again and compared: a linear model, a random forest (many trees) and a deep neural network (pp. 3, 10).
- **Test:** learn on 2014, then test on each month of 2015 and 2016 (pp. 4 to 5). This was compared with mixing all dates at random (p. 6).

## What the source says

| Finding | Number | Page |
|---|---|---|
| Unfair tests make results look much better | Performance "can decrease up to 50%" once the unfair parts are gone. The measure is F1, which joins "how many were found" and "how many alarms were right" | p. 3 |
| Example: the first detector, with 10% bad apps in training and test | F1 0.91 when dates are mixed, 0.58 when it learns first and is tested later | Table 1, p. 6 |
| **Rule 1:** everything used to learn must be earlier than everything in the test | no number | p. 7 |
| **Rule 2:** good and bad cases in one test month must come from that same month. Otherwise a model may only learn to tell the months apart | no number | p. 7 |
| **Rule 3:** the share of bad cases in the test must be close to real life | About 10% for Android apps | pp. 4, 8 |
| Show each month on its own ("point estimates"). Totals so far are misleading alone, if some months hold few cases | "always to be preferred" | p. 8 |
| One number for the whole curve, AUT: the average height of the line over the months, from 0 to 1 | 0.58, 0.32 and 0.64 for the three detectors over 24 months | pp. 8, 10 |
| The best method changes with time: the linear one leads in the first months, the neural network over two years | see above | p. 10 |
| Settings must be chosen inside the learning months, on their later part | 8 months to learn, 4 to choose | pp. 9, 11 |
| Learning again every month helps, but needs all the answers | F1 over time from 0.577 to 0.818 for the first detector | Table 3, p. 12 |
| How long should a slot be? As short as possible, but with enough cases | Their rule of thumb is at least 1,000 apps, which gave them months | p. 14 |

## How far can we trust it?
**Limits the authors name**
- Only Android apps were tested. They say the method fits other security fields, but that "further experiments in other domains" are needed (p. 14).
- They take the virus scanners' marks as correct (p. 14). The real share of bad apps is hard to know (p. 14).

**Limits we see**
- Peer-reviewed at a leading security conference, with code on request.
- They had hundreds of bad cases a month. We have 5 to 15 marked thefts a month at most, far below their rule of thumb. A line per month would mostly show luck.
- They do not show ranges for luck around their numbers in the pages we read.

## What we learn for version 3
- **Use:** learn on the past and test on the next month, for every method. Choose settings and the alarm line on earlier months. Save the result of each month, then add the thefts up.
- **Avoid:** a curve or an average of monthly percentages. With 5 thefts in a month one theft is 20 points. Give "x of y" for each month and one total.
- **Against our plan:** rule 3 speaks against joining thousands of simulated thieves with honest logins and calling the share "how often an alarm is right". We may report the share of thieves caught, but not that.
- **Against our plan:** learning again each month assumes that the marks are known by then. We do not know how long our marks took.
- **Still open:** nothing here says how to test when the test months were already seen.
