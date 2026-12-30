# LLM use log

Versions 1 and 2 have their own logs on `dev` and `dev-v2`. This one covers only the search for patterns.

| Date | Tool | What it was used for | Checked how |
|---|---|---|---|
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Explained the techniques, set up this branch and drafted the plan. The owner chose what to group and approved the two techniques. No analysis code was written | Git hooks tried with right and wrong input |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Wrote the task cards from the plan and copied the useful hooks, rules and settings of the version 2 setup into the repo. No analysis code was written | Each hook tried with input it must stop or let through |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Added four research cards to the plan: three before the build and one after the results. No research was done yet | Read again beside the plan |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Did the research of R1, R2 and R3 with ego-browser and wrote the three notes in `docs/research/`. It suggests changes to the plan; the owner accepted them the same day. No analysis code was written | Each source opened again and key words and numbers looked up on the named page. No second reader |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Wrote and ran the analysis code of cards 3 to 8 in `sections/` and the checks in `checks/`: data, clues, k-means groups, Isolation Forest, counting of thefts, simulated copycats, later months | Counts repeated with separate code, tiny examples by hand, 200 logins counted the slow way. One check was not met: the list of kept patterns was committed after the later months were counted (card 8) |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Did the research of R4 with ego-browser and wrote `docs/findings.md` | 22 facts looked up again on their pages; the numbers compared with the tables in `outputs/`. No second reader |
