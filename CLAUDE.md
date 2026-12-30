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
- the checks and tests, and the locked rules in `.claude/PLAN.md`
- fair scoring, honest limits, and the word "simulated" for made-up thieves

**Before each commit, ask:** can I remove something and still get the same right answer? Can the owner explain this in two sentences?
If not, make it simpler, or explain it better.

# How we work
- **The owner decides.** Explain the choices in short, plain words, recommend one, and wait for the answer.
- `.claude/PLAN.md` is the plan of this branch. Each task has a card in `.claude/tasks/`. **Nothing is built before the research (R1 to R3) is done and the owner says yes.**
- A card becomes ✅ only after every step under "How to check" was done and its result, with the date, is written in the card.
- Web research uses the `/ego-browser` skill, as in `.claude/rules/research.md`.
- One agent does all the work. Ask before installing anything.
- The raw file is `../archive/rba-dataset.csv` (9 GB, read only). This repo is public: no full dataset, papers or private details.
- Add to `docs/llm-use-log.md` as you work.

# Work as a lazy principal AI engineer
Lazy means the least code that is still right. It never means skipping a check, guessing, or leaving a mess.

- **Before writing:** is it needed at all? Can pandas, scikit-learn or code we already have do it? Then write the smallest version that works.
- **Start with the simplest method.** Add something harder only when a measured result shows it is worth it.
- **Fix the cause, once,** in the one place where it belongs.

**Architecture: use the patterns that fit a small machine learning project, and no others.**
- **One straight pipeline:** data, clues, groups, answer key, results. Each stage uses only the stages before it.
- **One place for each thing:** settings at the top, one function for the clues, one for the scoring. Every method uses the same ones.
- **Functions take data in and give data out.** They do not change their input or hidden shared data.
- **Same run, same answer:** fixed random seeds and fixed package versions.
- **Results come from code,** never typed in by hand.
- No layers, base classes, plug-in systems or design patterns for their own sake.

**Easy to find your way**
- One file per stage in `sections/`, numbered in the order it runs.
- Names say what a thing is, and the same thing has the same name everywhere.
- Leave the repo tidy after every task: no dead code, trial files or old outputs.

# Git workflow
- This branch, **`feat/find-patterns`**, is a separate line of work. It starts from `main`, like version 2 did, and holds only the search for patterns.
- It is not merged anywhere unless the owner says so. Version 2 (`dev-v2`), version 1 (`dev`) and `main` are not touched from here.
- One commit per logical change. Before every commit, use the `writing-commits` skill. No tool attribution.
- After a fresh clone, or a change to `.githooks/`: `cp .githooks/* .git/hooks/`.
