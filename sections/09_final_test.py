# %% [markdown]
# # 9. The final test: December and January
# These two months were not used for any choice. All settings and the rule for winning were written in `docs/decisions.md` and saved in git
# **before** this file was opened. Two earlier runs stopped with a code error before they showed any result. The repairs changed no setting and
# are written there too. The results below come from the first run that finished.
#
# * There are **no marked thefts** in these months. So this test only shows the false alarms on real honest logins, and the catches of
#   **simulated** thieves.
# * Two kinds are **hidden**: home network, and slow and patient. No model was trained on them and no choice was made with them.
# * Version 2 of this project opened these months once before, with other simulated thieves.
#
# The same recipe as in the practice months: learn until 24 October, draw the line in November, test from 1 December.

# %%
OPENED.append("final_test")


def prepare(data):
    """Adds the clues of all logins to the loaded tables."""
    data["clues"], data["old_clues"] = clues_for(data["logins"], data), old_clues_for(data["logins"], data)
    data["logins"]["earlier_logins"] = data["clues"]["earlier_logins"]
    return data


final_data = prepare(load("until_november", "final_test"))
final_counts = test_period(final_data, "2020-12-01", "2021-02-01", [*TRAINING_KINDS, *HIDDEN_KINDS], SEEDS)
save(show(final_counts, ["method"]).loc[ORDER], "09_final")
every_run = final_counts.groupby(["seed", "method", "kind"])[["sum", "size"]].sum()
every_run.rename(columns={"sum": "with an alarm", "size": "logins"}).to_csv(OUTPUTS / "09_every_run.csv")

# %% [markdown]
# *December and January, limit 1%, three seeds. "honest" is what was really stopped. A slow thief counts as caught at his first login, or at any of
# his logins.*
#
# ## Was the rule for winning met?

# %%
SLOW, HOME_NETWORK = "slow and patient (simulated), any login", "home network (simulated)"
shares = final_counts.groupby(["method", "seed", "kind"])[["sum", "size"]].sum().eval("sum / size").unstack("kind")
hidden_average = shares[[SLOW, HOME_NETWORK]].mean(axis=1).unstack("seed")
best_rival = hidden_average.loc[[name for name in ORDER if name.startswith("v2")]].mean(axis=1).idxmax()
ours, theirs = shares.loc["version 3"], shares.loc[best_rival]
practice_ours, practice_theirs = by_theft["version 3"].sum(), by_theft[RIVAL].sum()
rule = {
    "1. at most 1.05% of all honest logins stopped, with every seed": (f"{ours['honest'].max():.2%}", ours["honest"].max() <= 0.0105),
    "2. at least as many marked thefts as version 2's best (practice months)": (
        f"{practice_ours} against {practice_theirs}", practice_ours >= practice_theirs),
    "3. hidden kinds: average at least 5 points above version 2's best, with every seed": (
        f"{(hidden_average.loc['version 3'] - hidden_average.loc[best_rival]).min():+.1%} against {best_rival}",
        (hidden_average.loc["version 3"] >= hidden_average.loc[best_rival] + 0.05).all()),
    "4. neither hidden kind worse than there, on average": (
        ", ".join(f"{ours[kind].mean():.1%} against {theirs[kind].mean():.1%}" for kind in (SLOW, HOME_NETWORK)),
        all(ours[kind].mean() >= theirs[kind].mean() for kind in (SLOW, HOME_NETWORK)))}
save(pd.DataFrame.from_dict({name: {"result": result, "met": "yes" if met else "NO"} for name, (result, met) in rule.items()}, orient="index"),
     "09_rule")

# %% [markdown]
# *The rule was fixed before the file was opened.*
#
# ## Who is caught, and who pays?

# %%
save(show(final_counts[final_counts["method"].isin(["version 3", best_rival])], ["method", "experience"]), "09_experience")


def false_alarms_by(counts, column, smallest=300):
    """Honest logins stopped by version 3, by country or device. Groups with few logins are joined."""
    honest = counts[(counts["kind"] == "honest") & (counts["method"] == "version 3")]
    size = honest[honest["seed"] == SEEDS[0]].groupby(column)["size"].sum()
    group = honest[column].where(honest[column].isin(size.index[size >= smallest]), "all others")
    table = honest.assign(group=group).groupby(["group", "seed"])[["sum", "size"]].sum().groupby("group").mean()
    return pd.DataFrame({"honest logins": table["size"].astype(int), "stopped": (table["sum"] / table["size"]).map("{:.2%}".format)}
                        ).sort_values("honest logins", ascending=False).rename_axis(column)


