# LLM use log

Versions 1 and 2 have their own logs on `dev` and `dev-v2`. This one covers version 3.

| Date | Tool | What it was used for | Checked how |
|---|---|---|---|
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Explained the techniques, set up `dev-v3` and drafted the plan and task cards. The owner chose the direction: several models, each for one kind of thief. The owner asked that every source is stored in depth. No code was written | Hooks tried with right and wrong input; the numbers in `research/starting-point.md` compared with the saved tables |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6), four agents and a main session | Step 1, research: searched the web and our papers, wrote 74 source files, eight notes and `research/answers.md` with a suggestion for each decision. No code, no training. The owner decides | Each note was checked by an agent that did not write it, against the sources opened again; corrections are listed in `research/checks/`. Two papers found late were read only once |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6) | Steps 2 and 3, planning: wrote the ten decisions of the owner into the plan, cut the cards to 14, and added a check that files outside this repo do not change. Nothing was built |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6), automatic run started by the owner | Step 4: wrote and ran the code of sections 1 to 7 by the approved cards | Examples worked out by hand, a second count of the raw file, slow recounts of 200 logins, and a second run with the same tables. Results are in cards 4.1 to 4.7 |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6), automatic run | Step 5: the practice test and the final test. The rules were locked first. The owner chose to hand in version 3, although one of the four conditions was narrowly missed | Version 2's code gave its saved numbers again. Two code errors stopped the final test before it showed a result; both repairs are in `docs/decisions.md` |
| 30 Dec 2026 | Claude Code (Claude Opus 5.6), one writer agent and the main session | Step 6: the first draft of the report, the diagram and the notebook. The owner still has to put the report in their own words | Every percentage was compared with the saved tables, and every cited number with the source files. The notebook ran in an empty folder and gave the same results |
