# %% [markdown]
# # 5. Simulated attackers
#
# The data marks very few takeovers, too few to compare models on. So I build **simulated** attacks. Each one starts from a
# real failed login from a known attack address, and is given a victim and a moment. The three types differ in what the
# attacker knows (the idea of Wiefling et al., 2022).
#
# | Simulated attacker | Knows | How the login is built |
# |---|---|---|
# | naive (simulated) | the password | a random attack row, every network equally likely |
# | VPN (simulated) | also the country | an attack row from the main country, with a common browser, system and device |
# | targeted (simulated) | also the device | an attack row from the main country, with the victim's most used browser, system and device |
#
# * **Victim:** a regular user picked at random, so that very busy users are not attacked all the time.
# * **Moment:** a random time after one of the victim's normal logins, in the same months. Real attackers may well prefer some
#   hours. These do not, so the time clues see the simulated attacks as arriving at any hour.
# * **No future:** the victim's habits are judged from logins before the attack only.
# * **No past:** a simulated attack is never added to anybody's history.

# %%
from collections import Counter

KINDS = ["naive", "vpn", "targeted"]
PERIODS = ["train", "test"]
DEVICE_VALUES = ["browser", "system", "device"]
PERIOD_END = {"train": pd.Timestamp(SETTINGS["train_end"]), "test": logins["time"].max().ceil("D")}

# What an attacker can learn about a victim: the victim's own normal logins, in time order.
victim_logins = logins[(logins["group"] == "regular") & logins["normal"]].reset_index(drop=True)
ROWS_OF = victim_logins.groupby("user").indices
TIMES = victim_logins["time"].to_numpy()
COUNTRIES = victim_logins["country"].to_numpy()
DEVICES = victim_logins[DEVICE_VALUES].to_numpy()


def used_before(values, user, time):
    """The part of `values` that belongs to this user's logins strictly before `time`."""
    rows = ROWS_OF[user]
    return values[rows[: np.searchsorted(TIMES[rows], np.datetime64(time), side="left")]]


def most_used(values):
    """The most frequent entry. In a tie, the one the user had first."""
    return Counter(values).most_common(1)[0][0]


