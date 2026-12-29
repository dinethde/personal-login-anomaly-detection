# LLM use log

Raw material for the LLM-use statement in Part A (brief p.2). The student must edit the final statement so it is true of the finished report.

| Date | Tool | What it was used for | Checked how |
|---|---|---|---|
| 26-27 Dec 2026 | Claude | Finding papers and datasets, notes on 22 papers, project plan (`cw-plan.md`). [Student to confirm this row] | [Student to complete] |
| 28 Dec 2026 | Claude Code (Claude Opus 5.6) | Setup: extracted text from the brief and local PDFs, read the Wiefling and Freeman papers and the dataset README, created `sources.md` | Each fact is recorded with a page or URL |
| 28 Dec 2026 | Claude Code, research subagents | Checked the plan's claims against the papers; searched the web for technique sources (built-in web tools and the alphaXiv reader); wrote references | Facts have a page or URL and a status; the main claims were re-read by the main session. Student still to check the marked reference details |
| 28 Dec 2026 | Claude Code, writing subagents | First drafts of Parts A and B | Checked against `sources.md` and `RUBRIC.md` |
| 28 Dec 2026 | Claude Code, diagram and writing subagents | Drew the system diagram in Figma; first draft of the Part C text. No code was written or run and no results were produced | Diagram compared with `PLAN.md` and Part C; example arithmetic recomputed |
| 28 Dec 2026 | Claude Code, reviewer subagent and main session | Reviewed the drafts against the rubric, applied fixes, built the Word file with `build_docx.py` | See `review-a.md`, `review-b.md`, `review-c.md` |
| 29 Dec 2026 | Claude Code (Claude Sonnet 5.6) | Set up the research workflow (plan, rubric, agents, checks) and tidied the folder. No report text was changed | Hooks tested; report files left as they were apart from this log and the build script path |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Aligned the master plan, task cards, task index and board. No report text was changed | Script compared stage, wave, needs, agent and output file of every card with the plan |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Added the student's rules for explaining run 1's gaps to task G1 and the plan. No report text was changed | Plan, task list, card and board compared |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Listed run 1's gaps and open questions in `research/gaps.md`. No report text was changed | Compared with the current drafts by Claude; not yet checked by the student |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Listed run 1's partly fixed and fixed items too; inspected the plan and fixed wording and links between its files. No report text was changed | Script compared task list, cards and board |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Task G1: compared the gap list with the drafts, added GAP-25 and a second fault in the smoothing formula, wrote possible solutions and recommendations in `research/gaps.md`, and built an interactive explainer page. No report text was changed | Arithmetic recomputed by script; page controls tested in a browser. Solutions not yet agreed by the student |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Recorded the solutions the student chose, counted the facts in the dataset file, and rewrote the plan so the prototype comes first. No report text was changed | Counts made with two tools and compared; plan, cards, board and gaps compared by `check_plan.py` |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Added task statuses and a multi-agent setup to the plan. No report text or prototype code was written | Status script and plan checker tried on a copy, including wrong input |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Made a beginner explainer of the design, the 25 agreed solutions and the plan (`research/project-explainer.html`). It includes a small demo autoencoder trained on the scikit-learn digits, which is not part of the prototype. No report text was changed | Takeover counts recomputed from the count file; page viewed in dark and light mode |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Added a tuning task, a locked final test, two-marker scoring and an autopilot to the plan. No report text or prototype code was written | Simulated run of the task list on a copy with stand-in files |
| 29 Dec 2026 | Claude Code (Claude Opus 5.6) | Wrote the git workflow (two skills, hooks) from a sample the student gave, and moved the drafts, sources and research notes into this repo. No report text was changed | Hooks tried on a copy with right and wrong input; copied files compared byte by byte |
