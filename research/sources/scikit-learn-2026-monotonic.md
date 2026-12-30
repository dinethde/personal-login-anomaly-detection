# scikit-learn (2026): telling boosted trees in which direction a clue works

**Full reference:** scikit-learn developers (2026) *User Guide 1.11: Ensembles*, part 1.11.1.1.5 'Monotonic Constraints', version 1.10.0. https://scikit-learn.org/stable/modules/ensemble.html
**Opened:** 30 December 2026, the web page
**Read:** the part on monotonic constraints and the lines just before it. A web page has no page numbers
**Used by card:** R4

## In short
In scikit-learn's boosted trees one can fix the direction of each clue: more of it may only raise the risk, never lower it.
This removes some strange rules a tree can learn from few or made-up thefts.
The guide itself says that this limits the model only a little.

## What they did
Software documentation. No data, no thefts, no test.

## What the source says

| Finding |
|---|
| `monotonic_cst` takes one number for each clue: 1 = may only go up, -1 = only down, 0 = free |
| For a yes-or-no question, "up" means a higher chance of the marked class |
| The constraints "only marginally constrain" the model: they hold when all other clues stay the same |

## How far can we trust it?
- **Limits the authors name:** no fixed directions for problems with more than two classes, nor for clues that are categories.
- It is the maker's own description of the tool, so good for *how*, silent on *how much it helps*.

## What we learn for version 3
- **Use:** if we try many trees, use `HistGradientBoostingClassifier` with fixed directions: "new address", "new network", "rarely changes" up; "number of earlier logins from this network" down. Fewer odd rules, and easier to explain.
- **Use:** check the installed version before writing code; ours may be older than 1.10.
- **Avoid:** believing that fixed directions stop learning by heart. The hidden-kind test still decides.
- **Against our plan:** none found.
- **Still open:** we found no study that measured the gain for account thefts.

This part is our own thinking, not the source's.
