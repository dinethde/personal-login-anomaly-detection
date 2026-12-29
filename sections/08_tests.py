# %% [markdown]
# # 8. Correctness tests
#
# The sections above stop the notebook when one of their own checks fails. This section tests the finished parts from the
# outside: give an input, say beforehand what should come out, and compare.
#
# * **Made-up** logins and users are used where the right answer can be worked out by hand. Every test that uses them says so.
#   The "expected" column is my hand calculation or a stated rule, not the output of the function under test.
# * A test that fails, or crashes, is shown as **FAIL** in the table. It does not stop the notebook.
# * No login of the test months is scored here.

# %%
from contextlib import contextmanager

check_rows = []


def run_check(test, proves, expected, check):
    """`check` returns what really happened and True or False. A crash counts as a failed test."""
    try:
        actual, passed = check()
    except Exception as error:  # a crash must end up in the table, not stop the notebook
        actual, passed = f"{type(error).__name__}: {error}", False
    check_rows.append({"test": test, "what it proves": proves, "expected": expected, "actual": actual,
                       "result": "PASS" if passed else "FAIL"})


def close_to(found, by_hand):
    return bool(np.allclose(found, by_hand, atol=0.001))


def columns_of(prefix):
    return [f"{prefix}_{column}" for column in VALUES]


# %% [markdown]
# ## A small made-up world
# To work out clues by hand, the real history and the real shares are swapped for made-up ones, and put back afterwards. There
# are three made-up values: **usual** (half of everyone uses it), **popular** (20%) and **rare** (1%). The group table is made
# up too: every peer group has 8 logins, and 7 of them had the usual value. The user numbers are above those in the sample.

# %%
MADE_UP_SHARES = pd.Series({"usual": 0.5, "popular": 0.2, "rare": 0.01})


def made_up_logins(user, times, value="usual"):
    """MADE-UP logins of one user with the same value in all five columns."""
    rows = pd.DataFrame({"user": user, "time": pd.to_datetime(times, format="ISO8601")})
    for column in VALUES:
        rows[column] = value
    return rows


def days_in_may(how_many):
    return [f"2020-05-{day:02d} 09:00" for day in range(1, how_many + 1)]


@contextmanager
def made_up_world(past):
    """Lets the clue functions see only the MADE-UP past, shares and groups. The real ones come back afterwards."""
    names = ["past_logins_all", "first_login", "SHARES", "GROUP_SIZES", "GROUP_COUNTS"]
    real = {name: globals()[name] for name in names}
    every_group = pd.MultiIndex.from_product([range(CHOSEN_K), ["usual"]])
    globals().update(
        past_logins_all=past,
        first_login=past.groupby("user")["time"].min(),
        SHARES={column: (MADE_UP_SHARES, 0.001) for column in VALUES},
        GROUP_SIZES=np.full(CHOSEN_K, 8),
        GROUP_COUNTS={column: pd.Series(7, index=every_group) for column in VALUES},
    )
    try:
        yield
    finally:
        globals().update(real)


def new_against_usual():
    past = made_up_logins(40001, days_in_may(6))
    events = pd.concat([made_up_logins(40001, ["2020-06-01"], value) for value in ("usual", "rare", "popular")], ignore_index=True)
    with made_up_world(past):
        clues = build_clues(events, m=2)
    ratios, flags = clues[columns_of("ratio")].to_numpy(), clues[columns_of("new")].to_numpy()
    blend = blend_ratio(0.2, 3, 8, 2)
    passed = (close_to(ratios, [[-0.560], [1.386], [1.386]]) and (flags == [[0], [1], [1]]).all() and close_to(blend, -0.531))
    return (f"usual {ratios[0, 0]:.3f}, new rare {ratios[1, 0]:.3f}, new popular {ratios[2, 0]:.3f}, "
            f"new flags {flags[:, 0].astype(int).tolist()}, blend {blend:.3f}"), passed


run_check("1. New value against a usual one (made up)",
          "A value new for the user scores above a usual one, however common it is for others",
          "6 earlier logins, m = 2: usual -0.560, new rare 1.386, new popular 1.386, flags [0, 1, 1]. "
          "Blend of P = 0.2, 3 of 8 logins: ln(0.2 / 0.34) = -0.531",
          new_against_usual)


