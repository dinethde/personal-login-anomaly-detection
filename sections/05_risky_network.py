# %% [markdown]
# # 5. Specialist 2: the risky network
# Were there confirmed thefts on this network before? Both competitors divide the earlier thefts by the earlier logins:
#
# | | Formula | Idea |
# |---|---|---|
# | plain share | $\frac{\text{thefts}}{\text{logins}}$ | the simplest form |
# | fairer share | $\frac{\text{thefts} + m \cdot \text{average}}{\text{logins} + m}$ | with few logins we know little, so stay close to the average of all networks |
#
# * **A theft counts only after 7 full days,** and a login too. This is an assumption: the file does not say when a theft was confirmed.
# * **Old thefts and old logins fade** in the same way: after one half-life they count half.
# * **A stolen account counts once** on each network, so that one long theft does not look like many.
# * A network that nobody used before gets the average: "we do not know" is not "safe".
#
# The logins are counted in the whole file.


# %%
def faded_before(events, counts, half_life, wait, by_network=True):
    """For each event: the sum of earlier daily counts, on the same network or on all, each halved after every half-life."""
    days = lambda times: (times - pd.Timestamp("2020-01-01")).dt.days
    counts = counts.sort_values("day")
    weighted = counts["number"] * 2.0 ** (days(counts["day"]) / half_life)
    keys = ["network"] if by_network else []
    counts = counts[keys].assign(so_far=weighted.groupby(counts["network"]).cumsum() if by_network else weighted.cumsum(),
                                 last_day=counts["day"].astype("datetime64[us]"))
    today = events["time"].dt.normalize()
    asked = events[keys].assign(row=np.arange(len(events)), last_day=(today - pd.Timedelta(days=wait)).astype("datetime64[us]"))
    # strictly before: a theft never counts on its own day
    found = pd.merge_asof(asked.sort_values("last_day", kind="stable"), counts, on="last_day", by=keys or None, allow_exact_matches=False)
    return found.set_index("row")["so_far"].sort_index().fillna(0).to_numpy() * 2.0 ** (-days(today).to_numpy() / half_life)


def network_counts(data):
    """Logins and newly stolen accounts of every network on every day."""
    used = data["daily"].loc[data["daily"]["column"] == "network"]
    used = pd.DataFrame({"network": used["value"].astype(int), "day": used["day"], "number": used["logins"]})
    stolen = data["logins"][data["logins"]["theft"]].drop_duplicates(["user", "network"])
    return used, pd.DataFrame({"network": stolen["network"], "day": stolen["time"].dt.normalize(), "number": 1})


def theft_share(events, counts, m, half_life, wait=7):
    """Share of earlier logins on this network that were thefts. m = 0 is the plain share."""
    used, stolen = counts
    average = faded_before(events, stolen, half_life, wait, False) / np.maximum(faded_before(events, used, half_life, wait, False), 1)
    thefts, uses = faded_before(events, stolen, half_life, wait), faded_before(events, used, half_life, wait)
    return np.where(uses + m > 0, (thefts + m * average) / np.maximum(uses + m, 1e-9), average)


counts = network_counts(data)

# %% [markdown]
# ## Checks by hand
# Network 1 had 1 theft in 2 logins, network 2 had 10 in 10,000, and network 3 was never used. Average: 11 in 10,002.

# %%
long_ago, much_earlier, now = pd.Timestamp("2020-05-02"), pd.Timestamp("2020-04-02"), pd.Timestamp("2020-06-01 12:00")
toy_counts = (pd.DataFrame({"network": [1, 2], "day": long_ago, "number": [2, 10_000]}),
              pd.DataFrame({"network": [1, 2], "day": long_ago, "number": [1, 10]}))
toy_events = pd.DataFrame({"network": [1, 2, 3], "time": now})
check("risky network", "plain share of three networks: 1/2, 10/10,000 and the average", [0.5, 0.001, 11 / 10_002],
      theft_share(toy_events, toy_counts, 0, np.inf).tolist())
check("risky network", "fairer share, m = 1,000: 2.0998/1,002, 11.0998/11,000 and the average", [0.0020956, 0.0010091, 0.0010998],
      theft_share(toy_events, toy_counts, 1_000, np.inf).round(7).tolist())
fading = (pd.DataFrame({"network": 1, "day": [much_earlier, long_ago], "number": [2, 4]}),
          pd.DataFrame({"network": [1], "day": [long_ago], "number": [1]}))
check("risky network", "half-life 30: theft and 4 logins 30 days ago, 2 logins 60 days ago: 0.5 / (2 + 0.5)", 0.2,
      float(theft_share(toy_events.head(1), fading, 0, 30)[0]))
