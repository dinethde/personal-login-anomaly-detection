# %% [markdown]
# # 10. Who is asked too often?
#
# A **false alarm** asks an honest user to prove who they are. If some kinds of user are asked far more often than others, the
# system is unfair to them. This section takes the normal logins judged in section 7 and compares groups of them by:
#
# * how many earlier logins the user had,
# * whether the user is regular or short (fewer than five normal logins in the training months),
# * the type of device,
# * the country.
#
# **Two ways of drawing the alarm line**, both from section 7. The *common line* is the score that 5% of the regular users' normal
# logins go above. The *two alarm lines* are what a real service would use, set on logins that are not being judged.
#
# **What cannot be checked.** The data says nothing about age, gender or disability, so I cannot tell whether the system treats
# people differently on those. Country and device are only stand-ins: they say where a login came from, not who the person is.
#
# **How to read the shares.** The sample holds more regular users than their fair share, so every share is weighed back to the
# mix of the full file (as in section 7). The counts beside them are the logins and users really in the sample. All numbers come
# from **one seed**, one training of each model.

# %%
FAIR_MIN_LOGINS = 100  # below this I do not give a share
FAIR_DRAWS = 1000
FAIR_COUNTRIES = 5  # how many other countries are also shown by name
FAIR_RULES = {"common": "common 5% line", "two": "two alarm lines"}


def fair_interval(users, alarms, weights, seed):
    """The weighed share of alarms per column of `alarms`, and a 95% interval.

    One user's logins resemble each other, so they are not independent. The interval therefore redraws whole users, not single
    logins (a bootstrap), which makes it wider and more honest.
    """
    codes, names = pd.factorize(users)
    hits = np.zeros((len(names), alarms.shape[1]))
    np.add.at(hits, codes, alarms * weights[:, None])
    totals = np.bincount(codes, weights=weights)
    draw = np.random.default_rng(seed)
    redrawn = np.empty((FAIR_DRAWS, alarms.shape[1]))
    for number in range(FAIR_DRAWS):
        times = np.bincount(draw.integers(len(names), size=len(names)), minlength=len(names))
        redrawn[number] = times @ hits / (times @ totals)
    return hits.sum(axis=0) / totals.sum(), *np.quantile(redrawn, [0.025, 0.975], axis=0)


def fair_shares(rows, groupings, alarm_columns, min_logins=FAIR_MIN_LOGINS):
    """One line per grouping, group and alarm column.

    `groupings` is {grouping: {group: True or False per row}}. `rows` needs `user`, `weight` and the alarm columns.
    A group with fewer than `min_logins` logins gets its counts but no share.
    """
    lines = []
    for grouping, groups in groupings.items():
        for group, chosen in groups.items():
            part = rows[np.asarray(chosen)]
            share = low = high = np.full(len(alarm_columns), np.nan)
            if len(part) >= min_logins:
                alarms = part[alarm_columns].to_numpy(dtype=float)
                share, low, high = fair_interval(part["user"], alarms, part["weight"].to_numpy(dtype=float), SETTINGS["seed"])
            lines += [{"grouping": grouping, "group": group, "alarm": column, "logins": len(part), "users": part["user"].nunique(),
                       "share": share[i], "low": low[i], "high": high[i]} for i, column in enumerate(alarm_columns)]
    return pd.DataFrame(lines)


def fair_worst_over_best(shares):
    """For one grouping and alarm column: how many times more often the worst group is asked than the best one."""
    judged = shares.dropna(subset="share")
    if len(judged) < 2:
        return "too few to say"
    worst, best = judged.loc[judged["share"].idxmax()], judged.loc[judged["share"].idxmin()]
    if best["share"] == 0:
        return f"no alarm at all for {best['group']}"
    return f"{worst['share'] / best['share']:.1f} times ({worst['group']} over {best['group']})"


# %% [markdown]
# **A small test with made-up rows.** Group "x" has 4 logins with 1 alarm, group "y" 4 logins with 2, so "y" is asked twice as
# often. Group "z" has a single login, too few to say. In the last check one login of "x" weighs three times as much.