def user_with_no_past():
    events = made_up_logins(40002, ["2020-06-01"])
    with made_up_world(made_up_logins(40001, days_in_may(6))):  # only somebody else has a past
        clues = all_clues(events).iloc[0]
        group = group_of(events)[0]
    personal = clues[PERSONAL_CLUES + GROUP_CLUES]
    passed = (personal == 0).all() and group == -1 and close_to(clues["surprise_country"], 0.693)
    return f"{(personal != 0).sum()} personal clues not 0, group {group}, surprise {clues['surprise_country']:.3f}", passed


run_check("2. User with no past (made up)", "A first login is not called strange for this user; only the shared clues speak",
          "0 personal clues not 0, group -1, surprise -ln 0.5 = 0.693", user_with_no_past)


def nothing_reaches_back():
    past = made_up_logins(40001, days_in_may(6))
    later = made_up_logins(40001, ["2020-07-01", "2020-07-02"], "rare")
    early, last = made_up_logins(40001, ["2020-05-03 12:00", "2020-06-01"]), made_up_logins(40001, ["2020-08-01"])
    with made_up_world(past):
        early_before, last_before = all_clues(early), all_clues(last)
    with made_up_world(pd.concat([past, later], ignore_index=True)):
        early_after, last_after = all_clues(early), all_clues(last)

    real = logins[logins["part"] != ""].head(500)
    real_before = all_clues(real)
    all_clues(make_attacks("targeted", "train", 7))  # an attack is judged, and must leave no trace
    early_same, real_same = early_before.equals(early_after), real_before.equals(all_clues(real))
    later_seen = not last_before.equals(last_after)  # otherwise the added logins were never looked at
    return (f"earlier clues unchanged: {early_same}; real clues unchanged after attacks: {real_same}; "
            f"a login after them changes: {later_seen}"), early_same and real_same and later_seen


run_check("3. Later logins and attacks (made up, and 500 real)", "Nothing from the future or from an attacker reaches a clue",
          "earlier clues unchanged: True; real clues unchanged after attacks: True; a login after them changes: True",
          nothing_reaches_back)


def same_moment():
    events = made_up_logins(40003, ["2020-06-01 09:00", "2020-06-01 09:00", "2020-06-01 10:00"])
    with made_up_world(events):
        clues = build_clues(events)
    seen, new = clues["past_logins"].tolist(), int(clues[columns_of("new")].to_numpy().sum())
    return f"earlier logins {seen}, new flags {new}", seen == [0, 0, 2] and new == 0


run_check("4. Two logins at the same moment (made up)", "Neither counts the other, because neither is earlier",
          "earlier logins [0, 0, 2], new flags 0", same_moment)


def group_worked_example():
    past = made_up_logins(40001, days_in_may(6))
    events = pd.concat([made_up_logins(40001, ["2020-06-01"], value) for value in ("usual", "popular")], ignore_index=True)
    with made_up_world(past):
        found = all_clues(events, m=2)["group_ratio"].to_numpy()
    return f"usual {found[0]:.3f}, popular {found[1]:.3f}", close_to(found, [-2.350, 8.047])


run_check("5. Group ratio (made up)", "The group clue adds five ratios against the group's table",
          "group of 8 logins: usual 5 x ln(0.5 / 0.8) = -2.350, popular (not in the group) 5 x ln 5 = 8.047",
          group_worked_example)


def freeman_worked_example():
    event = made_up_logins(40004, ["2020-06-01"]).assign(browser="rare")
    with made_up_world(made_up_logins(40004, days_in_may(18))):
        found = freeman_score(event)[0]
    return f"{found:.3f}", close_to(found, -3.961)


run_check("6. Freeman score (made up)", "The baseline follows the formula, including its weak spot with a rare new value",
          "18 earlier logins: 4 x ln(0.5 / 0.9) for the usual values + ln(0.01 / 0.05) for the new rare browser = -3.961",
          freeman_worked_example)

# %% [markdown]
# ## Models, alarm lines and attackers
# These use the trained models and real training logins. The one odd login is made up.


