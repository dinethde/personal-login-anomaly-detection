"""Stage 4: Isolation Forest gives every login an oddness score. It learns from February to August and does not open the marks."""
import numpy as np
import pandas as pd
from clues import LOGIN_CLUES
from common import DATA, LATER, SEED, save_table
from sklearn.ensemble import IsolationForest

SEEDS = [SEED, 1, 2]
ODDEST = 0.01


def oddness(rows, seed):
    """A higher number is odder. 100 trees and 256 rows for each tree, as in Liu et al. (2008)."""
    forest = IsolationForest(n_estimators=100, max_samples=256, random_state=seed).fit(rows)
    return forest, -forest.score_samples(rows)


if __name__ == "__main__":
    logins = pd.read_pickle(DATA / "logins.pkl")
    logins = logins[logins["time"] < LATER]
    table = pd.read_pickle(DATA / "clues_logins.pkl").loc[logins.index, LOGIN_CLUES]
    rows = table.to_numpy()

    scores, forests = {}, {}
    for seed in SEEDS:
        forests[seed], scores[seed] = oddness(rows, seed)
        print("seed", seed, flush=True)
    assert np.array_equal(oddness(rows, SEED)[1], scores[SEED])
    print("the same seed gives the same scores", flush=True)
    scores = pd.DataFrame(scores, index=logins.index)
    scores.to_pickle(DATA / "oddness.pkl")
    pd.to_pickle(forests, DATA / "forests.pkl")

    odd = scores >= scores.quantile(1 - ODDEST)
    save_table(pd.DataFrame({
        "logins called odd": odd.sum(), f"also odd with seed {SEED}": odd[odd[SEED]].mean().round(3),
        "lowest score called odd": scores.quantile(1 - ODDEST).round(4),
    }).rename_axis("seed"), "04_seeds")

    ten = scores[SEED].nlargest(10).index
    apart = (table.loc[ten] - table.median()) / table.std()
    save_table(pd.DataFrame({
        "score": scores.loc[ten, SEED].round(3).to_numpy(),
        "earlier logins": np.expm1(table.loc[ten, "earlier_logins"]).round().astype(int).to_numpy(),
        "new values": table.loc[ten, [c for c in LOGIN_CLUES if c.startswith("new_")]].sum(axis=1).astype(int).to_numpy(),
        "why it is odd": [", ".join(f"{'high' if row[c] > 0 else 'low'} {c.replace('_', ' ')} ({row[c]:+.1f})"
                                    for c in row.abs().nlargest(4).index) for _, row in apart.iterrows()],
    }, index=pd.RangeIndex(1, 11, name="rank")), "04_ten_oddest")
