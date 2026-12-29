# %% [markdown]
# # 8. Tests with known answers
# Most tests use a tiny made-up example, and a few use the sample. For the made-up ones, the right answer was worked out from the rule, not
# taken from the code. The table shows it beside what the code gives.

# %%
from io import StringIO

tests = []


def check(part, what, expected, actual):
    expected, actual = np.asarray(expected).tolist(), np.asarray(actual).tolist()
    same = np.allclose(expected, actual) if np.asarray(expected).dtype.kind == "f" else expected == actual
    tests.append(
        {
            "part": part,
            "what is tested": what,
            "expected": expected,
            "actual": actual,
            "result": "pass" if same else "FAIL",
        }
    )


# Cleaning
check("cleaning", "a version number is dropped", "Opera Mobile", name_only("Opera Mobile 52.1.2254"))
check("cleaning", "odd versions are dropped", ["VLC", "Android", "Tablet Android Browser"],
      [name_only(text) for text in ("VLC 3.0.0-git", "Android 6.0.1en", "Tablet Android 13_0 Browser")])
check("cleaning", "a digit in the name itself stays", "1Password", name_only("1Password"))
toy_row = {
    "time": pd.Timestamp("2020-03-01"),
    "user": 1,
    "ip": 5,
    "country": "NO",
    "network": 7,
    "browser": "Chrome 80.0",
    "system": "iOS 13.1",
    "device": "",
    "successful": 1,
    "attack_ip": 0,
    "theft": 0,
    "group": "main",
}
toy_rows = pd.DataFrame(
    [toy_row, toy_row, toy_row | {"group": "attack_learn_any"}, toy_row | {"group": "attack_learn_any"}]
)
check("cleaning", "an empty device becomes unknown", "unknown", clean(toy_rows)["device"].iloc[0])
check(
    "cleaning",
    "a repeated attack row goes, a repeated login stays",
    ["main", "main", "attack_learn_any"],
    clean(toy_rows)["group"],
)
check(
    "cleaning",
    "Namibia (NA) is not read as missing",
    ["NA", "NO"],
    pd.read_csv(StringIO("country\nNA\nNO"), keep_default_na=False)["country"],
)
check("cleaning", "cleaning twice changes nothing", True, clean(cleaned).equals(cleaned))

# Split
borders = pd.to_datetime(
    [
        "2020-08-31 23:59:59",
        "2020-09-01 00:00:00",
        "2020-09-08 00:00:00",
        "2020-11-30 23:59:59",
        "2020-12-01 00:00:00",
    ]
)
check("split", "logins on the borders", ["learn", "gap", "practice", "practice", "exam"], period_of(borders))
try:
    judged_logins("exam", exam_open=False)
    answer = "exam logins given"
except PermissionError:
    answer = "refused"
check("split", "exam logins while the exam is closed", "refused", answer)

# History. Person 1: Norway, Norway, then Sweden twice at the same moment. Person 2: Norway
toy = pd.DataFrame(
    {
        "user": [1, 1, 1, 1, 2],
        "country": ["NO", "NO", "SE", "SE", "NO"],
        "honest": [True, True, True, False, True],
        "time": pd.to_datetime(["2020-03-01", "2020-03-02", "2020-03-03", "2020-03-03", "2020-03-02"]),
    }
)
check(
    "history",
    "earlier logins; the same moment does not count",
    [0, 1, 2, 2, 0],
    count_before(toy, toy).astype(int),
)
check(
    "history",
    "earlier logins with the same country",
    [0, 1, 0, 0, 0],
    count_before(toy, toy, "country").astype(int),
)
later = pd.concat([toy, toy.iloc[[0]].assign(time=pd.Timestamp("2020-04-01"))])
check(
    "history",
    "a later login changes nothing before it",
    count_before(toy, toy, "country"),
    count_before(toy, later, "country"),
)

