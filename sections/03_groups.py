# %% [markdown]
# # 3. Similar users
#
# A user with three earlier logins has hardly any habits of their own yet. Perhaps users who behave alike can help: a country that
# is new for this user may be common among similar users. K-means finds such **peer groups** from a short profile of each user:
#
# * the share of logins made on a mobile (a number, because k-means cannot measure the distance between device words),
# * how many different countries, networks and systems were seen,
# * logins per week.
#
# The counts go through a logarithm, so that one very busy user does not stretch the whole picture. A profile only ever holds
# logins from **before** the moment it describes.

# %%
from sklearn.cluster import KMeans
from sklearn.metrics import calinski_harabasz_score, silhouette_score

WEEK_IN_DAYS = 7


def profile_of(events, past):
    """Each user's profile just before each event, made from the logins in `past`. All zero when there is no past."""
    past = past.sort_values("time", kind="stable")
    total = count_before(events, past)
    profile = pd.DataFrame(index=events.index)
    profile["mobile_share"] = count_before(events, past[past["device"] == "mobile"]) / np.maximum(total, 1)
    for column, name in (("country", "countries"), ("network", "networks"), ("system", "systems")):
        first_uses = past.drop_duplicates(["user", column])  # so many different values = so many first uses
        profile[name] = np.log(np.maximum(count_before(events, first_uses), 1))
    first_seen = events["user"].map(past.groupby("user")["time"].min())
    days = (events["time"] - first_seen).dt.total_seconds().to_numpy() / 86_400
    weeks = np.fmax(days / WEEK_IN_DAYS, 1)  # under one week counts as one week
    profile["per_week"] = np.log1p(total / weeks)
    return profile


# %% [markdown]
# ## Choosing the number of groups
# K-means learns from the profiles as they stand at the end of the training months, of the random users I train on who have two or
# more logins. For every k from 2 to 10 I take two scores, and higher is better for both. **Calinski-Harabasz** asks how far apart
# the groups are compared with how spread out each one is; it decides. The **silhouette** asks whether each user is closer to their
# own group than to the next one; it is the second opinion, taken on 10,000 users because it is slow.

# %%
fit_users = logins.loc[logins["part"] == "fit", "user"].unique()
at_train_end = pd.DataFrame({"user": fit_users, "time": pd.Timestamp(SETTINGS["train_end"])})
enough = count_before(at_train_end, past_logins_all) >= 2
group_profiles = profile_of(at_train_end[enough], past_logins_all)

PROFILE_MIDDLE, PROFILE_SPREAD = group_profiles.mean(), group_profiles.std()


def scaled(profile):
    """The same ruler for every part of the profile."""
    return ((profile - PROFILE_MIDDLE) / PROFILE_SPREAD).to_numpy()


points = scaled(group_profiles)
fits, scores = {}, {}
for k in SETTINGS["group_choices"]:
    fits[k] = KMeans(n_clusters=k, n_init=10, random_state=SETTINGS["seed"]).fit(points)  # 10 starts, best one kept
    scores[k] = {
        "calinski_harabasz": calinski_harabasz_score(points, fits[k].labels_),
        "silhouette": silhouette_score(points, fits[k].labels_, sample_size=min(10_000, len(points)),
                                       random_state=SETTINGS["seed"]),
    }
scores = pd.DataFrame(scores).T.rename_axis("k")
CHOSEN_K = int(scores["calinski_harabasz"].idxmax())
save_table(scores.round(3), "03_k_scores")

figure, axes = plt.subplots(1, 2, figsize=(10, 3.5))
for axis, column, title in zip(axes, scores.columns, ["Calinski-Harabasz (decides)", "Silhouette (check)"]):
    axis.plot(scores.index, scores[column], marker="o")
    axis.axvline(CHOSEN_K, color="grey", linestyle="--")
    axis.set(title=title, xlabel="number of groups k", ylabel="score, higher is better")
figure.tight_layout()
save_chart(figure, "03_choosing_k")
print(f"k chosen by Calinski-Harabasz: {CHOSEN_K}; silhouette is highest at k = {int(scores['silhouette'].idxmax())}")

# %% [markdown]
# ## Looking up a login's group
# The group of a login is the nearest middle to the user's profile **at that moment**. A user with no past gets no group (-1).

