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
