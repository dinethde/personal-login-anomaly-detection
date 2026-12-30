# The research in one page

For the owner, 30 December 2026. Eight questions, 74 sources. Almost all were opened by one agent and again by another.
These are suggestions. Decided so far: 3, 5, 6 and 7; the plan has your choices, and they win over this page. **You decide** the rest: fill in "Your choice" in section 2 of the [plan](../.claude/PLAN.md).

## Four things to know first
1. **Version 2's "1% false alarms" was not 1% of everybody.** It held for people with a long history. Among all honest logins it was roughly 3.2% (network score), 4.3% (regression) and 7.0% (tree), September to November. So "29 of 34" is not yet the number to beat: version 2 must be measured again at a true 1%. ([R8](notes/R8.md))
2. **We cannot prove "better" with 34 thefts.** Even 34 of 34 against 29 of 34 could still be luck by the usual test. We can show it honestly, not prove it. ([R7](notes/R7.md))
3. **No study tested our whole idea.** Several found that joining models did not beat the best single one. So version 3 may turn out no better, and that is also a result we can report. ([R1](notes/R1.md))
4. **Simple first is well supported.** Good clues matter more than the choice of model. ([R2](notes/R2.md), [R4](notes/R4.md))

## A suggestion for each decision

| # | Decision | Suggestion | Why |
|---|---|---|---|
| 1 | For 6 January? | **Yes, but build the smallest version first.** Code stops on the evening of 2 January. If it does not run from top to bottom by then, hand in version 2, with its text on the "1%" corrected | Seven days are left, and you must be able to explain every part ([R8](notes/R8.md)) |
| 2 | Which data? | **The Norway logins, all people.** No second dataset | We found none with real marked takeovers that fits ([R7](notes/R7.md)) |
| 3 | Far-away thief | **A ranked rule, "rare country and rare network", is the one to beat.** K-means and an autoencoder may challenge it with the same two clues | Rules have the best support on real logins, autoencoders the weakest ([R2](notes/R2.md)) |
| 4 | Risky network | **The plain share of earlier thefts against a share pulled towards the average.** Both wait 7 days before a theft counts, and old thefts fade | One theft in two logins must not look worse than ten in many. The 7 days are an assumption, so also show 0, 30 and 60 ([R3](notes/R3.md)) |
| 5 | Careful thief | **Keep regression, one tree and many trees, and add a simple rule.** At a tie the simpler one wins | No study shows a winner at 1% false alarms ([R4](notes/R4.md)) |
| 6 | Joining the scores | **"Alarm if any is very sure", with the 1% divided among the three.** Compare it with a sum of only the high scores and with a small regression. Always show the best single specialist | A trained top model is the riskiest choice with so few thefts ([R1](notes/R1.md)) |
| 7 | New users | **Start with "normal for everybody", and trust the person's own past more with each login.** The third specialist is silent at a first login. The 1% counts **all** honest logins, with a ceiling for new people | 29 of the 34 later victims had fewer than 10 earlier logins ([R5](notes/R5.md)) |
| 8 | Simulated thieves | **Training: far-away, same country, copycat. Hidden: home network, and slow and patient. Drop "same device"** | In our data "same device" is the same as the copycat. Version 2 already scored home network, so only slow and patient is new ([R6](notes/R6.md)) |
| 9 | Final test | **Two tests with two names.** "Real thieves, seen": month by month. "New thieves, simulated": December to February, opened once | No real theft in our file is new to us ([R7](notes/R7.md)) |
| 10 | Success | **At a true 1% of all honest logins:** at least as many real thefts as version 2's best at the same limit, and clearly more of the new simulated thieves. Never write "proven better" on real thefts | See points 1 and 2 above |

**The smallest version:** the ranked rule, the share of earlier thefts, logistic regression, joined by "any is very sure", against version 2 at the same true 1%. Everything else comes later, if time is left.

## Three numbers only you can choose
- **The ceiling for new people:** how many honest first logins may be asked for a second proof? No source gives a fair number. Choose after seeing the numbers of earlier months. The three options are in [R5](notes/R5.md).
- **The stop day** for code: 2 January is suggested.
- **The waiting time** before a theft counts: 7 days is suggested.

## What stays weak, whatever we choose
- The real thefts have been seen, there are few, and about half come from one country code.
- A thief who uses the victim's own device at home cannot be found with this data.
- Simulated thieves are our own idea of thieves. They prove nothing about real ones.
- We do not know how the company found its thefts, so the network clue may partly repeat its own way of looking.
- A few details were read only once: two papers found late ([Pelanovic](sources/pelanovic-2025.md), [Van Vlasselaer](sources/van-vlasselaer-2015.md)) and some parts named in the [checks](checks/).
