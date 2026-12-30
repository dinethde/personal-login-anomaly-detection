# Review of the model

Written on 30 December 2026 by a reviewer who did not build the model. "Marked" thefts were marked by the company. All other thieves are **simulated**. "Practice" means September to November 2020.

**In short.** The biggest weakness is specialist 1: it calls a login strange even when it is normal for that person. The most surprising find is about specialist 2: one single old theft makes it stop a whole Norwegian network, and much of the catch of simulated thieves "from the same country" comes from there. I would try ideas 1 and 2 below. Neither wins on everything.

## 1. What happened, and why

**Who is missed**

- **Marked thefts:** 1 of 38, a first login on a network without earlier thefts (`08_practice.csv`; the login itself comes from my run).
- **Simulated copycats and same-country thieves:** about seven in ten get through the final test (`09_final.csv`). They are seen either because their network had a theft before, or because the network is new for the person. In my run, 25% to 29% of them were on a network the victim already used. Of those, at most 1% were caught.
- **Simulated home-network and slow thieves:** 83% to 84% and about 91% get through (`09_final.csv`).

**The six known points**

| Point | What I think |
|---|---|
| (a) 1.06% to 1.08% stopped, 1.05% allowed | **Mostly a rule that was too tight.** Redrawing the people gives 0.92% to 1.24% (Part D). By my estimate, a model with a true rate of exactly 1% would fail this condition about one time in four, from that luck alone. The practice months were *below* the limit: 0.76% to 0.91% (`08_months.csv`) |
| (b) Better without the far-away specialist | **True, but the gain looks bigger than it is.** See "one network" below |
| (c) The careful specialist alone catches more hidden thieves | The three specialists share 1%. In the month that sets the line, each uses about 0.34%. Alone, careful gets all of it. But alone it also stops more people (1.18%), is silent at first logins, and catches only 23 of 38 marked thefts (`09_final.csv`, `08_practice.csv`) |
| (d) The slow thief is never caught later | His first login is the strangest one. After it, his network is known. So a second look at the same clues cannot help |
| (e) Small countries: 20% stopped | **Specialist 1 asks "rare for everybody?", never "rare for this person?"** Someone who always logs in from a small country looks far away every time. In practice, 16.6% of these logins were stopped, but 8.4% to 8.5% without specialist 1 (my run) |
| (f) 1 to 9 earlier logins: 0.9% to 1.6% of home-network thieves caught (`09_experience.csv`) | **Probably a limit of the data.** In this group, 13% to 16% of honest logins also come from a network that is new for the person. With 10 or more logins it is 2% to 3%. A 1% limit cannot stop them all |

**What nobody had named**

1. **One network decides much of the result.** Network 207674 (Norway) had **one** theft in about 28,000 logins up to 24 October. That is still above the average, so all its logins get the same high network score. They fall above or below the line **as a block**. With specialist 2 alone at a 0.3% line, it causes 126 of the 254 false alarms, and no marked theft was caught there (`05_who_pays.csv`, card 4.5).
   - In September all 69 of its honest logins were stopped. In October and November it was 2 of 75 and 1 of 62.
   - Without specialist 1 the line moves a little, and the block falls on the other side. This explains most of point (b). Example, idea 1 below: simulated same-country thieves rise from 24.0% to 34.7%. Leave this one network out, and it is only 19.5% to 21.8%.
2. **3,000 simulated thieves are not 3,000 different cases.** Same-country thieves and copycats come from only 12 to 15 networks a month (`03_thieves.csv` shows 15). Three networks hold about 70% of them. The narrow ranges, such as "31.6% to 32.1%", only show the luck of the seeds. The real uncertainty is much larger.
3. **Specialist 2 gets help from how the thieves are made.** Their networks come from known attack addresses, and it looks for bad networks. Against home-network thieves, who are made differently, it catches 0.0% (`09_final.csv`). Freeman et al. (2016, p. 12) saw a similar dependence: without network reputation, their simulated phishing attacker was caught in 19% instead of 74% of cases, at 10% false alarms.

I found **no error in the code that changes a saved result**, and no look into the future. My own run gave the same practice numbers for version 3 as `08_practice.csv`.

## 2. Ideas, best first

