"""Stage 6: SIMULATED copycats of February to August, placed into the finished groups. They are made up and never counted as thefts.

A copycat takes the place of a real honest login: same person, same moment. It has the victim's own most used browser string.
Its address comes from a failed try from a known attack address in Norway, or, for the home-network copycat, from another
person's honest login in Norway on a network that is new for the victim. Both kinds are the ones of version 2.
"""
import importlib

import numpy as np
import pandas as pd
from clues import LOGIN_CLUES, TRIED_CLUES, login_clues, pair, to_scale
from common import DATA, LATER, SEED, save_table
from scoring import group_of_login

stage_2 = importlib.import_module("02_clues")
COUNT = 5_000
PLACE = ["ip", "country", "network", "region", "city"]
DEVICE = ["agent", "browser", "system", "device", "browser_name", "system_name"]


def choose_victims(logins, home, rng):
    """Random honest logins of people who mostly logged in from Norway before, with their most used browser string until then."""
    honest = logins[~logins["attack_ip"] & ~logins["theft"] & (logins["time"] < LATER)]
    tried = honest.sample(4 * COUNT, random_state=rng)
    history = {person: rows for person, rows in logins[logins["person"].isin(tried["person"])].groupby("person")}
    victims = []
    for login in tried.itertuples():
        before = history[login.person]
        before = before[before["moment"] < login.moment]
        if len(before) and before["country"].mode()[0] == home:
            usual = before[before["agent"] == before["agent"].mode()[0]].iloc[-1]
            victims.append({"time": login.time, "moment": login.moment, "day": login.day, "person": login.person, **usual[DEVICE]})
    return pd.DataFrame(victims).head(COUNT)


def draw_new_networks(victims, pool, logins, rng):
    """For each victim a random row of the pool, drawn again while the victim already used its network."""
    used = logins[["person", "network", "moment"]].groupby(["person", "network"])["moment"].min()
    used.index = pair(used.index.get_level_values(0).to_series(), used.index.get_level_values(1).to_series())
    rows = pool.sample(len(victims), replace=True, random_state=rng).reset_index(drop=True)
    while True:
        first = used.reindex(pair(victims["person"], rows["network"])).to_numpy()
        known = first < victims["moment"].to_numpy()
        if not known.any():
            return rows
        rows.loc[known] = pool.sample(known.sum(), replace=True, random_state=rng).to_numpy()


if __name__ == "__main__":
    tries, logins, failed = stage_2.prepare(pd.read_pickle(DATA / "tries.pkl"))
    home = pd.read_pickle(DATA / "values.pkl")["country"]
    home = list(home).index("NO")
    rng = np.random.default_rng(SEED)
    victims = choose_victims(logins, home, rng)
    early = tries[(tries["time"] < LATER) & (tries["country"] == home) & ~tries["theft"]]
    attacks = early.loc[early["attack_ip"] & ~early["successful"], PLACE]
    honest = early.loc[early["successful"] & ~early["attack_ip"], PLACE]
    places = {"copycat": attacks.sample(len(victims), replace=True, random_state=rng).reset_index(drop=True),
              "home-network copycat": draw_new_networks(victims, honest, logins, rng)}
    print(len(victims), "simulated copycats of each kind", flush=True)

    groups, centres, patterns = (pd.read_pickle(DATA / f"{name}.pkl") for name in ("groups", "centres", "patterns"))
    forests, results = pd.read_pickle(DATA / "forests.pkl"), {}
    for kind, place in places.items():
        copycats = pd.concat([victims, place], axis=1)
        copycats["month"] = copycats["time"].dt.to_period("M").dt.to_timestamp()
        clues = login_clues(copycats, logins, failed)
        print(kind, clues[["new_network", "new_country", "new_agent", "new_ip"]].mean().round(3).to_dict(), flush=True)
        inside = {}
        for name, chosen in patterns["chosen"].items():
            if name.startswith("logins"):
                columns = LOGIN_CLUES + (TRIED_CLUES if "region" in name else [])
                label = pd.Series(centres[name].predict(to_scale(clues[columns], "logins").to_numpy()))
            else:
                label = group_of_login(groups[name], name.split()[0], copycats)
            inside[name] = label.isin(chosen).mean()
        for seed, limit in patterns["oddest"].items():
            inside[f"1% oddest logins, seed {seed}"] = (-forests[seed].score_samples(clues[LOGIN_CLUES].to_numpy()) >= limit).mean()
        results[f"{kind} (simulated)"] = inside
    save_table(pd.DataFrame(results).round(4), "06_copycats_simulated")
