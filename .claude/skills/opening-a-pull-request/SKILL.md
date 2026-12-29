---
name: opening-a-pull-request
description: The branch and pull request workflow of this repo. Load before starting a piece of work, creating a branch, opening a pull request or merging. Every branch starts from dev and goes back into dev, never into main.
---

# Branches and pull requests

```
feat/peer-groups ──PR──▶ dev ──(only when the owner says so)──▶ main
```

- **`dev`** holds all the work. Nobody commits on it directly: it only receives pull requests.
- **`main`** is left alone. Only the owner decides when `dev` goes into it.
- **A working branch** holds one piece of work, starts from the newest `dev`, and is deleted after merging.

## 1 · Atomic branches

One branch = one outcome, named `type/outcome`: `feat/peer-groups`, `fix/clue-leak`, `test/known-answers`.
Types are the same as for commits. If the name needs "and", make two branches. If unrelated work turns up, finish or park this
branch and start another from `dev`.

```bash
git switch dev && git switch -c feat/peer-groups
```

**Several agents at once:** each gets its own folder, so nobody changes branch under somebody else.

```bash
git worktree add .worktrees/peer-groups -b feat/peer-groups dev
# after merging:
git worktree remove .worktrees/peer-groups && git branch -d feat/peer-groups
```

## 2 · Atomic pull requests

A pull request is atomic when:
- it gives **one** outcome, which its title says without "and"
- every commit in it is needed for that outcome (see the writing-commits skill)
- the sections run and the tests pass on the branch, with the newest `dev` merged in
- `dev` still works after merging it, and it can be reverted on its own

A large piece of work is several pull requests in a row, not one large one.

**Title:** same rules as a commit subject. **Body:** short prose under the parts that apply. Leave out empty ones.

```
Why: what was missing or wrong, and the decision behind it.
What changed: the outcome, not a list of files.
Checked: the command you ran and what it printed. Say what you did not check.
Loose ends: what is unfinished or surprised you.
```

No emoji, no tool attribution, no filler, no number you didn't measure.

## 3 · Open it into dev

First read it as a stranger: `git log --oneline dev..HEAD` (is each commit atomic?) and `git diff dev...HEAD` (does everything
belong here?).

```bash
git push -u origin feat/peer-groups
gh pr create --base dev --title "feat(groups): group users by how they log in" --body-file <file>
```

Always write `--base dev`. GitHub would otherwise choose `main`.

**When uploading is off** (no GitHub access, or the owner has not allowed it), do the same steps locally. The merge commit is the
pull request: title as subject, body as body.

```bash
git switch dev && git merge --no-ff feat/peer-groups -F <file>
```

## 4 · Merge

Merge only after someone other than the author has read the diff, and the checks pass. For agents: the builder writes, the main
session reads and merges. Use a merge commit (`gh pr merge --merge --delete-branch`), never a squash: squashing throws the atomic
commits away. Then `git switch dev && git pull --ff-only`.

To undo a pull request: `git revert -m 1 <merge commit>` on a `revert/…` branch, with its own pull request into `dev`.

## 5 · What is enforced

- `.githooks/pre-commit` refuses commits on `main` and `dev`.
- `.githooks/pre-push` refuses `main` always, and `dev` after its first upload.
