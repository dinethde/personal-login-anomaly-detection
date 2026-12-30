---
name: run-plan
description: Works through every task card from 4.1 to 7.8, in order, until all are finished. Only the user starts it.
disable-model-invocation: true
---
# Run the whole plan

The user's start message is the yes for all steps, and for each thing it allows by name. What it does not allow still needs a yes.

## Start
1. Read `.claude/CLAUDE.md`, `.claude/PLAN.md`, `.claude/RUBRIC.md`, the rules, and the code repo's `CLAUDE.md` and its two skills.
2. If the start message approves section 3 of the plan, mark 3.3 to 3.5 as ✅ there.
3. Turn the run on: `mkdir -p .claude/state && echo on > .claude/state/run`. Then `keep_going.py` stops the session from ending too early.
4. Find the first card that is not finished. A new session carries on from there. The cards are the memory, not the chat.

## For each card, in the order of its "Start after" line
1. Set its status to 🔄. Read the card and what it lists. Do only that.
2. Do every step under "How to check". Write what happened, with the date, in "Result of the check".
3. All passed: tick the boxes, set ✅, and commit. If one failed: set ❌, fix the cause, and check again. After three failed tries, stop and tell the user.
4. When all cards of a step are finished, update the table at the top of the plan.
5. Tell the user in one or two plain lines what is done and what they can look at. Then go on without waiting.

Do not wait for the days in the plan: they are the latest dates, not the earliest.

## Shell jobs
Every job that can take over a minute runs through the health checker, as in `rules/jobs.md`. It warns when a job hangs, fails, runs far too long, or uses
too much of the computer. On a warning: look, tell the user in one line, then decide.

## Agents
One agent for steps 4 and 5. Several only to write and to score, as in `rules/agents.md`.

## When you have to wait
For a running job, an agent, or an answer: `echo wait > .claude/state/run`, then end the turn. It allows one stop. The end of a job or agent wakes the session.

**Stop and ask only for:** something the start message did not allow, a failed check you cannot fix, an install or a large download, a change to the nine decisions
or the exam rules, or the student's own details. While waiting, go on with any card that does not depend on the answer.

## The exam
Open it once, only after every check of 5.4 has passed and the start message, or a later message, says so. Never change a rule or setting after that.

## The end
Cards that only the user can do (practising the demo, their name and number, handing in) get `⏸ waiting for you`, with what they must do. Then give a short
report: what was built, the exam result, both scores, what failed, and what is left for them.