soon = pd.DataFrame({"network": 1, "time": pd.to_datetime(["2020-05-02 23:00", "2020-05-09 12:00", "2020-05-10 12:00"])})
check("risky network", "a theft does not count on its own day, nor on day 7, but from day 8", [0.0, 0.0, 0.5],
      theft_share(soon, toy_counts, 0, np.inf).tolist())

# %% [markdown]
# ## The settings
# Chosen on March to August only, by marked thefts caught when 0.3% of honest logins are stopped (about a third of the shared 1%).
# **Fixed before looking:** m = 1,000, 10,000 or 100,000, and a half-life of 30, 90 or 180 days or no fading. At a tie the simpler one wins:
# the plain share before the fairer one, and slower fading before faster.

# %%
early = logins["period"].isin(["learn", "gap", "limit"]) & (logins["time"] >= FIRST_LEARNING_DAY)
early_honest, early_thefts = logins[drawn_and_honest & early], logins[is_theft & early]


def thefts_caught(honest, thefts, share, **settings):
    line = alarm_line(theft_share(honest, counts, **settings), share)
    return theft_share(thefts, counts, **settings) > line


tried_networks = pd.DataFrame([
    {"m": m, "half-life": half_life, "caught": thefts_caught(early_honest, early_thefts, 0.003, m=m, half_life=half_life).sum()}
    for m in (0, 1_000, 10_000, 100_000) for half_life in (np.inf, 180, 90, 30)])
save(tried_networks.pivot(index="m", columns="half-life", values="caught").rename_axis(f"caught of {len(early_thefts)}, m"), "05_settings")
plain = tried_networks[tried_networks["m"] == 0].sort_values("caught", ascending=False, kind="stable").iloc[0]
fairer = tried_networks[tried_networks["m"] > 0].sort_values("caught", ascending=False, kind="stable").iloc[0]
kept = fairer if fairer["caught"] > plain["caught"] else plain
NETWORK_SETTINGS = {"m": float(kept["m"]), "half_life": float(kept["half-life"])}
print("chosen:", NETWORK_SETTINGS)

# %% [markdown]
# *Marked thefts from March to August. m = 0 is the plain share, "inf" means no fading.*

# %%
def network_score(clues, data):
    return theft_share(clues, network_counts(data), **NETWORK_SETTINGS)


practice_thefts = logins[is_theft & in_practice]
shown = {}
for name, best in {"plain share": plain, "fairer share": fairer}.items():
    for wait in (7, 0, 30, 60):
        settings = {"m": best["m"], "half_life": best["half-life"], "wait": wait}
        shown[name, wait] = {
            "March to August, 0.3%": x_of_y(thefts_caught(early_honest, early_thefts, 0.003, **settings)),
            "September to November, 0.3%": x_of_y(thefts_caught(practice_logins, practice_thefts, 0.003, **settings)),
            "September to November, 1%": x_of_y(thefts_caught(practice_logins, practice_thefts, 0.01, **settings))}
save(pd.DataFrame.from_dict(shown, orient="index").rename_axis(["share", "days until a theft counts"]), "05_contest")

# %% [markdown]
# *Marked thefts caught at a limit of 0.3% and 1%. We work with 7 days. The other waiting times show how much depends on that assumption: the picture
# is mixed, because 30 days did better from March to August and worse from September to November.*
#
# ## Who pays for it?
# A network is shared by many people. The table shows the networks with the most honest logins above the line in the practice months.

# %%
practice_share = network_score(practice_logins, data)
network_line = alarm_line(practice_share, 0.003)
stopped = practice_logins[practice_share > network_line]
theft_stopped = practice_thefts[network_score(practice_thefts, data) > network_line]
worst = stopped.groupby("network").agg(honest_logins_stopped=("user", "size"), honest_people=("user", "nunique"),
                                       country=("country", lambda values: values.mode()[0]))
worst["honest_logins_there"] = practice_logins["network"].value_counts().reindex(worst.index)
worst["marked_thefts_caught"] = theft_stopped["network"].value_counts().reindex(worst.index).fillna(0).astype(int)
save(worst.sort_values("honest_logins_stopped", ascending=False).head(10), "05_who_pays")
print(f"{len(stopped)} honest logins of {stopped['user'].nunique()} people on {stopped['network'].nunique()} networks are above the line, "
      f"of {len(practice_logins):,} logins. The sample holds about 1 in 33 people")

# %% [markdown]
# *Honest people on these networks pay for thefts that somebody else committed. So the answer to an alarm is a second proof, not a locked account.*
