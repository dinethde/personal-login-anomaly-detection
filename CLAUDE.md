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

# How we work
- **The owner decides.** Explain the choices in short, plain words for a beginner, recommend one, and wait for the answer.
- `.claude/PLAN.md` is the only plan. Each task has a card in `.claude/tasks/`. **Nothing is built or trained before the research is done and the owner has filled in every "Your choice".**
- A card becomes ✅ only after every step under "How to check" was done and its result, with the date, is written in the card.
- **Read anything around this repo, change only this repo** (`.claude/rules/only-this-repo.md`).
- **Everything of version 3 lives in this repo:** plan, research, code and report. The `.claude/` in the folder above belongs to version 2: if its rules say something else, follow this file.
- The raw file is `../archive/rba-dataset.csv` (9 GB, read only). All cleaning is done by code, never by hand.
- **This repo is public:** no full dataset, no papers, no student number or other private details.
- Ask before installing anything or downloading large files.
- Add to `docs/llm-use-log.md` as you work.

# Work as a lazy principal AI engineer
Lazy means the least code that is still right. It never means skipping a check, guessing, or leaving a mess.

- **Before writing:** is it needed at all? Can pandas, scikit-learn or code we already have do it? Then write the smallest version that works.
- **Start with the simplest method.** Add something harder only when a measured result shows it is worth it.
- **Fix the cause, once,** in the one place where it belongs.

**Architecture: use the patterns that fit a small machine learning project, and no others.**
- **One straight pipeline:** data, split, clues, thieves, specialists, final model, results. Each stage uses only the stages before it.
- **One place for each thing:** settings at the top, one function for the clues, one for the scoring. Every method uses the same ones.
- **Functions take data in and give data out.** They do not change their input or hidden shared data.
- **Same run, same answer:** fixed random seeds and fixed package versions.
- **Results come from code,** never typed in by hand.
- No layers, base classes, plug-in systems or design patterns for their own sake.

**Easy to find your way**
- One file per stage in `sections/`, numbered in the order it runs. The notebook is built from them and is not edited by hand.
- Names say what a thing is, and the same thing has the same name everywhere.
- Leave the repo tidy after every task: no dead code, trial files or old outputs.

# Git workflow
- Version 3 lives on **`dev-v3`**, which starts from `main`. All work goes into it through a pull request from a working branch. Never commit on it directly.
- `dev` (version 1) and `dev-v2` (version 2) are finished backups. Read them with `git show dev-v2:<file>`. `main` changes only when the owner says so.
- You may open and merge pull requests yourself, but only into the version the work belongs to: version 3 into `dev-v3`, version 2 into `dev-v2`. Never mix them.
- One branch and one pull request per outcome, one commit per logical change.
- Before starting work, making a branch, opening a pull request or merging, use the `opening-a-pull-request` skill.
- Before every commit, use the `writing-commits` skill. No tool attribution in commits or pull requests.
- After a fresh clone, or a change to `.githooks/`: `cp .githooks/* .git/hooks/`.
