# %% [markdown]
# # 11. Why did knowing the user not help more?
#
# **This check was made after I had seen the test results.** It changes no setting and no result. It looks inside the finished
# models to explain them.
#
# My guess was that the network has learned to copy a warning sign as easily as a normal value. A clue that is copied well adds
# almost nothing to the score, however unusual it is. If that is so, a "new network" flag should come out nearly as it went in.

# %%
CLUE_KINDS = {
    "network": ["surprise_network", "ratio_network", "new_network"],
    "country": ["surprise_country", "ratio_country", "new_country"],
    "browser, system, device": [f"{kind}_{column}" for kind in ("surprise", "ratio", "new") for column in ("browser", "system", "device")],
    "time of login": ["hour_sin", "hour_cos", "weekday_sin", "weekday_cos"],
    "length of past, burst": ["past_length", "burst"],
    "similar users": GROUP_CLUES,
}
KIND_OF_CLUE = {clue: kind for kind, clues in CLUE_KINDS.items() for clue in clues}
assert sorted(KIND_OF_CLUE) == sorted(VERSIONS["C"])  # every clue has exactly one place


def copied(model, clues):
    """What the network gives back for each clue, on the same scale as `model.scale`."""
    with torch.no_grad():
        return pd.DataFrame(model.network(model.scale(clues)).numpy(), index=clues.index, columns=model.columns)


def score_by_kind(model, clues, line):
    """How much each kind of clue adds to the average score, as a share of the alarm point. The parts add up to the score."""
    parts = model.mistakes(clues).mean() / len(model.columns)
    return parts.groupby(KIND_OF_CLUE).sum() / line


def why_tables():
    parts, copies = {}, []
    for seed in SEEDS:
        seed_models, run = seed_runs[seed]
        normal = run["normal"][run["normal"]["group"] == "regular"]
        for version in VERSIONS:
            model, name = seed_models[version], f"score_{version}"
            line = alarm_point(normal[name], SETTINGS["false_alarms"])
            groups = {"normal, no alarm": normal[normal[name] <= line], "normal, false alarm": normal[normal[name] > line],
                      ATTACK_NAMES["targeted"]: run["targeted"]}
            for group, rows in groups.items():
                parts[MODEL_NAMES[version], group, seed] = score_by_kind(model, rows, line)
            if version != "A":  # A has no personal clues
                new = run["targeted"][run["targeted"]["new_network"] == 1]
                copies.append({"version": MODEL_NAMES[version], "seed": seed, "attacks": len(new),
                               "goes in": model.scale(new)[:, model.columns.index("new_network")].numpy().mean(),
                               "comes out": copied(model, new)["new_network"].mean()})
    parts = pd.DataFrame(parts).T.rename_axis(["version", "logins", "seed"]).groupby(level=[0, 1], sort=False).mean()
    return parts[list(CLUE_KINDS)], pd.DataFrame(copies).set_index(["version", "seed"])


why_parts, why_copies = why_tables()

# The parts must add up to the score itself
toy_line = alarm_point(regular["score_B"], SETTINGS["false_alarms"])
assert np.isclose(score_by_kind(models["B"], scored["targeted"], toy_line).sum(), scored["targeted"]["score_B"].mean() / toy_line)

# %% [markdown]
# ## Is the warning sign copied?
# Simulated targeted attacks from a network the victim never used. The flag is shown on the scale the network sees, where a
# normal login is close to 0. If "comes out" is near "goes in", the network copied the warning sign.

# %%
save_table(why_copies.round(2), f"11_new_network_copied_{PERIOD}")

# %% [markdown]
# ## Which clues make up the score?
# The average score, split by kind of clue and divided by the alarm point, so that 1 is where an alarm starts. Average of the
# five seeds.

# %%
save_table(why_parts.assign(total=why_parts.sum(axis=1)).round(2), f"11_score_by_kind_{PERIOD}")

why_figure, why_axes = plt.subplots(1, 3, figsize=(13, 3.4), sharey=True, sharex=True)
for why_axis, version in zip(why_axes, VERSIONS):
    bars, start = why_parts.loc[MODEL_NAMES[version]].iloc[::-1], 0
    for kind in CLUE_KINDS:
        width = bars[kind].fillna(0)
        why_axis.barh(bars.index, width, left=start, label=kind, edgecolor="white")
        start = start + width
    why_axis.axvline(1, color="black", linestyle=":", linewidth=1)
    why_axis.set(title=MODEL_NAMES[version], xlabel="average score (1 = alarm point)", xlim=(0, 1.05 * why_parts.sum(axis=1).max()))
why_figure.suptitle(f"What the score is made of, regular users, five seeds, {PERIOD} months")
why_figure.legend(*why_axes[0].get_legend_handles_labels(), ncols=6, loc="upper center", bbox_to_anchor=(0.5, 0), fontsize=9)
why_figure.tight_layout()
save_chart(why_figure, f"11_score_by_kind_{PERIOD}")