# %%
def familiar_against_odd():
    aside = logins[logins["part"] == "alarm"]
    clues = all_clues(aside)
    # the first login with a long past and nothing new: picked by rule, not by its score
    familiar = aside[(clues["past_logins"] >= SETTINGS["short_past_below"]) & (clues[columns_of("new")] == 0).all(axis=1)].head(1)
    odd = familiar.assign(**{column: "made-up" for column in VALUES})
    pair = all_clues(pd.concat([familiar, odd], ignore_index=True))
    scores = {version: model.score(pair) for version, model in autoencoders.items()}
    text = ", ".join(f"{version}: {low:.2f} and {high:.2f}" for version, (low, high) in scores.items())
    return f"familiar and odd score: {text}", all(low < high for low, high in scores.values())


run_check("7. Familiar login against a made-up odd one", "The autoencoder finds a very strange login more surprising",
          "A, B and C: the odd login (same user and time, all five values never seen) scores higher", familiar_against_odd)


def seed_decides():
    few_rounds = {**SETTINGS["autoencoder"], "max_rounds": 2}
    first, again, other = (train_version("C", few_fit, few_tune, seed, few_rounds).score(few_tune) for seed in (3, 3, 4))
    same, different = np.array_equal(first, again), not np.array_equal(first, other)
    return f"same seed equal: {same}; other seed different: {different}", same and different


run_check("8. Seeds (version C, short training)", "A run can be repeated, and the seed really is used",
          "same seed equal: True; other seed different: True", seed_decides)


def alarm_share():
    aside = logins[logins["part"] == "alarm"]
    clues = all_clues(aside)
    past = clues["past_logins"].to_numpy()
    short = past < SETTINGS["short_past_below"]
    shares = []
    for model in autoencoders.values():
        scores = model.score(clues)
        alarms = raises_alarm(scores, past, alarm_lines(scores, past))
        shares += [alarms[short].mean(), alarms[~short].mean()]
    return f"{min(shares):.1%} to {max(shares):.1%}", all(0.04 <= share <= 0.06 for share in shares)


run_check("9. Alarm lines on their own logins", "Each line costs about 5% false alarms where it was set, for short and long pasts",
          "4% to 6% for A, B and C", alarm_share)


def catch_on_made_up_scores():
    found = catch_rate(np.arange(200), [10, 189, 190, 500])
    return f"{found:.2f}", close_to(found, 0.5)


run_check("10. Catch rate (made-up scores)", "Only attacks above the 5% line count as caught; one on the line does not",
          "normal scores 0 to 199, so the line is 189: of 10, 189, 190 and 500 two are above, 0.50", catch_on_made_up_scores)


def attackers_as_described():
    attacks = {kind: make_attacks(kind, "train", 7) for kind in KINDS}
    failed = attack_pool[attack_pool["period"] == "train"]
    everyone = logins[logins["part"] != ""]

    def share_found(rows, source, columns):
        return rows[columns].merge(source[columns].drop_duplicates(), how="left", indicator=True)["_merge"].eq("both").mean()

    whole_rows = share_found(attacks["naive"], failed, VALUES)
    places = min(share_found(attacks[kind], failed, ["country", "network"]) for kind in ("vpn", "targeted"))
    devices = share_found(attacks["vpn"], everyone, DEVICE_VALUES)
    largest = attacks["naive"]["network"].value_counts(normalize=True).iloc[0]
    regular_logins = ((logins["group"] == "regular") & logins["normal"] & (logins["period"] == "train")).sum()
    per_hundred = [100 * len(rows) / regular_logins for rows in attacks.values()]
    passed = (whole_rows == places == devices == 1 and largest < 0.05 and np.allclose(per_hundred, 1, atol=0.01))
    return (f"naive rows from failed attacks {whole_rows:.0%}; VPN and targeted country and network {places:.0%}; "
            f"VPN devices from real logins {devices:.0%}; largest naive network {largest:.1%}; "
            f"{min(per_hundred):.2f} to {max(per_hundred):.2f} per 100 logins"), passed


run_check("11. Simulated attackers", "The simulated attacks are built from what I say they are built from",
          "100%, 100%, 100%; no network above 5% of naive attacks; 1 attack of each type per 100 normal logins",
          attackers_as_described)

