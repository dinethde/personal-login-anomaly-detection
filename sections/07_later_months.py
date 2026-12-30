"""Stage 7: do the patterns still hold from September to November? Same groups, same chosen groups, same limits."""
import pandas as pd
from clues import LOGIN_CLUES, TRIED_CLUES, to_scale
from common import DATA, END, LATER, save_table
from scoring import group_of_login, marked_logins, score

if __name__ == "__main__":
    logins = marked_logins(LATER, END)
    centres, patterns = pd.read_pickle(DATA / "centres.pkl"), pd.read_pickle(DATA / "patterns.pkl")
    clues = {"logins": pd.read_pickle(DATA / "clues_logins.pkl").loc[logins.index]}
    for kind in ("people", "networks"):
        table = pd.read_pickle(DATA / f"clues_{kind}.pkl")
        clues[kind] = table[table.index.get_level_values("month") >= LATER]
    print("thefts", logins["theft"].sum(), "honest", logins["honest"].sum(), flush=True)

    inside = {}
    for name, chosen in patterns["chosen"].items():
        kind = name.split()[0]
        table = clues[kind]
        if kind == "logins":
            table = table[LOGIN_CLUES + (TRIED_CLUES if "region" in name else [])]
        label = pd.Series(centres[name].predict(to_scale(table, kind).to_numpy()), index=table.index)
        inside[name] = group_of_login(label, kind, logins).isin(chosen)
        print(name, flush=True)
    forests, rows = pd.read_pickle(DATA / "forests.pkl"), clues["logins"][LOGIN_CLUES].to_numpy()
    for seed, limit in patterns["oddest"].items():
        forests[seed].set_params(n_jobs=4)
        inside[f"1% oddest logins, seed {seed}"] = pd.Series(-forests[seed].score_samples(rows) >= limit, index=logins.index)
    inside["known browser string alone"] = logins["known_browser"]
    pd.DataFrame(inside).to_pickle(DATA / "later_inside.pkl")

    save_table(pd.DataFrame({name: score(which, logins) for name, which in inside.items()}).T, "07_later")
    months = {(name, f"{month:%B}"): score(which[part.index], part)
              for name, which in inside.items() for month, part in logins.groupby("month")}
    save_table(pd.DataFrame(months).T.rename_axis(["pattern", "month"]).drop(columns="passes"), "07_months")
