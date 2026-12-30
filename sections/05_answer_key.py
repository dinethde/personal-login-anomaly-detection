"""Stage 5: the marks are opened. Where did the thefts of February to August land in the finished groups?"""
import hashlib

import numpy as np
import pandas as pd
from clues import LOGIN_CLUES, TRIED_CLUES, strongest_clues
from common import DATA, LATER, OUTPUTS, SEED, START, save_table
from scoring import choose_groups, count_groups, group_of_login, marked_logins, score

ODDEST = 0.01


def check_unchanged(groups):
    """The groups must be the ones that were saved before the marks were opened."""
    saved = pd.read_csv(OUTPUTS / "03_fingerprints.csv", index_col=0)["fingerprint"]
    for name, label in groups.items():
        assert hashlib.sha256(label.to_numpy("int16").tobytes()).hexdigest()[:16] == saved[name], name


if __name__ == "__main__":
    groups, centres = pd.read_pickle(DATA / "groups.pkl"), pd.read_pickle(DATA / "centres.pkl")
    check_unchanged(groups)
    logins = marked_logins(START, LATER)
    print("thefts", logins["theft"].sum(), "honest", logins["honest"].sum(), flush=True)

    results, chosen, all_counts, members = {}, {}, [], []
    for name in groups:
        kind = name.split()[0]
        label = group_of_login(groups[name], kind, logins)
        counts = count_groups(label, logins)
        chosen[name] = choose_groups(counts)
        results[name] = {"groups": len(chosen[name])} | score(label.isin(chosen[name]), logins)
        all_counts.append(counts.assign(**{"groups of": name}).reset_index())
        columns = (LOGIN_CLUES + (TRIED_CLUES if "region" in name else []) if kind == "logins"
                   else pd.read_pickle(DATA / f"clues_{kind}.pkl").columns)
        words = strongest_clues(centres[name].cluster_centers_, list(columns))
        members += [{"groups of": name, "group": group, **counts.loc[group], "what it is": words[group]} for group in chosen[name]]
        print(name, results[name]["caught"], results[name]["honest inside"], flush=True)
    odd = pd.read_pickle(DATA / "oddness.pkl")
    limits = odd.quantile(1 - ODDEST)
    for seed in odd:
        results[f"1% oddest logins, seed {seed}"] = score(odd[seed] >= limits[seed], logins)
    results["known browser string alone"] = score(logins["known_browser"], logins)

    pd.concat(all_counts)[["groups of", "group", "theft", "honest"]].to_csv(OUTPUTS / "05_counts.csv", index=False)
    pd.DataFrame(members).to_csv(OUTPUTS / "05_chosen_groups.csv", index=False)
    pd.to_pickle({"chosen": chosen, "oddest": limits.to_dict()}, DATA / "patterns.pkl")
    save_table(pd.DataFrame(results).T, "05_patterns")
