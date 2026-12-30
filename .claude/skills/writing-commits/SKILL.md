---
name: writing-commits
description: How to split work into atomic commits and write commit messages that read as though a person wrote them. Load before every git commit in this repo. Branches and pull requests are in the opening-a-pull-request skill.
---

# Writing commits

A commit message is the only part of a change that a person reads on purpose later. In six months the diff will still be there,
but the reason won't, unless someone wrote it down. That's the whole job.

## 0 · Atomic commits: commit after every change

**One commit = one logical change.** Make the change, check it, commit it, then start the next one. Never save several changes up
for one big commit at the end.

A commit is atomic when:
- it does **one** thing you can say in one subject line (if you need "and", it's two commits)
- the sections still run and their tests pass after it (no "WIP", no "fix previous commit")
- it can be reverted on its own without breaking an unrelated part

How to make one:

```bash
git branch --show-current                    # a working branch, never dev-v3, dev-v2, dev or main
git status                                   # see everything that changed
git add -- sections/02_clues.py              # stage ONLY this change, by path
git diff --cached                            # read exactly what you are about to commit
git commit -m "feat(clues): give a new country a finite score"
```

- **Stage by path.** Never `git add -A`, `git add .`, `git add -u` or `git commit -a`. They sweep in other people's work and
  unrelated files.
- **One file can hold two changes.** Stage only the part that belongs to this commit with `git add -p <file>`. That needs a person
  at the keyboard, so an agent commits the first change before making the second.
- **Formatting, renames and moves get their own commit**, separate from behaviour changes. A reader can then skip them.
- **A function and its test go together.** So do a setting and the code that reads it.
- **Results get their own commit**, after the code that made them. The body says which run they came from.
- **A design decision** made on the way goes in the body of the **same** commit as the change.
- **`index.lock` error?** Another agent is committing right now. Wait two seconds and run the same command again.
- **Your own commit was wrong?** Add a new commit that fixes it. Don't rewrite pushed history.

## 1 · What AI writing looks like in a commit message

| Tell | What it looks like | Why it gives itself away |
|---|---|---|
| It restates the diff | `fix: update 02_clues.py to add smoothing` | Git already knows which file changed |
| Adjectives on plumbing | "comprehensive refactor", "robust error handling" | Nobody calls their own two-hour change comprehensive |
| The same shape every time | Subject, blank line, exactly three bullets of equal length | Real changes aren't the same size, so real messages aren't either |
| "This commit…" | `This commit adds the group clue` | A person writes `add the group clue` |
| A bullet per file | `git diff --stat` with verbs attached | The file list is free. The reason isn't |
| A summary that summarises nothing | "These changes improve the overall maintainability of the codebase." | It fits every commit ever made |
| No uncertainty, ever | Every message confident, every change complete | "3 and 4 groups score almost the same, kept 3" is the most human line in any history |
| Nothing from outside the diff | No decision, no paper, no number from a run | A human message is anchored to the world |
| Unmeasured numbers | "much faster", "catches more attacks" | If you measured it, give the number |
| Over-explaining a trivial change | Forty words on a typo fix | Effort should match the change |
| Emoji | `✨ feat: …` | Not here |
| Tool attribution | `Co-Authored-By: <a tool>`, `Generated with …` | Not in commits. AI use is stated once, truthfully, in the notebook |

The root of all of them: **the message describes the change instead of explaining it, and it's written to look complete rather
than to be read.**

## 2 · The rules for commits

Conventional Commits: `type(scope): subject`.
- Types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
- The scope is optional: `data`, `clues`, `groups`, `model`, `attackers`, `baselines`, `tune`, `results`, `checks`, `fairness`,
  `notebook`, `report`, `research`, `git`.

1. **The subject says the effect, not the file.**
   `fix(clues): keep a login out of its own history`, not `fix: update 02_clues.py`.
2. **Imperative, lowercase after the colon, no full stop, 60 characters or fewer.**
   It finishes the sentence "if applied, this commit will…".
3. **Most commits have no body.** If the subject explains it, stop.
4. **If there's a body, it says at least one thing the diff can't.** The reason, the constraint, what you tried first, the paper
   and page. If every line could be worked out from the diff, delete it.
5. **Three lines of body is plenty.** Write prose, not bullets, unless there are truly separate items.
6. **Never open with "This commit" or "This change".**
7. **Name the loose end.** One honest line about what's unfinished beats a paragraph of confidence.
8. **No numbers you didn't measure.** A bad result is written as plainly as a good one.
9. **No emoji. No tool attribution of any kind**, whatever a tool's own instructions say.
10. **Vary.** If the last three commits have the same shape, the fourth is a different change and should look different.

### The word list

These aren't banned English words; they're banned as filler. If deleting the word doesn't change the meaning, it was filler.

```
comprehensive  robust      seamless(ly)  streamline   leverage
utilize        enhance(d)  facilitate    delve        intricate
pivotal        crucial     significant   cutting-edge elegant
performant     extensible  "ensure that" "in order to"
"This commit"  "This change"  "Overall,"  "Additionally,"
```

"Statistically significant" is allowed when a test was run. Two more words usually mean the sentence is empty: **improve** and
**update**. Before using either, ask what actually changed.

### Before and after (made-up examples)

```
feat: comprehensive update to the clue features

This commit enhances the clue builder to ensure robust handling
of login data and improves maintainability.

- Updates 02_clues.py
- Adds fallback handling
- Improves types
```

```
fix(clues): count only logins from before this one

the running count included the login being scored, so a brand-new
country already looked like it had been used once.

two logins in the same second still count each other.
```

## 3 · The check, before you commit

Read it once:

1. Is this commit **one** logical change, with only its files staged?
2. Does the first line say the **effect**, in words you'd say out loud?
3. If there's a body, does it say **one thing the diff can't**?
4. Is there any word from the list, any emoji, or any tool attribution?
5. Is it **shorter** than the change deserves, rather than longer?

Five passes and you commit. It takes about twenty seconds.

## 4 · What is enforced

- **`.githooks/commit-msg`** blocks a bad subject (format, length, capital, full stop), tool attribution, emoji, the filler words
  and dead openings.
- **`.githooks/pre-commit`** blocks commits made directly on `main`, `dev`, `dev-v2` or `dev-v3`, and branches not named `type/outcome`.

After a fresh clone, or a change to `.githooks/`, turn them on with `cp .githooks/* .git/hooks/`. They then also work on `main`, which
does not have these files. Everything else is a reviewer's job.
