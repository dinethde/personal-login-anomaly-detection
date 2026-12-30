"""Stage 8: half of the thefts come from one country. Do the kept patterns also catch the others?"""
import pandas as pd
from common import DATA, END, LATER, START, save_table
from scoring import group_of_login, marked_logins

if __name__ == "__main__":
    groups, chosen = pd.read_pickle(DATA / "groups.pkl"), pd.read_pickle(DATA / "patterns.pkl")["chosen"]
    countries = pd.read_pickle(DATA / "values.pkl")["country"]
    earlier, later = marked_logins(START, LATER), marked_logins(LATER, END)
    inside = {name: group_of_login(groups[name], name.split()[0], earlier).isin(chosen[name]) for name in chosen}
    periods = {"February to August": (earlier, inside), "September to November": (later, pd.read_pickle(DATA / "later_inside.pkl"))}
    most_common = earlier.loc[earlier["theft"], "country"].mode()[0]
    print("the country with the most thefts from February to August:", countries[most_common])

    results = {}
    for period, (logins, patterns) in periods.items():
        thefts = logins[logins["theft"]]
        there = thefts["country"] == most_common
        for name in ("networks 10", "networks 100", "logins 1000"):
            caught = patterns[name][thefts.index]
            results[period, name] = {
                "thefts from it": there.sum(), "caught there": (caught & there).sum(),
                "networks there": thefts.loc[there, "network"].nunique(),
                "thefts from elsewhere": (~there).sum(), "caught elsewhere": (caught & ~there).sum(),
                "honest logins from it": round((logins.loc[logins["honest"], "country"] == most_common).mean(), 5),
            }
    save_table(pd.DataFrame(results).T.rename_axis(["period", "pattern"]), "08_one_country")