# %%
# Number the groups from largest to smallest, so that the numbers do not depend on where k-means happened to start
by_size = np.argsort(-np.bincount(fits[CHOSEN_K].labels_), kind="stable")
MIDDLES = fits[CHOSEN_K].cluster_centers_[by_size]


def nearest_middle(profile):
    distances = ((scaled(profile)[:, None, :] - MIDDLES[None, :, :]) ** 2).sum(axis=2)
    return distances.argmin(axis=1)


def group_from(events, past):
    return np.where(count_before(events, past) > 0, nearest_middle(profile_of(events, past)), -1)


def group_of(events):
    """Peer group of each login, from the user's earlier logins only. -1 with no past."""
    return group_from(events, past_logins_all)


# %% [markdown]
# **What the groups look like.** One row per group, from the profiles that k-means learnt from, back in ordinary numbers.

# %%
def describe_groups(users):
    """One row of ordinary numbers for each group of the training profiles."""
    members = group_profiles.copy()
    members[["countries", "networks", "systems"]] = np.exp(members[["countries", "networks", "systems"]])
    members["per_week"] = np.expm1(members["per_week"])
    by_group = members.groupby(users)
    table = by_group.agg(users=("per_week", "size"), share_on_mobile=("mobile_share", "mean"),
                         countries=("countries", "mean"), networks=("networks", "mean"), systems=("systems", "mean"),
                         logins_per_week=("per_week", "median"))
    table.insert(1, "share_of_users", table["users"] / len(members))
    return table.rename_axis("group").round(2)


GROUP_TABLE = describe_groups(nearest_middle(group_profiles))
save_table(GROUP_TABLE, "03_groups")

# %% [markdown]
# **In plain words**, read from the table of the full run. Groups are numbered from largest to smallest.
#
# | Group | Who they are | What the table shows |
# |---|---|---|
# | 0 | Several networks and systems | Over 2 of each on average, in one country |
# | 1 | One network, several systems | 1 network, over 2 systems |
# | 2 | Phone, one network | 99% mobile, 1 network |
# | 3 | Phone, several networks | 95% mobile, over 2 networks |
# | 4 | Computer only | 1% mobile, 1 system |
# | 5 | More than one country | About 2 countries; all other groups have about 1 |
# | 6 | Frequent users | About 2 logins a week; all other groups have about 0.3 |
#
# **How sure is k = 7? Not very.** Calinski-Harabasz picks 7, but 6 is only 11 points behind (8,361 against 8,372) and every k
# from 5 to 10 is close. The silhouette disagrees: it is clearly highest at k = 2. So the scores give no clear winner. I keep the
# rule I fixed beforehand, and treat the groups as a rough summary, not as natural kinds of user.

# %% [markdown]
# ## Checks on the groups
# The group against a slow recount, no group only with no past, and proof that the future cannot change a group.

# %%
training_groups = group_of(training)
assert ((training_groups == -1) == (clues_training["past_logins"] == 0)).all()  # no group only with no past


def slow_group(login):
    """Profile and nearest middle for one login, written out the long way."""
    earlier = logins[(logins["user"] == login["user"]) & (logins["time"] < login["time"])]
    if len(earlier) == 0:
        return -1
    weeks = max((login["time"] - earlier["time"].min()).total_seconds() / 86_400 / WEEK_IN_DAYS, 1)
    profile = pd.DataFrame([{
        "mobile_share": (earlier["device"] == "mobile").mean(),
        **{name: np.log(earlier[column].nunique())
           for column, name in (("country", "countries"), ("network", "networks"), ("system", "systems"))},
        "per_week": np.log1p(len(earlier) / weeks),
    }])
    return int(nearest_middle(profile)[0])


for position in np.random.default_rng(SETTINGS["seed"]).choice(len(training), 100, replace=False):
    assert slow_group(training.iloc[position]) == training_groups[position], training.index[position]

