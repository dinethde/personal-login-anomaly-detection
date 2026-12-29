# %% [markdown]
# # 12. What does it cost to run?
# Each time is measured three times, and the middle one is shown.

# %%
import platform


def middle_time(work):
    times = []
    for _ in range(3):
        begin = time.perf_counter()
        work()
        times.append(time.perf_counter() - begin)
    return sorted(times)[1]


clues, is_thief = training_data(SEED)
batch = logins[logins["period"] == "practice"].head(10_000)
batch_clues = clues_of_logins.loc[batch.index]
cost = {
    "make the training clues (s)": middle_time(lambda: training_data(SEED)),
    "train logistic regression (s)": middle_time(
        lambda: train_regression(clues, is_thief, MODEL_CLUES, STRENGTH)
    ),
    "train the decision tree (s)": middle_time(lambda: train_tree(clues, is_thief, MODEL_CLUES, DEPTH)),
    "make the clues of 10,000 logins (s)": middle_time(lambda: build_clues(batch, history, everyone)),
    "score 10,000 logins, logistic regression (s)": middle_time(
        lambda: METHODS["logistic regression"](batch_clues)
    ),
    "score 10,000 logins, decision tree (s)": middle_time(lambda: METHODS["decision tree"](batch_clues)),
    "score 1 login, logistic regression (s)": middle_time(
        lambda: METHODS["logistic regression"](batch_clues.head(1))
    ),
    "sample file (MB)": Path("sample.csv.gz").stat().st_size / 1e6,
    "this whole notebook so far (s)": time.perf_counter() - started,
}
save(pd.Series(cost).round(4).to_frame("measured"), "12_cost")
print(
    f"Measured on: {platform.system()}, {platform.machine()}, {os.cpu_count()} processor cores, no graphics card"
)

# %% [markdown]
# *Everything runs on one ordinary processor. Looking up a person's history takes far longer than the model itself.*