All numbers are my own test on the practice months: line from the month before, limit 1%, two or three seeds. **These months have been used many times, so a gain here is a hint, not proof.** February is the only fresh test.

| Practice months | Honest stopped | Small countries stopped | Marked thefts | Far-away (sim.) | Same country (sim.) | Copycat (sim.) | Same country without network 207674 (sim.) |
|---|---|---|---|---|---|---|---|
| Model now | 0.83% | 16.6% | 37 of 38 | 71% | 24% | 23% | 19.5% |
| **Idea 1** | 0.90% | **11.1%** | 36 of 38 | 74% | 35% | 33% | 21.8% |
| **Idea 2** | 0.80% | 12.7% | 37 of 38 | **76%** | 27% | 29% | **14.8%** |
| Idea 3 alone | 0.92% | 18.3% | 35 of 38 | 75% | 17% | 14% | 15.2% |
| Ideas 1 and 3 | 0.98% | 11.3% | 35 of 38 | 80% | 24% | 21% | 21.9% |

### Idea 1: the far-away specialist judges only first logins
*In two sentences:* At a first login we know nothing about the person, so we ask if the place is rare for everybody. From the second login on, the careful specialist takes over, because it knows what is normal for this person.

- **Fixes:** (b) and (e). Tables: `09_country.csv`, `08_practice.csv` (row "without far-away").
- **Evidence:** our test above. False alarms in small countries fell from 408 to 272 of 2,454. Daugman's note on joining tests says that with "one alarm is enough", a weak test must be made stricter, or the strong test alone is better (<https://www.cl.cam.ac.uk/~jgd1000/combine/combine.html>, "Conclusion"; it has no pages).
- **Change:** section 7, `three_scores` and `on_one_scale`, about 6 to 8 lines, plus the diagram and text (small work). First logins are compared **only with other first logins**. This matters: compared with all logins, 2.1% of first logins were stopped, now 0.8%.
- **Risk:** one marked theft less (a person with 3 earlier logins). More different people get an alarm: 631 instead of 498. **All 206 honest logins on network 207674 are stopped, instead of 72.** Most of the gain on same-country thieves is that block.
- **Test:** the table above, by month and seed, always with and without network 207674.

### Idea 2: add up the three warnings instead of taking the highest
*In two sentences:* Today only the loudest specialist counts. If two specialists are both a little worried, adding their warnings lets them raise an alarm together.

- **Fixes:** the shared 1% of (b) and (c), and small countries. Tables: `07_alone.csv`, `08_practice.csv`.
- **Evidence:** our test: as many marked thefts, 5 points more simulated far-away thieves, slightly fewer false alarms. Aggarwal and Sathe (2015, p. 14) describe a related way: ignore low scores, then add the rest. This rewards a warning and does not punish a login much for looking normal elsewhere. Their data were not logins.
- **Change:** section 7, `only` and `judge`: replace the highest rank by the sum of `-ln(1 - rank)`, with a tiny number added so that it is never `ln(0)`. This is the same "how rare" formula as in the clues. About 4 lines. `reasons` needs about 5 more, because an alarm may no longer belong to one specialist. Small to medium work.
- **Risk:** simulated far-away thieves at first logins fall from about 17% to 10%. Without network 207674, same-country thieves get **worse** (19.5% to 14.8%). September was worse too (29.8% to 24.4%).
- **Test:** as idea 1. **Do not join it with idea 1:** together, simulated far-away thieves fell to about 50%.

### Idea 3: a network counts as risky only after two stolen accounts
*In two sentences:* One theft on a big network can be bad luck. Two different stolen accounts are a pattern.

- **Fixes:** the block of honest people on one network. Table: `05_who_pays.csv`.
- **Evidence:** false alarms on network 207674 fell from 72 to 15 of 206.
- **Change:** section 5, `theft_share`, about 2 lines. Very small work.
- **Risk: high.** From March to August, specialist 2 alone caught 35 instead of 50 of 80 marked thefts at 0.3%. In practice two more marked thefts were missed. This is a choice for fairness, not a better detector.
- **Test:** marked thefts of March to August first, then the practice months.
- The "fairer share" already in section 5 does **not** solve it. With m = 1,000 or 10,000 the same logins were stopped.

