# Our own estimate of the marks

Two Claude agents scored the notebook separately on 30 December 2026, with only the notebook, the brief and `RUBRIC.md`. This is an estimate. The university gives the real mark, and the demo counts too.

## First round

| Part | Of | Marker 1 | Marker 2 |
|---|---|---|---|
| A: review | 10 | 8 | 8 |
| B: three techniques | 12 | 10 | 10 |
| C: diagram | 5 | 4 | 4 |
| C: input data | 4 | 4 | 4 |
| C: preprocessing | 4 | 4 | 4 |
| C: data handling | 5 | 4 | 4 |
| C: code quality | 5 | 4 | 4 |
| C: technique | 20 | 16 | 15 |
| C: output | 5 | 4 | 3 |
| D: testing | 5 | 4 | 4 |
| D: meaning of the results | 10 | 8 | 8 |
| D: strengths and limits | 5 | 4 | 4 |
| E: fairness | 5 | 4 | 4 |
| E: sustainability | 5 | 4 | 3 |
| **Total** | **100** | **82** | **79** |

**Most named faults, and what happened to them**

| Fault | Where | What we did |
|---|---|---|
| The regression weights are not explained; a rarer new country lowers the score | C | Explained in Part C |
| The team without the far-away specialist did better on most kinds, and the report did not say so | D | Told in Part D; card 7.2 works on it |
| The best run of version 2's tree was left out | D | Told in Part D |
| Table of cost did not match the notebook of the markers. Other agents were busy at that time, so everything ran slower | E | The times are measured again on a quiet computer with the last run |
| "Worked out by hand" was not true for every test | D | Reworded |
| A reason for an alarm could name the wrong clue, and no alarm by regression was shown | C | Card 7.2 |
| Too few charts; small countries and catches against false alarms have none | C | Card 7.2 |
| Long functions in section 8 | C | Card 7.2 |
| The diagram leaves out the clues of a new login and the confirmed thefts | C | Card 7.2 |
| Many single results in Part A, few links between them | A | Left for the owner, who rewrites the text in their own words |
| K-means was not tried on all ten clues | B | Said in Part B |

## Second round, after the changes

Two new markers, who did not see the first marks.

| Part | Of | Marker 3 | Marker 4 |
|---|---|---|---|
| A: review | 10 | 8.5 | 8 |
| B: three techniques | 12 | 10.5 | 10.5 |
| C: diagram | 5 | 4 | 4 |
| C: input data | 4 | 4 | 4 |
| C: preprocessing | 4 | 3.5 | 4 |
| C: data handling | 5 | 4.5 | 4.5 |
| C: code quality | 5 | 4 | 4 |
| C: technique | 20 | 16 | 15.5 |
| C: output | 5 | 4 | 4 |
| D: testing | 5 | 4.5 | 4.5 |
| D: meaning of the results | 10 | 8.5 | 8 |
| D: strengths and limits | 5 | 4.5 | 4.5 |
| E: fairness | 5 | 4.5 | 4.5 |
| E: sustainability | 5 | 4 | 4 |
| **Total** | **100** | **85** | **84** |

**Fixed after this round:** the contradictions they found (waiting time, small countries counted in two ways, number of tests, missing people and the one failed theft), a direct answer to the question of Part C, the order of the limits, names cut in tables, values on the charts, the main contest with three seeds, and k-means on all ten clues.

**Not fixed, and why**
- Part A stays dense. The owner rewrites it in their own words, and that is the moment to shorten it.
- Some long lines of code stay. Splitting them now risks new faults late in the project.
- No CO2 figure, because no source for one was opened.
- The diagram shows confirmed thefts only as words in box 10.
