# %% [markdown]
# # 10. For whom does it work, and who gets annoyed?
# All tables use the alarm line of the main people at 1% false alarms, as one service would, and the average of the five repeats. Groups
# with fewer than 100 logins get no percentage.
#
# ## People with a short history
# The newer people were drawn at random from everybody who is not a main person. A copycat needs habits to copy, so with no
# earlier login only the easy thief exists.

# %%
BANDS = {"0": (0, 0), "1 to 4": (1, 4), "5 to 9": (5, 9), "10 or more": (10, np.inf)}
SMALLEST = 100
COMPARED = [RIVAL, "logistic regression", "decision tree"]


def share_above_line(period, clues):
    """Share of these logins that raise an alarm at the 1% line of the main people, for each method. Average of the repeats."""
    if len(clues) < SMALLEST:
        return dict.fromkeys(COMPARED, np.nan)
    per_repeat = [
        {
            m: catch_rate(exam_scores[period, seed]["honest"][m], trained[seed][m](clues), 0.01)
            for m in COMPARED
        }
        for seed in SEEDS
    ]
    return pd.DataFrame(per_repeat).mean().to_dict()


def by_history(period):
    newer, table = judged_logins(period, OPEN_EXAM, "newer"), {}
    for band, (low, high) in BANDS.items():
        honest = newer[newer["earlier_logins"].between(low, high)]
        table[band, "honest: false alarms"] = {
            "logins": len(honest), **share_above_line(period, clues_of_logins.loc[honest.index])
        }
        for kind in KINDS if low else ["easy"]:
            thieves = make_thieves(kind, honest, 5_000, SEED)
            table[band, f"{kind} (simulated): caught"] = {
                "logins": len(thieves), **share_above_line(period, build_clues(thieves, history, everyone))
            }
    assert sum(row["logins"] for (_, name), row in table.items() if name.startswith("honest")) == len(newer)
    return pd.DataFrame(table).T.astype({"logins": int}).rename_axis(["earlier logins", "newer people"])


for period in PERIODS:
    print(LABELS[period])
    save(by_history(period).round(3), f"10_history_{period}")

# %% [markdown]
# *First the practice months, then the exam. The fewer earlier logins, the more false alarms. At the very first login every value is new,
# so many honest people look like thieves.*
#
# ## Who is asked for more proof too often?
# The honest logins of the main people, split by device type, by country and by whether the person is in a country that is new for them. Fair would
# be about 1% everywhere. **Age, gender and disability are not in the data, so nothing can be said about them.**


# %%
def false_alarms_by_group(period):
    honest = judged_logins(period, OPEN_EXAM)
    clues = clues_of_logins.loc[honest.index]
    large = honest["country"].value_counts().loc[lambda sizes: sizes >= SMALLEST].index
    splits = {
        "device type": honest["device"],
        "country": honest["country"].where(honest["country"].isin(large), "all others"),
        "in a new country": clues["new_country"].map({0.0: "no", 1.0: "yes"}),
    }
    table = {}
    for split, group_of in splits.items():
        for group in group_of.value_counts().index:
            rows = group_of == group
            table[split, group] = {
                "logins": rows.sum(),
                "people": honest.loc[rows, "user"].nunique(),
                **share_above_line(period, clues[rows]),
            }
    table = pd.DataFrame(table).T.astype({"logins": int, "people": int}).rename_axis(["split", "group"])
    assert (table.groupby("split")["logins"].sum() == len(honest)).all()
    return table


for period in PERIODS:
    groups = false_alarms_by_group(period)
    print(LABELS[period])
    save(groups.round(4), f"10_false_alarms_{period}")
    shown_groups = groups.dropna()
    figure, axis = plt.subplots(figsize=(8, 0.42 * len(shown_groups) + 1.5))
    bars = axis.barh(
        [f"{split}: {group}" for split, group in shown_groups.index],
        shown_groups["logistic regression"] * 100,
        color="#4f81bd",
    )
    axis.axvline(1, color="black", linestyle=":", linewidth=1)
    axis.bar_label(bars, fmt="%.1f", padding=3, fontsize=8)
    axis.invert_yaxis()
    axis.set(
        xlabel="honest logins that raise an alarm (%). Dotted: 1%",
        title=f"False alarms of logistic regression\n({LABELS[period]})",
    )
    save(figure, f"10_false_alarms_{period}")


# %% [markdown]
# *First the practice months, then the exam. Every method raises far more false alarms in the small countries grouped as "all others" than in
# Norway. An empty cell means fewer than 100 logins.*
