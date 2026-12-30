# Git (code repo `personal-login-anomaly-detection/`)
- v2 lives on `dev-v2`, which starts from `main`. Every branch starts from `dev-v2` and goes back into it through a pull request.
- `dev` is the finished v1 and our backup submission. Do not change it. Read it with `git show dev:<file>`.
- `main` changes only when the user says so.
- Before a branch, pull request or merge, read the repo's `opening-a-pull-request` skill. Before every commit, read `writing-commits`.
- No tool attribution in commits or pull requests: the user asked for this. LLM use is stated in the notebook and `docs/llm-use-log.md`.
- The repo is public. Never put private details, the full dataset or the papers in it.
- `implementation/` is a second, local-only repo that backs up `.claude/` and `research/`. It has no remote and must never get one. v1's setup is at its tag `v1-final`.