### Idea 4: aim at 0.9%, and allow for luck in the rule
*In two sentences:* The line comes from one month, and the next month is never the same. So we aim a little lower, and we write a rule that a good model does not fail by bad luck.

- **Fixes:** (a). Table: `09_rule.csv`.
- **Evidence:** our test: aiming at 0.9% stopped 0.78% instead of 0.83%. It cost no marked theft and 1 to 2 points of simulated thieves.
- **Change:** `LIMIT` in section 7 (1 line), and the rule in `docs/decisions.md`. Very small work.
- **Risk:** it does not make the model better, only more careful. The idea comes from the final test, so only February can check it. The old rule and its "NO" must stay in the report.
- **Test:** false alarms in each practice month, with the range from redrawing people.

### Idea 5: trust a new network only after a week
*In two sentences:* The slow thief becomes "normal" after one accepted login. So his network would stay "new" for seven days.

- **Fixes:** (d). Table: `09_final.csv` ("first login" and "any login" are the same).
- **Evidence: against it.** I tested it with 1,000 simulated slow thieves a month. Caught at any login: 7.4%, 8.0% and 7.6% now, and 8.5%, 8.7% and 6.4% with the wait. Simulated far-away thieves fell from 63% to 77% down to 31% to 46%.
- **Why:** a thief who passed once shows the same clues again, so he passes again.
- **Change:** section 2, `build_clues`, about 5 lines. **Work:** medium, because everything is trained again. **Risk:** high.

**Also tried, no gain:** an eleventh clue, "a new network, for someone who rarely changes it". Marked thefts stayed the same, and simulated far-away thieves fell by 1 to 2 points.

## Which two first?

1. **Idea 1.** It repairs a clear fault in the design, helps the people who are hurt most, and is easy to explain.
2. **Idea 2, as its rival.** It is the only idea that lost no marked theft and also lowered false alarms. Build both, keep **one**, and write the rule for choosing before looking. Keeping today's model is also a fair result.

**Most probably no help: idea 5.** Part D recommends it as an insight, so that text should change.

## 3. Faults in text and code

| Place | What is wrong |
|---|---|
| `docs/part-d.md`, line 130 | Says a new network could count as familiar after "some weeks". My test of one week did not help. The passed second proof is fine as advice |
| `docs/part-d.md`, line 117, and `sections/08_practice.py`, lines 127 to 129 | Explain the rise from 24% to 36% only by the shared 1%. Most of it is probably one network that crosses the line; I measured this for idea 1, which is very close |
| `docs/part-d.md`, Tables D3 and D4 | Do not say that same-country thieves and copycats come from about 15 networks. The ranges look too exact |
| `docs/part-e.md`, line 28 | "7.41% of its honest logins" is 4 of 54 logins. Give the count |
| `docs/part-e.md`, line 28 | "Two of the three specialists treat a rare country as suspicious" is too simple. In the regression, `rare_country` has a negative weight (-1.73, `06_by_hand.csv`). What counts there is an unusual country *for this person* |
| `sections/07_join.py`, lines 116 and 117 | Possible wrong reason. Because of that negative weight, a very **common** country earns points, and the text would then say "a country that few people use". It happened in none of the 290 alarms I checked (honest logins, one seed). Safer: only name clues that are above average |
| `sections/03_thieves.py`, line 137 | Small: the honest login that a slow thief replaces stays in the victim's history for his later logins. I did not measure the effect; it is probably tiny |

## What I ran

- Sections 1 to 7 in a scratch folder, then my own scripts for the ideas. Only the files up to November were used. Nothing was written in `outputs/`.
- **I did not open or run December, January or February.** Numbers from the final test are read from the saved tables.
- Ideas 1 and 2 and "model now" use three seeds. Idea 3, the extra clue, idea 4 and all counts for network 207674 use two. The slow thief uses one.
- **The slow thief was used on the practice months to test idea 5.** So he is no longer a hidden thief for any choice about that idea. I did not run the home-network thief.
- Sources: I opened page 12 of Freeman et al., page 14 of Aggarwal and Sathe, and Daugman's page in the browser today. Full references are in `research/sources/`.
