"""Check of stage 7: the pattern of 1,000 login groups counted again, with distances worked out by hand and marks from the raw table."""
import numpy as np
import pandas as pd

centres = pd.read_pickle("data/centres.pkl")["logins 1000"].cluster_centers_
chosen = pd.read_csv("outputs/05_chosen_groups.csv")
chosen = chosen.loc[chosen["groups of"] == "logins 1000", "group"].to_numpy()
clues = pd.read_pickle("data/clues_logins.pkl")
clues = clues[[c for c in clues.columns if not c.endswith(("_region", "_city"))]]
tries = pd.read_pickle("data/tries.pkl")[["time", "user", "successful", "attack_ip", "theft"]]
later = tries[tries["successful"] & (tries["user"] != -4324475583306591935) & (tries["time"] >= "2020-09-01")]
ranges = pd.read_csv("outputs/02_clue_ranges.csv", index_col=[0, 1]).loc["logins"].loc[clues.columns]

honest = later[~later["theft"] & ~later["attack_ip"]]
some = honest.sample(100_000, random_state=5)
rows = pd.concat([later[later["theft"]], some])
points = ((clues.loc[rows.index] - ranges["average"]) / ranges["spread"]).to_numpy("float64")
nearest = np.concatenate([((part**2).sum(1)[:, None] - 2 * part @ centres.T + (centres**2).sum(1)).argmin(1)
                          for part in np.array_split(points, 20)])
in_pattern = np.isin(nearest, chosen)
thefts = int(later["theft"].sum())
print("thefts", thefts, "caught", in_pattern[:thefts].sum(), "| share of 100,000 random honest logins inside", in_pattern[thefts:].mean())