# Clues. Everyone: person 1 has Norway twice, person 2 has Norway and Sweden
toy_all = pd.DataFrame({"user": [1, 1, 2, 2], "country": ["NO", "NO", "NO", "SE"]})
asked = pd.DataFrame({"user": [1, 3, 3], "country": ["NO", "NO", "DK"]})
check(
    "clues",
    "share among others: own logins out, unknown country",
    [2 / 4, 4 / 6, 1 / 6],
    share_of_others(asked, toy_all, "country"),
)
check(
    "clues",
    "surprise: new value, usual value, first login ever",
    [-np.log(0.2 / 20), -np.log(18.8 / 20), -np.log(0.25)],
    [surprise(0, 18, 0.1), surprise(18, 18, 0.4), surprise(0, 0, 0.25)],
)
check(
    "clues",
    "a new rare network is stranger than a new common one",
    True,
    surprise(0, 18, 0.01) > surprise(0, 18, 0.4),
)

# Simulated thieves
toy_habits = pd.DataFrame(
    {
        "user": [1, 1, 1, 1, 2],
        "honest": [True, True, False, True, True],
        "country": ["NO", "SE", "SE", "SE", "DK"],
    }
)
check("thieves", "most used so far: ties, and bad logins left out", ["none", "NO", "NO", "NO", "none"],
      [usual[0] if usual else "none" for usual in most_used_before(toy_habits, ["country"])])
hidden = make_thieves("home-network copycat", aside_logins, 1_000, SEED)
check(
    "thieves",
    "home-network copycats on a network the victim knows",
    0,
    int((count_before(hidden, history, "network") > 0).sum()),
)
places = set(zip(aside_logins["user"], aside_logins["time"]))
check(
    "thieves",
    "every thief takes the place of a real login",
    True,
    all(place in places for place in zip(hidden["user"], hidden["time"])),
)
check(
    "thieves", "the held-back thief is not used for training", False, "home-network copycat" in TRAINING_KINDS
)

# Scoring
hundred = np.arange(1, 101)
check("scoring", "scores 1 to 100, 5% allowed: line at 95", 95, alarm_line(hundred, 0.05))
check("scoring", "2 of 4 thieves above the line", 0.5, catch_rate(hundred, [94, 95, 96, 200], 0.05))
check(
    "scoring",
    "10 logins tie, 5 fit: half of the tied thief",
    0.25,
    catch_rate([0] * 90 + [1] * 10, [0, 1], 0.05),
)
check("scoring", "all scores the same: no better than guessing", 0.01, catch_rate([0] * 100, [0] * 7, 0.01))

# The methods
toy_clues = pd.DataFrame(0.0, index=range(2), columns=WITH_IP).assign(new_country=[0, 1], new_network=[0, 1])
check(
    "methods",
    "checklist: nothing new, and new country and network",
    [0.0, 5.0],
    simple_scores(toy_clues)["checklist"],
)
obvious, obvious_thief = pd.DataFrame(0.0, index=range(400), columns=MODEL_CLUES), np.arange(400) >= 200
obvious.loc[obvious_thief, "new_network"] = 1.0  # made-up thieves who always use a new network
scores = [
    train_regression(obvious, obvious_thief, MODEL_CLUES, STRENGTH).decision_function(obvious),
    tree_score(train_tree(obvious, obvious_thief, MODEL_CLUES, DEPTH), obvious),
]
found = [catch_rate(score[:200], score[200:], 0.01) for score in scores]
check("methods", "both models find an obvious thief", [1.0, 1.0], found)
share_in_leaf = pd.Series(train_is_thief).groupby(tree.apply(train_clues[MODEL_CLUES])).transform("mean")
check(
    "methods",
    "tree score = share of thieves in the leaf",
    True,
    np.allclose(tree_score(tree, train_clues), share_in_leaf, atol=1e-3),
)

tests = pd.DataFrame(tests)
with pd.option_context("display.max_colwidth", 80):
    save(tests, "08_tests")
print(f"{(tests['result'] == 'pass').sum()} of {len(tests)} tests pass")
assert (tests["result"] == "pass").all()
