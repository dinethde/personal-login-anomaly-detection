# Keep it simple
This comes before everything else here. The owner must be able to explain every line in a live demo.

**Simple**
- Write the plainest code that does the job. Add nothing "for later".
- One function does one thing. Make one only if it is used twice or makes the code easier to read.
- No classes, settings files or clever tricks where a function, a constant or a plain loop will do.
- Use what pandas and scikit-learn already offer. A new package needs the owner's yes.
- Add a file only if the notebook, its data or its report needs it. Delete what is no longer used: git remembers it.
- Comments say why, in plain words, not what the line does.

**But not too simple.** Never drop these to save lines:
- cleaning done in code, and the split by date
- clues made from earlier logins only
- the checks and tests, and the locked exam months
- fair scoring, honest limits, and the word "simulated" for made-up thieves

**Before each commit, ask:** can I remove something and still get the same right answer? Can the owner explain this in two sentences?
If not, make it simpler, or explain it better.

# Git workflow
- Version 2 lives on **`dev-v2`**. All work goes into it through a pull request from a working branch. Never commit on it directly.
- `dev` is the finished version 1. `main` changes only when the owner says so.
- **Atomic all the way:** one branch and one pull request per outcome, one commit per logical change.
- Before starting work, making a branch, opening a pull request or merging, use the `opening-a-pull-request` skill.
- Before every commit, use the `writing-commits` skill. No tool attribution in commits or pull requests.
- After a fresh clone, or a change to `.githooks/`: `cp .githooks/* .git/hooks/`.
