# %% [markdown]
# # 11. The marked thefts
# The data marks 34 successful logins of September to November as thefts. I did not make these, but version 1 of this project already saw its results on them, so
# this is **not a fresh test**. They were not used for training or for any choice. There are few of them, so the table counts them
# and never mixes them with simulated thieves. The exam months hold no marked theft.

# %%
thefts = logins[logins["theft"] & (logins["period"] == "practice")]
earlier = thefts["earlier_logins"]
parts = {
    "all": earlier >= 0,
    "10 or more earlier logins": earlier >= HISTORY,
    "1 to 9": earlier.between(1, 9),
    "none": earlier == 0,
}
counted = {}
for allowance in ALLOWANCES:
    for method in METHODS:
        alarms = {
            seed: trained[seed][method](clues_of_logins.loc[thefts.index]) > alarm_line(
                exam_scores["practice", seed]["honest"][method], allowance
            )
            for seed in SEEDS
        }
        row = counted[f"{allowance:.0%}", method] = {}
        for name, part in parts.items():
            caught = [int(alarm[part.to_numpy()].sum()) for alarm in alarms.values()]
            row[name] = f"{' to '.join(map(str, sorted({min(caught), max(caught)})))} of {part.sum()}"
save(pd.DataFrame(counted).T.rename_axis(["false alarms", "marked thefts caught"]), "11_real_thefts")

# %% [markdown]
# *Already seen in version 1. Where two numbers are given, they are the lowest and the highest count of the five repeats. The line gives 1% false
# alarms for the main people. 29 of the 34 victims have a shorter history, where the same line gives more false alarms (section 10).*
