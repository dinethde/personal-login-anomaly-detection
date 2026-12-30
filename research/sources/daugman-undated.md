# Daugman (no date): why "one alarm is enough" adds up the false alarms

**Full reference:** Daugman, J. (no date) *Combining Multiple Biometrics*. The Computer Laboratory, University of Cambridge. Available at: https://www.cl.cam.ac.uk/~jgd1000/combine/combine.html (Accessed: 30 December 2026). The page gives no date; its reading list goes up to 2004.
**Opened:** 30 December 2026, the web page
**Read:** the whole page. It has no page numbers.
**Used by card:** R1

## In short
Two tests check who somebody is. If one "yes" is enough, almost no right person is missed, but the wrong "yes" answers of both tests add up. So a strong test joined with a weak one can be worse than the strong test alone. The cure is to make the weak test much stricter before joining.

## What they did
- **Data:** none. This is arithmetic with invented error rates.
- **Thefts:** none in this source.
- **Method:** simple probability for two independent tests, joined with OR (one is enough) or AND (both are needed).
- **Test:** a worked example.

## What the source says
In our words, "accept" becomes "alarm". That translation is ours.

| Finding | Number | Where |
|---|---|---|
| With OR, the wrong "yes" rates add up, minus the overlap | P1 + P2 - P1 x P2 | Notation |
| With OR, a miss needs both tests to miss | miss 1 x miss 2 | Notation |
| Example: a weak test with 1 in 100 errors of each kind, a strong one with 1 in 1,000 | strong test alone: 200 errors in 200,000 checks. Joined by OR: 1,099 false accepts and 1 false reject, so 1,100 errors, 5.5 times more | Example |
| How to gain from OR | the weak test's wrong "yes" rate must be made smaller than twice the equal error rate of the strong test | Conclusion |
| Two equally strong tests do help each other after the limits are moved | not a number | Conclusion |

## How far can we trust it?
**The author says:** the note covers only joining of yes/no decisions, not of scores.

**We see:**
- It assumes that the two tests make independent errors. For our specialists this must be measured.
- A web note without review; but the arithmetic can be checked by hand.
- It counts both kinds of error as equally bad. We hold false alarms at 1% and count thefts.

## What we learn for version 3
- **Use:** if each of three specialists may stop 1% of honest logins, together they can stop up to 3%. For a total of 1% each one gets a *part* of it, for example a third each. The exact total must be measured, because specialists overlap.
- **Use:** give the best specialist the bigger part, and choose the parts on earlier months.
- **Avoid:** adding a weak specialist at the same limit as a strong one.
- **Against our plan:** each new "or" takes false alarms away from the best specialist. A specialist that finds no extra thefts makes the whole worse.
- **Still open:** how much the honest alarms of our specialists overlap. [TO FILL: our own measurement]