# Give one login in the middle of each long history, and everything after it, made-up values: earlier groups must not move
long_past = training[training.groupby("user")["time"].transform("size") >= 10]
cut = long_past.groupby("user")["time"].transform("median")
later = past_logins_all["time"] >= past_logins_all["user"].map(long_past.assign(cut=cut).groupby("user")["cut"].first())
changed_past = past_logins_all.astype({column: str for column in VALUES})
for column in ("country", "network", "system"):
    changed_past.loc[later, column] = "made-up " + changed_past.index[later].astype(str)  # all different
changed_past.loc[later, "device"] = "mobile"
before_cut = long_past[long_past["time"] <= cut]
assert later.any() and len(before_cut) > 0
assert (group_from(before_cut, changed_past) == group_of(before_cut)).all()
assert (group_from(long_past, changed_past) != group_of(long_past)).any()  # the change is big enough to be noticed
print(f"groups match a slow recount; {len(before_cut):,} earlier logins keep their group when later ones change")


# %% [markdown]
# ## The group clue
# The same ratio as the personal one, with the logins of the group in place of the logins of the user, added up over the five
# values:
#
# $$g = \frac{c_{group} + m \cdot P}{N_{group} + m} \qquad\qquad \text{group ratio} = \sum_{5\ values} \ln\frac{P}{g}$$
#
# **Below 0:** usual among similar users. **Above 0:** less usual there than for everyone. With no past it is exactly 0.
#
# Each group's counts come from the normal training logins I train on, each filed under the group it had **at that moment**. Like the
# shares for everyone, this is a fixed reference table from the training months.
#
# **The user's own logins are taken out of the count.** Otherwise a login I train on would be compared with a table that already
# holds it, and nothing would ever be new to its group. The clue asks what *other* users like this one do.

# %%
fit_logins = logins[logins["part"] == "fit"]
fit_groups = group_of(fit_logins)
with_group = fit_logins[fit_groups >= 0].assign(peer_group=fit_groups[fit_groups >= 0])
GROUP_SIZES = np.bincount(with_group["peer_group"], minlength=CHOSEN_K)
GROUP_COUNTS = {column: with_group.groupby(["peer_group", column]).size() for column in VALUES}
OWN_SIZES = with_group.groupby(["user", "peer_group"]).size()
OWN_COUNTS = {column: with_group.groupby(["user", "peer_group", column]).size() for column in VALUES}
GROUP_CLUES = ["group_ratio"]


def look_up(counts, *keys):
    """The count stored for each combination of keys, 0 where there is none."""
    return counts.reindex(pd.MultiIndex.from_arrays(keys), fill_value=0).to_numpy()


def group_ratio(events, m):
    groups = group_of(events)
    size = np.where(groups >= 0, GROUP_SIZES[groups], 0) - look_up(OWN_SIZES, events["user"], groups)
    total = np.zeros(len(events))
    for column in VALUES:
        count = look_up(GROUP_COUNTS[column], groups, events[column])
        count = count - look_up(OWN_COUNTS[column], events["user"], groups, events[column])
        total += blend_ratio(share_for_everyone(events, column), count, size, m)
    return np.where(groups >= 0, total, 0.0)


def all_clues(events, m=None):
    """The clues of section 2 plus the group clue."""
    m = SETTINGS["m"] if m is None else m
    clues = build_clues(events, m)
    clues["group_ratio"] = group_ratio(events, m)
    return clues


# %% [markdown]
# ## Checks on the group clue

# %%
training_clues = all_clues(training)
assert training_clues.index.equals(training.index)
assert np.isfinite(training_clues.to_numpy()).all()
assert (training_clues.loc[training_groups == -1, "group_ratio"] == 0).all()


def slow_group_ratio(login, group, m):
    if group < 0:
        return 0.0
    members = with_group[(with_group["peer_group"] == group) & (with_group["user"] != login["user"])]  # the others
    total = 0.0
    for column in VALUES:
        share = share_for_everyone(login.to_frame().T, column)[0]
        total += np.log(share / (((members[column] == login[column]).sum() + m * share) / (len(members) + m)))
    return total


for position in np.random.default_rng(SETTINGS["seed"]).choice(len(training), 100, replace=False):
    slow = slow_group_ratio(training.iloc[position], training_groups[position], SETTINGS["m"])
    assert np.isclose(slow, training_clues["group_ratio"].iloc[position]), training.index[position]
print("the group clue of 100 random logins matches a slow recount")