# %%
fair_toy = pd.DataFrame({"user": [1, 1, 2, 2, 3, 3, 4, 4, 5], "weight": 1.0, "alarm": [1, 0, 0, 0, 1, 0, 1, 0, 1]})
fair_toy_groups = {"made-up": {name: np.repeat(["x", "y", "z"], [4, 4, 1]) == name for name in "xyz"}}
fair_toy_shares = fair_shares(fair_toy, fair_toy_groups, ["alarm"], min_logins=4).set_index("group", drop=False)
assert fair_toy_shares["logins"].tolist() == [4, 4, 1] and fair_toy_shares["users"].tolist() == [2, 2, 1]
assert fair_toy_shares.loc[["x", "y"], "share"].tolist() == [0.25, 0.5] and np.isnan(fair_toy_shares.loc["z", "share"])
assert (fair_toy_shares.loc[["x", "y"], "low"] <= fair_toy_shares.loc[["x", "y"], "share"]).all()
assert (fair_toy_shares.loc[["x", "y"], "high"] >= fair_toy_shares.loc[["x", "y"], "share"]).all()
assert fair_worst_over_best(fair_toy_shares) == "2.0 times (y over x)"
fair_toy.loc[0, "weight"] = 3.0
assert fair_shares(fair_toy, fair_toy_groups, ["alarm"], min_logins=4)["share"].iloc[0] == 0.5  # 3 of a weight of 6
print("the grouping code gives the known answers on the made-up rows")

# %% [markdown]
# ## Which logins raise an alarm
# The judged logins are the normal logins of section 7, of regular and short users together.


# %%
def fair_alarms(models, normal):
    """The judged normal logins, with one True or False column for each rule and version."""
    rows = normal.assign(weight=weights_for_all_users(normal))
    aside = logins[logins["part"] == ("alarm" if OPEN_TEST else "tune")]  # as in section 7: never the judged logins
    aside_clues = all_clues(aside)
    for version in VERSIONS:
        scores = rows[f"score_{version}"].to_numpy()
        common = alarm_point(rows.loc[rows["group"] == "regular", f"score_{version}"], SETTINGS["false_alarms"])
        lines = alarm_lines(models[version].score(aside_clues), aside_clues["past_logins"].to_numpy())
        rows[f"common_{version}"] = scores > common
        rows[f"two_{version}"] = raises_alarm(scores, rows["past_logins"].to_numpy(), lines)
    return rows


def fair_groupings(rows):
    """Which rows belong to which group. The named countries are the largest ones by logins, whatever their result."""
    main = SETTINGS["main_country"]
    at_home = rows["country"] == main
    others = rows.loc[~at_home, "country"].value_counts()
    named = others[others >= FAIR_MIN_LOGINS].index[:FAIR_COUNTRIES]
    return {
        "earlier logins": {band: rows["past_logins"].between(low, high) for band, (low, high) in PAST_BANDS.items()},
        "kind of user": {kind: rows["group"] == kind for kind in ("regular", "short")},
        "device": {device: rows["device"] == device for device in rows["device"].value_counts().index},
        "main or other country": {main: at_home, "all other countries": ~at_home},
        "country by name": {country: rows["country"] == country for country in [main, *named]},
    }


fair_rows = fair_alarms(models, scored["normal"])
fair_table = fair_shares(fair_rows, fair_groupings(fair_rows),
                         [f"{rule}_{version}" for rule in FAIR_RULES for version in VERSIONS])
fair_table[["rule", "version"]] = fair_table["alarm"].str.split("_", expand=True)
print(f"{len(fair_rows):,} normal logins of {fair_rows['user'].nunique():,} users, {WHERE}")


# %% [markdown]
# ## Share of normal logins that raise a false alarm
# Each cell is the share, with its 95% interval in brackets. "Too few to say" means fewer than 100 logins. The first table uses
# the common line and the second the two alarm lines.


# %%
def fair_cell(line):
    if np.isnan(line["share"]):
        return "too few to say"
    return f"{line['share']:.1%} ({line['low']:.1%} to {line['high']:.1%})"


