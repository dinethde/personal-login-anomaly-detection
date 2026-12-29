# %% [markdown]
# # 3. Simulated thieves
# The data marks very few real thefts, too few to compare methods on. So I build **simulated** thieves, an idea used by Freeman
# et al. (2016) and Wiefling et al. (2022). They differ in what the thief knows:
#
# | Simulated thief | Knows | Where the values come from |
# |---|---|---|
# | easy | the password | a random failed login from a known attack address, with every network equally likely |
# | same country | also the country | such a row from Norway, with the browser, system and device of a random honest login |
# | **copycat** | also the device | such a row from Norway, with the victim's own most used browser, system and device |
# | home-network copycat | also hides well | like the copycat, but the network comes from another person's honest login and is new for the victim |
#
# * **The copycat is the main test,** because it is the hardest one with a network drawn by chance.
# * **The home-network copycat is held back.** It is never used for training or for choosing a setting. It shows if a method learned
#   "strange for this person", or only "looks like our list of attacks".
# * **No give-aways.** Each thief takes the place of a real honest login: same person, same moment. So the hour and the length of
#   the history cannot tell them apart. Only the values can.
# * The last three only target people who mostly log in from Norway, because the attack rows come from there.
# * A thief knows only the victim's habits from before the attack, and is never added to anybody's history.

# %%
KINDS = ["easy", "same country", "copycat", "home-network copycat"]
TRAINING_KINDS = ["easy", "same country", "copycat"]


def draw_home_rows(thieves, period, rng):
    """For each thief, a random honest login from Norway by somebody else, on a network that is new for the victim."""
    pool = logins[logins["honest"] & (logins["period"] == period) & (logins["group"] == "main")]
    pool = pool[pool["country"] == HOME]
    rows = pool.sample(len(thieves), replace=True, random_state=rng)
    while (known := count_before(thieves.assign(network=rows["network"].to_numpy()), history, "network") > 0).any():
        rows = pd.concat([rows[~known], pool.sample(known.sum(), replace=True, random_state=rng)])
        rows = rows.set_axis(np.concatenate([np.flatnonzero(~known), np.flatnonzero(known)])).sort_index()
    return rows


def make_thieves(kind, honest_logins, count, seed):
    """Up to `count` simulated thieves of one kind, each in the place of one of the honest logins. All are from one period."""
    rng = np.random.default_rng([seed, KINDS.index(kind)])
    period = honest_logins["period"].iloc[0]
    if kind != "easy":
        honest_logins = honest_logins[honest_logins["usual_country"] == HOME]
    victims = honest_logins.sample(min(count, len(honest_logins)), random_state=rng)
    thieves = victims[["time", "user", "usual_device"]].reset_index(drop=True)

    if kind == "home-network copycat":
        rows = draw_home_rows(thieves, period, rng)
    else:
        rows = attack_rows[
            (attack_rows["period"] == period) & (attack_rows["place"] == ("any" if kind == "easy" else "home"))
        ]
        weights = 1 / rows.groupby("network")["network"].transform("size") if kind == "easy" else None
        rows = rows.sample(len(thieves), replace=True, weights=weights, random_state=rng)
    for column in ["ip", *VALUES]:
        thieves[column] = rows[column].to_numpy()

    if kind == "same country":
        devices = everyone[DEVICE].sample(len(thieves), replace=True, random_state=rng)
        thieves[DEVICE] = devices.to_numpy()
    elif kind != "easy":
        thieves[DEVICE] = thieves["usual_device"].to_list()
    return thieves.drop(columns="usual_device")


# %% [markdown]
# ## What do they look like?
# The thieves below take the place of training logins. The first table looks for give-aways: hours and history should be about the
# same for thieves and honest people.

# %%
def describe(rows):
    clues = build_clues(rows, history, everyone)
    values_new, hour = clues[[f"new_{column}" for column in VALUES]] == 1, rows["time"].dt.hour
    return {
        "logins": len(rows),
        "average hour": hour.mean(),
        "at night (0 to 6)": (hour < 6).mean(),
        "typical history": clues["earlier_logins"].median(),
        "new network": values_new["new_network"].mean(),
        "nothing new": (~values_new).all(axis=1).mean(),
        "nothing new, not even the IP": ((~values_new).all(axis=1) & (clues["new_ip"] == 0)).mean(),
    }


example_thieves = {kind: make_thieves(kind, training_logins, 5_000, SEED) for kind in TRAINING_KINDS}
from_norway = logins.loc[training_logins.index, "usual_country"] == HOME
looks = {
    "honest": describe(training_logins), "honest, mostly from Norway": describe(training_logins[from_norway])
} | {f"{kind} (simulated)": describe(rows) for kind, rows in example_thieves.items()}
save(pd.DataFrame(looks).T.round(3), "03_thieves")

# %% [markdown]
# *The easy thieves should look like the first row, and the other two like the second, because they only target people from Norway.
# In hours and length of history they do, so those give nothing away. About a third of the copycats have "nothing new": by chance they
# use a network the victim already used. No method can catch many of those with these five values.*
#
# **Five simulated copycats beside their victims' usual logins:**

# %%
some = example_thieves["copycat"].head(5)
moments = logins.set_index(["user", "time"])[["usual_country", "usual_device"]]
usual = moments.loc[list(zip(some["user"], some["time"]))].reset_index(drop=True)
usual_networks = [
    logins.loc[(logins["user"] == user) & (logins["time"] < time), "network"].mode()[0]
    for user, time in zip(some["user"], some["time"])
]
save(
    pd.DataFrame(
        {
            "victim's usual country": usual["usual_country"],
            "thief's country": some["country"],
            "victim's usual network": usual_networks,
            "thief's network": some["network"],
            "victim's usual device": usual["usual_device"].map(", ".join),
            "thief's device": some[DEVICE].agg(", ".join, axis=1),
        }
    ),
    "03_copycats",
)

# %% [markdown]
# *Only the network and the IP address can give these simulated copycats away. The address is new for nearly every simulated thief, but also for
# about a quarter of honest logins, so it helps little (section 5).*

# %%
for kind, thieves in example_thieves.items():
    # the same seed gives the same thieves
    assert thieves.equals(make_thieves(kind, training_logins, 5_000, SEED))
    assert not thieves.equals(make_thieves(kind, training_logins, 5_000, SEED + 1))
for thief in example_thieves["copycat"].sample(100, random_state=SEED).itertuples():  # worked out again the long way
    before = logins[(logins["user"] == thief.user) & logins["honest"] & (logins["time"] < thief.time)]
    devices = before[DEVICE].value_counts()
    assert thief.country == HOME and devices[(thief.browser, thief.system, thief.device)] == devices.max()
print("the simulated thieves pass their checks")
