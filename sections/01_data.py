"""Stage 1: one table of all login tries from February to November, with every detail kept.

Text is stored as numbers: the same text always gets the same number. The lists in data/values.pkl turn them back.
"""
import numpy as np
import pandas as pd
from common import DATA, END, KEPT_OUT, LATER, NOBODY, RAW, SEED, START, save_table

TEXT = {
    "IP Address": "ip", "Country": "country", "Region": "region", "City": "city", "ASN": "network",
    "User Agent String": "agent", "Browser Name and Version": "browser", "OS Name and Version": "system",
    "Device Type": "device",
}
FLAGS = {"Login Successful": "successful", "Is Attack IP": "attack_ip", "Is Account Takeover": "theft"}
OTHER = {"Login Timestamp": "time", "User ID": "user", "Round-Trip Time [ms]": "round_trip"}


def name_only(text):
    """'Opera Mobile 52.1.2254' becomes 'Opera Mobile', as in version 2."""
    first, *rest = text.split(" ")
    return " ".join([first] + [word for word in rest if not word[:1].isdigit()]).strip() or "unknown"


def read(path):
    """Reads the file in parts, because it does not fit in memory. Empty text stays empty, and 'NA' stays Namibia."""
    seen = {column: {} for column in TEXT.values()}
    parts = []
    columns = TEXT | FLAGS | OTHER
    types = {name: "category" for name in TEXT} | {"Login Timestamp": str, "User ID": "int64"}
    for part in pd.read_csv(path, usecols=list(columns), dtype=types, chunksize=2_000_000,
                            keep_default_na=False, na_values={"Round-Trip Time [ms]": [""]}):
        part = part.rename(columns=columns)
        part = part[(part["time"] >= START) & (part["time"] < END)]  # the dates are year first, so text can be compared
        for column, numbers in seen.items():
            number_of = {text: numbers.setdefault(text, len(numbers))
                         for text in part[column].cat.remove_unused_categories().cat.categories}
            part[column] = part[column].map(number_of).astype("int32")
        parts.append(part.assign(time=pd.to_datetime(part["time"]).astype("datetime64[ms]"),
                                 round_trip=part["round_trip"].astype("float32")))
        print(".", end="", flush=True)
    return pd.concat(parts, ignore_index=True), {column: list(numbers) for column, numbers in seen.items()}


def draw_kept_out(users):
    """A random 1 in 5 people. NOBODY is not a person, so it cannot be drawn."""
    people = np.unique(users)  # sorted, so that the same seed always draws the same people
    people = people[people != NOBODY]
    return np.random.default_rng(SEED).choice(people, round(KEPT_OUT * len(people)), replace=False)


def count_rows(tries):
    honest = tries["successful"] & ~tries["attack_ip"] & ~tries["theft"]
    period = np.where(tries["time"] < LATER, "February to August", "September to November")
    table = pd.DataFrame({
        "tries": 1, "successful": tries["successful"], "honest": honest, "thefts": tries["theft"],
        "failed with unknown name": tries["user"] == NOBODY,
    }).groupby(period).sum()
    table["people"] = tries[tries["user"] != NOBODY].groupby(period[tries["user"] != NOBODY])["user"].nunique()
    return table


if __name__ == "__main__":
    tries, values = read(RAW)
    kept_out = draw_kept_out(tries["user"])
    before = count_rows(tries)
    tries = tries[~tries["user"].isin(kept_out)]

    for column in ("browser", "system"):  # version 2's short names, next to the exact ones
        short = pd.Series(values[column]).map(name_only)
        numbers, names = pd.factorize(short)
        tries[f"{column}_name"] = numbers.astype("int32")[tries[column]]
        values[f"{column}_name"] = list(names)

    tries = tries.sort_values(["time", "user"], kind="stable").reset_index(drop=True)
    tries.to_pickle(DATA / "tries.pkl")
    pd.to_pickle(values, DATA / "values.pkl")
    np.save(DATA / "kept_out.npy", kept_out)

    save_table(pd.concat({"all people": before, "used here": count_rows(tries)}), "01_counts")
    save_table(pd.DataFrame({
        "different values": {column: tries[column].nunique() for column in values},
        "empty or '-'": {column: tries[column].isin(
            [i for i, text in enumerate(values[column]) if text in ("", "-")]).mean() for column in values},
    }).round(4), "01_columns")