def fair_wide(table, rule):
    """One row per group: the counts, then versions A, B and C."""
    chosen = table[table["rule"] == rule]
    chosen = chosen.assign(text=chosen.apply(fair_cell, axis=1))
    index = ["grouping", "group", "logins", "users"]
    order = pd.MultiIndex.from_frame(chosen[index].drop_duplicates())
    wide = chosen.pivot(index=index, columns="version", values="text").reindex(order)
    return wide.rename(columns=lambda version: MODEL_NAMES[version]).rename_axis(columns=None)


for fair_rule in FAIR_RULES:
    print(FAIR_RULES[fair_rule])
    save_table(fair_wide(fair_table, fair_rule), f"10_false_alarms_{fair_rule}_{PERIOD}")

# %% [markdown]
# ## Worst against best
# For each grouping: how many times more often the worst-treated group is asked than the best-treated one. Only groups with 100
# logins or more take part. 1.0 would mean equal treatment. Picking the highest and the lowest of several groups makes the gap
# look somewhat larger than it is, most of all where there are many groups, so the intervals above should be read with it.


# %%
def fair_gaps(table):
    gaps = table.groupby(["rule", "grouping", "version"], sort=False)[["group", "share"]].apply(fair_worst_over_best)
    gaps = gaps.unstack("version").rename(index=FAIR_RULES, level="rule")
    return gaps.rename(columns=lambda version: MODEL_NAMES[version]).rename_axis(columns=None)


save_table(fair_gaps(fair_table), f"10_worst_against_best_{PERIOD}")

# %% [markdown]
# ## The chart
# The two alarm lines, as a real service would use them. A dot is the share of normal logins that raise a false alarm, the bar its
# 95% interval, and the dotted line the 5% the lines aimed for. Groups with too few logins are left out.


# %%
def fair_panel(axis, shares, title):
    groups = list(shares.dropna(subset="share")["group"].unique())
    for offset, version in zip((-0.22, 0, 0.22), VERSIONS):
        points = shares[shares["version"] == version].set_index("group").loc[groups]
        spread = np.clip([points["share"] - points["low"], points["high"] - points["share"]], 0, None)
        axis.errorbar(np.arange(len(groups)) + offset, points["share"], yerr=spread, fmt="o", markersize=4, capsize=2,
                      label=MODEL_NAMES[version])
    counts = shares.drop_duplicates("group").set_index("group")["logins"]
    axis.axhline(SETTINGS["false_alarms"], color="black", linestyle=":", linewidth=1)
    axis.set_xticks(range(len(groups)), [f"{group}\n{counts[group]:,}" for group in groups], fontsize=8)
    axis.set(title=title, ylim=(0, None))


fair_figure, fair_axes = plt.subplots(2, 2, figsize=(12, 7.5))
for fair_axis, fair_grouping in zip(fair_axes.flat, ["earlier logins", "kind of user", "device", "country by name"]):
    fair_panel(fair_axis, fair_table[(fair_table["rule"] == "two") & (fair_table["grouping"] == fair_grouping)], fair_grouping)
for fair_axis in fair_axes[:, 0]:
    fair_axis.set_ylabel("normal logins raising a false alarm")
for fair_axis in fair_axes.flat:
    fair_axis.yaxis.set_major_formatter(lambda value, _: f"{value * 100:g}%")
fair_figure.suptitle(f"False alarms by group, two alarm lines ({WHERE}). Under each group: logins in the sample")
fair_figure.legend(*fair_axes[0, 0].get_legend_handles_labels(), ncols=3, loc="upper center", bbox_to_anchor=(0.5, 0))
fair_figure.tight_layout()
save_chart(fair_figure, f"10_false_alarms_{PERIOD}")

# %% [markdown]
# **What the test months showed**, in this one training of each model:
#
# * **Country.** Logins from outside the main country raised a false alarm more often than logins from it, in all three versions
#   and under both ways of drawing the line. The gap was smallest in version C, but it did not go away.
# * **Device.** Tablet logins raised one more often than desktop logins, again in all six cases.
# * **History.** No version treated all lengths of past alike, and which length was asked most differed between the versions.
#   With the two lines, version B asked first logins far more often than the others did.
# * **Single countries.** The very large worst-against-best figures by name come from dividing by a share close to zero in a
#   small group. They should not be quoted as sizes.
