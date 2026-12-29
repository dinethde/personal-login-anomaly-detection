# Git workflow
- All work goes into **`dev`** through a pull request from a working branch. Never commit on `dev` or `main`, and never open a
  pull request into `main` unless the owner asks.
- **Atomic all the way:** one branch and one pull request per outcome, one commit per logical change. Commit after every change.
- Before starting work, making a branch, opening a pull request or merging, use the `opening-a-pull-request` skill.
- Before every commit, use the `writing-commits` skill. No tool attribution in commits or pull requests.
- After a fresh clone, or a change to `.githooks/`: `cp .githooks/* .git/hooks/`.
