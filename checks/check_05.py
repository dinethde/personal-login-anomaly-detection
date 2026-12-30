"""Check of stage 5: the totals, and one group of each kind counted again without the scoring functions."""
import pandas as pd

counts = pd.read_csv("outputs/05_counts.csv")
total = pd.read_csv("outputs/01_counts.csv").iloc[2]
tries = pd.read_pickle("data/tries.pkl")
early = tries[tries["time"] < "2020-09-01"]
print("stage 1 says: thefts", total["thefts"], "honest", total["honest"])
failed_thefts = int((early["theft"] & ~early["successful"]).sum())
nobody = int((early["successful"] & (early["user"] == -4324475583306591935)).sum())
for name, part in counts.groupby("groups of"):
    assert part["theft"].sum() == total["thefts"] - failed_thefts and part["honest"].sum() == total["honest"] - nobody, name
print(f"all totals agree, after {failed_thefts} theft mark on a failed login and {nobody} logins with the unknown name")

logins = pd.read_pickle("data/logins.pkl")
groups = pd.read_pickle("data/groups.pkl")
chosen = pd.read_csv("outputs/05_chosen_groups.csv")
for name, who in (("logins 100", None), ("people 100", "person"), ("networks 100", "network")):
    listed = chosen[chosen["groups of"] == name]
    group = int(listed.iloc[0]["group"] if len(listed) else counts[counts["groups of"] == name].iloc[1]["group"])
    label, thefts, honest = groups[name], 0, 0
    if who is None:
        rows = [label.index[label == group]]
    else:
        rows = []
        for month, members in label[label == group].groupby(level=0):
            now = logins[(logins["time"] >= month) & (logins["time"] < month + pd.offsets.MonthBegin(1))]
            rows.append(now.index[now[who].isin(members.index.get_level_values(1))])
    for index in rows:
        marks = tries.loc[index]
        thefts += int(marks["theft"].sum())
        honest += int((~marks["theft"] & ~marks["attack_ip"]).sum())
    saved = counts[(counts["groups of"] == name) & (counts["group"] == group)].iloc[0]
    print(name, "group", group, "thefts", thefts, saved["theft"], "honest", honest, saved["honest"])
    assert (thefts, honest) == (saved["theft"], saved["honest"])
print("the recounted groups agree")