def draw_moments(period, count, rng, among):
    """A random user, one of their normal logins in the period, and a random time after that login."""
    rows = victim_logins[victim_logins["period"] == period]
    if among is not None:
        rows = rows[rows["user"].isin(among)]
    users, starts, sizes = np.unique(rows["user"].to_numpy(), return_index=True, return_counts=True)
    chosen = rng.integers(len(users), size=count)
    after = rows["time"].iloc[starts[chosen] + rng.integers(sizes[chosen])].reset_index(drop=True)
    left = ((PERIOD_END[period] - after) // pd.Timedelta(milliseconds=1)).to_numpy()
    wait = pd.to_timedelta(1 + (rng.random(count) * (left - 1)).astype(np.int64), unit="ms")
    return pd.DataFrame({"time": (after + wait).astype(logins["time"].dtype), "user": users[chosen]})


def draw_victims(period, count, rng, main_country_only, among):
    """`count` victims and moments. If asked, only users whose usual country at that moment is the main country."""
    found = []
    while sum(map(len, found)) < count:
        moments = draw_moments(period, count, rng, among)
        if main_country_only:
            usual = [most_used(used_before(COUNTRIES, u, t)) for u, t in zip(moments["user"], moments["time"])]
            moments = moments[np.array(usual) == SETTINGS["main_country"]]
        found.append(moments)
    return pd.concat(found, ignore_index=True).head(count)


def rows_of_random_networks(pool, count, rng):
    """Picks a network first, then one of its rows, so that one very large network does not fill the naive attacks."""
    networks = list(pool.groupby("network").indices.values())
    rows = [networks[n] for n in rng.integers(len(networks), size=count)]
    return pool.iloc[[members[rng.integers(len(members))] for members in rows]]


def common_devices(victims, rng):
    """Browser, system and device of random normal training logins, never one of the victim's own."""
    everyone = logins[logins["part"] != ""]
    owners = everyone["user"].to_numpy()
    picks = rng.integers(len(everyone), size=len(victims))
    while (own := owners[picks] == victims.to_numpy()).any():
        picks[own] = rng.integers(len(everyone), size=own.sum())
    return everyone[DEVICE_VALUES].iloc[picks].to_numpy()


def users_of(part):
    """The random users the models learn from ("fit"), or those kept aside ("tune", "alarm")."""
    return logins.loc[logins["part"] == part, "user"].unique()


def make_attacks(kind, period, seed, among=None):
    """Simulated attacks of one kind for the training or the test months. The same call gives the same attacks.

    `among` limits the victims to these users. Without it, every regular user can be a victim.
    """
    # the kind and period are part of the seed, so that no two sets share their random numbers
    rng = np.random.default_rng([seed, 1 + KINDS.index(kind), 1 + PERIODS.index(period)])
    normal = (victim_logins["period"] == period).sum()
    count = round(normal * SETTINGS["attacks_per_100_logins"] / 100)
    attacks = draw_victims(period, count, rng, main_country_only=kind != "naive", among=among)

    pool = attack_pool[attack_pool["period"] == period]
    if kind == "naive":
        rows = rows_of_random_networks(pool[pool["any_country"]], count, rng)
    else:
        pool = pool[pool["country"] == SETTINGS["main_country"]]
        rows = pool.iloc[rng.integers(len(pool), size=count)]
    attacks[VALUES] = rows[VALUES].to_numpy()

    if kind == "vpn":
        attacks[DEVICE_VALUES] = common_devices(attacks["user"], rng)
    if kind == "targeted":
        habits = [most_used(map(tuple, used_before(DEVICES, u, t))) for u, t in zip(attacks["user"], attacks["time"])]
        attacks[DEVICE_VALUES] = np.array(habits)
    attacks["attacker"] = kind
    return attacks.sort_values(["user", "time"], kind="stable").reset_index(drop=True)


# %% [markdown]
# ## Checks on the simulated attacks
# Only the training months are built here. The test months stay closed until the settings are locked.

# %%
simulated = {kind: make_attacks(kind, "train", SETTINGS["seed"]) for kind in KINDS}

for kind, attacks in simulated.items():
    assert attacks.equals(make_attacks(kind, "train", SETTINGS["seed"]))  # the same call, the same attacks
    assert attacks["time"].max() <= PERIOD_END["train"]
    for attack in attacks.sample(min(200, len(attacks)), random_state=SETTINGS["seed"]).itertuples():
        # the long way: only this victim's normal logins from before the attack
        earlier = logins[(logins["user"] == attack.user) & logins["normal"] & (logins["time"] < attack.time)]
        assert len(earlier) > 0 and earlier["group"].iloc[0] == "regular"
        if kind != "naive":
            assert attack.country == SETTINGS["main_country"] == most_used(earlier["country"])
        if kind == "targeted":
            devices = earlier[DEVICE_VALUES].value_counts()
            assert devices[(attack.browser, attack.system, attack.device)] == devices.max()

# Building attacks must leave the past alone: the normal logins get the same clues as before any attack existed.
assert build_clues(training).equals(clues_training)
print("the simulated attacks pass their checks")

# %% [markdown]
# ## Marked takeovers, kept apart
# The fourth type, "very targeted", is **not simulated by me**: these are the takeovers marked in the data. They are never put in one
# number with the simulated attacks.

# %%
def marked_takeovers(period):
    """The marked takeovers of a period, in the same columns as the simulated attacks."""
    rows = logins[logins["takeover"] & (logins["period"] == period)]
    return rows[["time", "user", *VALUES]].assign(attacker="very targeted").reset_index(drop=True)


assert len(marked_takeovers("train")) == len(takeovers_training)
print(f"marked takeovers in the training months (not simulated by me): {len(marked_takeovers('train'))}")

# %% [markdown]
# ## What the simulated attackers look like
# Training months only. "Nothing new" counts the attacks where the victim had already used all five values: for the values, the
# attack looks like the victim. Such attacks stay in, because a real attacker can be that lucky too.

# %%
NAMES = {"naive": "naive (simulated)", "vpn": "VPN (simulated)", "targeted": "targeted (simulated)"}
NEW_FLAGS = [f"new_{column}" for column in VALUES]


def summary(attacks):
    nothing_new = (build_clues(attacks)[NEW_FLAGS] == 0).all(axis=1)
    return {
        "attacks": len(attacks),
        "victims": attacks["user"].nunique(),
        "countries": attacks["country"].nunique(),
        "networks": attacks["network"].nunique(),
        "largest network share": round(attacks["network"].value_counts(normalize=True).iloc[0], 3),
        "nothing new": int(nothing_new.sum()),
        "nothing new share": round(nothing_new.mean(), 3),
    }


table = pd.DataFrame({NAMES[kind]: summary(attacks) for kind, attacks in simulated.items()}).T
table = table.astype({column: int for column in ["attacks", "victims", "countries", "networks", "nothing new"]})
save_table(table.rename_axis("simulated attacker, training months"), "05_attacks")

# %% [markdown]
# A few simulated attacks of each type, to see what they are made of.

# %%
examples = pd.concat([attacks.sample(3, random_state=SETTINGS["seed"]) for attacks in simulated.values()])
examples["attacker"] = examples["attacker"].map(NAMES)
save_table(examples.set_index("attacker")[["time", "user", *VALUES]], "05_examples")