# %% [markdown]
# ## Leakage and awkward input

# %%
def users_kept_apart():
    fit = set(logins.loc[logins["part"] == "fit", "user"])
    aside = set(logins.loc[logins["part"].isin(["tune", "alarm"]), "user"])
    late = ((logins["part"] != "") & (logins["period"] != "train")).sum()
    return f"{len(fit & aside)} users on both sides, {late} later logins in a part", not fit & aside and late == 0


run_check("12. Kept-aside users", "Stopping and alarm lines use users the model did not learn from",
          "0 users on both sides, 0 later logins in a part", users_kept_apart)


def test_months_closed():
    switch = OPEN_TEST
    globals()["OPEN_TEST"] = False  # ask what a run with the test months closed would judge
    try:
        judged = judged_logins()
    finally:
        globals()["OPEN_TEST"] = switch
    opened = (judged["period"] != "train").sum()
    return f"{opened} of {len(judged):,} judged logins after August", len(judged) > 0 and opened == 0


run_check("13. Test months stay closed", "With OPEN_TEST False no test-month login is judged",
          "0 judged logins after August", test_months_closed)


def never_seen_and_missing():
    odd = pd.concat([made_up_logins(40005, ["2020-06-01"], value) for value in ("never-seen", "", None)], ignore_index=True)
    odd.loc[len(odd)] = {**logins.iloc[0][["user", "time"]], **{column: None for column in VALUES}}  # and a user with a past
    clues = all_clues(odd)
    scores = [model.score(clues) for model in [*autoencoders.values(), logistic]] + [freeman_score(odd)]
    finite = np.isfinite(clues.to_numpy()).all() and np.isfinite(scores).all()
    return f"{len(clues)} logins judged, all clues and scores finite: {finite}", len(clues) == 4 and finite


run_check("14. Never-seen and missing values (made up)", "Odd input gives a score, not a crash or an empty number",
          "4 logins judged, all clues and scores finite: True", never_seen_and_missing)


def raw_input_edges():
    row = pd.DataFrame([{"country": "NA", "browser": "Firefox 81.0.1", "system": "iOS 13.4", "device": "",
                         "successful": 1, "attack_ip": 0, "takeover": 0}])
    tidy = clean(row).iloc[0][["country", "browser", "system", "device"]].tolist()
    moments = pd.Series(pd.to_datetime(["2020-08-31 23:59:59.999", "2020-09-01", "2020-09-07 23:59:59.999", "2020-09-08"], format="ISO8601"))
    periods = period_of(moments).tolist()
    passed = tidy == ["NA", "Firefox", "iOS", "unknown"] and periods == ["train", "gap", "gap", "test"]
    return f"{tidy}, {periods}", passed


run_check("15. Raw input at its edges (made up)", "Namibia is not read as empty, versions go, and the split cuts at midnight",
          "['NA', 'Firefox', 'iOS', 'unknown'], ['train', 'gap', 'gap', 'test']", raw_input_edges)


def order_does_not_matter():
    batch = logins[logins["part"] != ""].head(200)
    together = all_clues(batch)
    shuffled = all_clues(batch.sample(frac=1, random_state=SETTINGS["seed"])).loc[batch.index]
    alone = pd.concat([all_clues(batch.iloc[[position]]) for position in range(20)])
    mixed, single = np.allclose(together, shuffled), np.allclose(together.head(20), alone)
    return f"shuffled rows equal: {mixed}; one at a time equal: {single}", mixed and single


run_check("16. Row order and batch size (200 real logins)", "A login gets the same clues in any order, and judged on its own",
          "shuffled rows equal: True; one at a time equal: True", order_does_not_matter)

# %% [markdown]
# ## The result of the tests
# One row per test: what was expected, what happened, and PASS or FAIL.

# %%
check_table = pd.DataFrame(check_rows).set_index("test")
with pd.option_context("display.max_colwidth", None):  # the notebook must not cut the text off
    save_table(check_table, "08_tests")
print(f"{(check_table['result'] == 'PASS').sum()} of {len(check_table)} tests passed")
for failed_test in check_table.index[check_table["result"] == "FAIL"]:
    print("FAILED:", failed_test)
