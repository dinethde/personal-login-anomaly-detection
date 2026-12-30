---
name: opening-a-pull-request
description: The branch and pull request workflow of this repo. Load before starting a piece of work, creating a branch, opening a pull request or merging. Every branch starts from dev-v3 and goes back into dev-v3, never into main.
---

# Branches and pull requests

```
feat/peer-groups ──PR──▶ dev-v3 ──(only when the owner says so)──▶ main
```

- **`dev-v3`** holds all the work. Nobody commits on it directly: it only receives pull requests.
- **`main`** is left alone. Only the owner decides when `dev-v3` goes into it.
- **`dev`** (version 1) and **`dev-v2`** (version 2) are finished and kept as backups. They are not changed from here.
- **A working branch** holds one piece of work, starts from the newest `dev-v3`, and is deleted after merging.

## 1 · Atomic branches

One branch = one outcome, named `type/outcome`: `feat/peer-groups`, `fix/clue-leak`, `test/known-answers`.
Types are the same as for commits. If the name needs "and", make two branches. If unrelated work turns up, finish or park this
branch and start another from `dev-v3`.

```bash
git switch dev-v3 && git switch -c feat/peer-groups
```

**Several agents at once:** each gets its own folder, so nobody changes branch under somebody else.

```bash
git worktree add .worktrees/peer-groups -b feat/peer-groups dev-v3
# after merging:
git worktree remove .worktrees/peer-groups && git branch -d feat/peer-groups
```

## 2 · Atomic pull requests

A pull request is atomic when:
- it gives **one** outcome, which its title says without "and"
- every commit in it is needed for that outcome (see the writing-commits skill)
- the sections run and the tests pass on the branch, with the newest `dev-v3` merged in
- `dev-v3` still works after merging it, and it can be reverted on its own

A large piece of work is several pull requests in a row, not one large one.

**Title:** same rules as a commit subject. **Body:** short prose under the parts that apply. Leave out empty ones.

```
Why: what was missing or wrong, and the decision behind it.
What changed: the outcome, not a list of files.
Checked: the command you ran and what it printed. Say what you did not check.
Loose ends: what is unfinished or surprised you.
```

No emoji, no tool attribution, no filler, no number you didn't measure.

## 3 · Open it into dev-v3

First read it as a stranger: `git log --oneline dev-v3..HEAD` (is each commit atomic?) and `git diff dev-v3...HEAD` (does everything
belong here?).

```bash
git push -u origin feat/peer-groups
gh pr create --base dev-v3 --title "feat(groups): group users by how they log in" --body-file <file>
```

Always write `--base dev-v3`. GitHub would otherwise choose `main`.

**When uploading is off** (no GitHub access, or the owner has not allowed it), do the same steps locally. The merge commit is the
pull request: title as subject, body as body.

```bash
git switch dev-v3 && git merge --no-ff feat/peer-groups -F <file>
```

## 4 · Merge

You may open and merge pull requests yourself (the owner said so on 30 December 2026), but only into the version you are working on:
version 3 work into `dev-v3`, version 2 work into `dev-v2`, never anywhere else. Read the whole diff first, and the checks must pass. Use a merge commit (`gh pr merge --merge --delete-branch`), never a squash: squashing throws the atomic
commits away. Then `git switch dev-v3 && git pull --ff-only`.

To undo a pull request: `git revert -m 1 <merge commit>` on a `revert/…` branch, with its own pull request into `dev-v3`.

## 5 · What is enforced

- `.githooks/pre-commit` refuses commits on `main`, `dev`, `dev-v2` and `dev-v3`.
- `.githooks/pre-push` refuses `main` and `dev` always, and `dev-v2` and `dev-v3` after their first upload.
