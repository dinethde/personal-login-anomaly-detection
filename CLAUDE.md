# Git workflow
- Version 2 lives on **`dev-v2`**. All work goes into it through a pull request from a working branch. Never commit on it directly.
- `dev` is the finished version 1. `main` changes only when the owner says so.
- **Atomic all the way:** one branch and one pull request per outcome, one commit per logical change.
- Before starting work, making a branch, opening a pull request or merging, use the `opening-a-pull-request` skill.
- Before every commit, use the `writing-commits` skill. No tool attribution in commits or pull requests.
- After a fresh clone, or a change to `.githooks/`: `cp .githooks/* .git/hooks/`.
