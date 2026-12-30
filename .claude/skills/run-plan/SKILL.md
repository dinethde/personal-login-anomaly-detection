---
name: run-plan
description: Works through the task cards of the pattern search in order, R1 to R3 and then 3 to 10. Only the owner starts it.
disable-model-invocation: true
---

# Run the plan

## Start
1. Read `CLAUDE.md`, `.claude/PLAN.md` and the rules.
2. Turn the run on: `mkdir -p .claude/state && echo on > .claude/state/run`. Then `keep_going.py` stops the session from ending too early.
3. Find the first card that is not finished. The cards are the memory, not the chat.

## For each card, in order
1. Set its status to 🔄, in the card and in the plan. Do only what the card says.
2. Do every step under "How to check". Write what happened, with the date, in "Result of the check".
3. All passed: set ✅ in both places and commit. If one failed: set ❌, fix the cause, and check again. After three failed tries, stop and tell the owner.
4. Tell the owner in one or two plain lines what is done and what they can look at.

## Research cards, R1 to R3 and 9
Use the `/ego-browser` skill for every search, as in `.claude/rules/research.md`.
After R3, stop: give the owner a short summary and the changes it suggests, and wait for their answer. Write it in the plan. Only then start card 3.

## Waiting
For a running job or an answer: `echo wait > .claude/state/run`, then end the turn. It allows one stop.
Jobs of over a minute run through the watcher (`.claude/rules/jobs.md`).

**Stop and ask for:** an install, a change to a decision in the plan, a check you cannot fix, or anything outside the cards.