by_country = false_alarms_by(final_counts, "country")
save(by_country, "09_country")
save(false_alarms_by(final_counts, "device"), "09_device")

# %% [markdown]
# *Honest logins of December and January from the file, average of three seeds.*

# %%
figure, axis = plt.subplots(figsize=(8, 3.2))
axis.bar(by_country.index, by_country["stopped"].str.rstrip("%").astype(float))
axis.axhline(100 * LIMIT, color="grey", linestyle=":")
axis.set(ylabel="honest logins stopped (%)", title="Who pays? False alarms by country, December and January")
save(figure, "09_country")

# %% [markdown]
# *"All others" are all countries with fewer than 300 honest logins. The dotted line is the limit of 1%. Country names in this data are random labels.*

# %%
caught = final_counts[(final_counts["method"] == "version 3") & ~final_counts["kind"].isin(["marked thefts"])]
kinds = [kind for kind in caught["kind"].unique() if kind != "honest" and "first login" not in kind]
bars = pd.DataFrame({name: shares.loc[name, kinds].mean() for name in ("version 3", "only risky network", RIVAL)})
figure, axis = plt.subplots(figsize=(11, 3.8))
bars.rename(index=lambda kind: kind.replace(" (simulated)", "\n(simulated)").replace(", ", "\n")).plot.bar(ax=axis, rot=0, width=0.8)
axis.set(ylabel="share caught", ylim=(0, 1), title="Simulated thieves caught, December and January, limit 1% false alarms")
axis.legend(fontsize=8, ncols=3)
for group in axis.containers:
    axis.bar_label(group, fmt="{:.0%}", fontsize=8)
save(figure, "09_final")

# %% [markdown]
# *Average of three seeds. The two kinds on the right were hidden from all training. The slow thief counts as caught at any of his logins.*
#
# ## How much is luck, and what does it cost?
# We draw the people of the test again 500 times, some twice and some not at all, and look how much the share of false alarms moves.

# %%
final_logins = final_data["logins"]
in_final = final_logins["time"].between("2020-12-01", "2021-02-01", inclusive="left")
final_honest = final_logins[in_final & final_logins["honest"] & (final_logins["group"] == "drawn")]
final_clues = final_data["clues"].loc[final_honest.index]
final_system = train_system(final_data, "2020-12-01", SEEDS[0])


def share_and_luck(alarm, people):
    """The share of logins with an alarm, and the 95% range of that share when the people are drawn again 500 times."""
    per_person = alarm.groupby(people).agg(["sum", "size"]).to_numpy()
    rng = np.random.default_rng(SEED)
    drawn = [per_person[rng.integers(len(per_person), size=len(per_person))].sum(axis=0) for _ in range(500)]
    low, high = np.quantile([alarms / size for alarms, size in drawn], [0.025, 0.975])
    return f"{alarm.mean():.2%}, by luck of the people drawn {low:.2%} to {high:.2%}"


print("honest logins stopped:", share_and_luck(judge(final_system, final_clues, final_data)["alarm"], final_honest["user"]))

# %%
import pickle

ten_thousand = final_honest.head(10_000)
cost = {
    "training, with simulated thieves and line (seconds)": middle_time(lambda: train_system(final_data, "2020-12-01", SEEDS[0])),
    "10,000 logins from row to decision (seconds)": middle_time(lambda: judge(final_system, clues_for(ten_thousand, final_data), final_data)),
    "regression model (kilobytes)": len(pickle.dumps(final_system["model"])) / 1e3,
    "sample files, all periods (megabytes)": sum(path.stat().st_size for path in Path("sample").glob("*.gz")) / 1e6}
save(pd.Series(cost, name="measured").round(1).to_frame(), "09_cost")

# %% [markdown]
# *Measured on one processor core, without a graphics card. Times differ a little with every run.*

# %%
sizes = final_counts[final_counts["seed"] == SEEDS[0]].groupby(["method", "kind"])["size"].sum().unstack("kind")
assert (sizes["honest"] == len(final_honest)).all() and (sizes[f"{TRAINING_KINDS[0]} (simulated)"] == 3_000).all()  # the parts add up
assert not (final_logins["theft"] & in_final).any()
