---
name: run-plan
description: Works through the task cards of version 3 in order, R1 to R8 and then 4.1 to 7.3. Only the owner starts it.
disable-model-invocation: true
---

# Run the plan

## Start
1. Work inside this repo: `cd` into it. Check that `dev-v3` is clean and up to date. If a working branch is open from an earlier run, finish that first.
2. Read `CLAUDE.md`, `.claude/PLAN.md`, the rules `only-this-repo`, `accuracy`, `jobs` and `agents`, and the two git skills. Read other rules and `RUBRIC.md` when a card needs them.
3. **Which hooks are on?** They load only when Claude was started inside this repo.
   - Started here: `mkdir -p .claude/state && echo on > .claude/state/run`. Then `keep_going.py` stops the session from ending too early.
   - Started in a parent folder: skip that, and keep going on your own. Do not use the `/run-plan` command there: it may start version 2.
4. Find the first card that is not finished. The cards are the memory, not the chat.

## Automatic run
When the owner asks for it, their message approves the cards and the answers under "The automatic run" in the plan. That covers the packages, the agents, opening the final test and February, and merging into `dev-v3`.
- Do not end the turn between cards. End it only to wait for a background job, or for a stop that the plan lists.
- If only the owner can do something, finish everything else first, then give them the list.
- Talk to the owner in short, simple English. They are a beginner.

## For each card, in order
1. Set its status to 🔄. Do only what the card says.
2. Do every step under "How to check". Write what happened, with the date, in "Result of the check".
3. All passed: set ✅ and commit. If one failed: set ❌, fix the cause, and check again. After three failed tries, stop and tell the owner.
4. When all cards of a step are finished, update the table at the top of the plan.
5. Tell the owner in one or two plain lines what is done and what they can look at.

## Research, R1 to R8
Four agents side by side, then a review, as in section 1 of the plan and `.claude/rules/agents.md`. Steps 1 to 3 above are done by the main session for each card, after its review.

## Stops
**In an automatic run, "The automatic run" in the plan answers the stops below.** Stop only for what it lists.
- **After R8:** give the owner a one-page summary and a suggestion for each decision. Do not start card 4.1 before every "Your choice" in the plan is filled in by them.
- **Before 5.2, the final test:** it is opened once, and only when the owner says so. No rule or setting of that model changes after it. February stays closed until card 7.2, which also needs their yes.
- **Where a card says "Stop":** show the owner what it asks for and wait.
- **Also stop for:** an install, a large download, a change to a decision, a check you cannot fix, or the owner's own details.

## Waiting
For a running job or an answer: `echo wait > .claude/state/run`, then end the turn. It allows one stop.
Jobs of over a minute run through the watcher (`.claude/rules/jobs.md`).
