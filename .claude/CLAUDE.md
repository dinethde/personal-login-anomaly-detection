# CW1 version 2: account takeover from surprising logins (6COSC020W)

Deadline **6 January 2027, 1:00pm IST**. Code changes stop on **2 January**. If v2 is not working by then, v1 (branch `dev`) is submitted.

## How we work
- **The user makes the decisions.** Explain the choices in plain words, recommend one, and wait for the answer.
- **Nothing is built or trained until the user has approved the plan.**
- Work as the student doing this coursework: own the marks, and be able to defend every choice in the demo.
- **The role never changes the facts.** Do not write that something was read, run or confirmed unless it was.
- The user is a beginner. Use short, simple explanations.

## The plan
`.claude/PLAN.md` is the only plan: steps, tasks and decisions. Follow it in order. Each task's status is at the top of its card in `.claude/tasks/`: keep it true. A card becomes ✅ only after every step under "How to check" was really done and its result, with the date, is written in the card. Never fill in "Your choice" yourself.
The table at the top of the plan shows the open step. Change it only when the user says the step is finished, or during `/run-plan` when all its cards are. Every task has a card in `.claude/tasks/`: R1 to R8 for research, 4.1 to 7.8 for the rest.

## Layout
| Path | What it is |
|---|---|
| `personal-login-anomaly-detection/` | The code repo, on GitHub. All v2 work goes into `dev-v2` |
| Branch `feat/find-patterns` of the code repo | Open in the code folder since 30 December (`git switch dev-v2` shows version 2). A small side study that groups logins, people and networks. Its plan, cards, hooks and skills are in the `.claude/` of the code repo, not here. Not merged unless the user says so |
| `research/` | Notes, checks and `previous/`: earlier findings and a read-only copy of version 1 |
| `archive/` | The raw dataset (9 GB). Read only |
| `.claude/RUBRIC.md` | The marking scheme as checks |
| `../2026_6COSC020W_CW - Tagged.pdf` | The brief (marking scheme p.4, grade bands p.5) |
| `../Reserach papers/` | Source PDFs (spelled this way) |

## Always
- The submission is **one notebook** holding the data, the code and Parts A to E.
- v1's September to November results have been seen, so those months are no longer a fresh exam. Say so wherever they are used.
- **All data cleaning is done by code in the notebook, never by hand.** Nobody opens a data file and edits, deletes or fixes rows.
- Made-up data only for attacks and small tests, always labelled.
- Add to the repo's `docs/llm-use-log.md` as you work; the brief requires stating LLM use.
- Ask before installing anything or downloading large files.
- Having no demo costs 50% of the marks: the user must be able to explain every part.
