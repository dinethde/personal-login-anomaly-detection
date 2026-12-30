"""Stage 2: the clues of logins, people and networks. The marks go into a file of their own, which only stage 5 opens."""
import pandas as pd
from clues import login_clues, network_clues, person_clues, with_clock
from common import DATA, LATER, NOBODY, save_table

MARKS = ["successful", "attack_ip", "theft"]
HISTORY = pd.Timedelta(days=90)


def prepare(tries):
    """Splits the tries into successful logins of real people and failed tries, with the helper columns of the clue functions."""
    tries = with_clock(tries)
    tries["person"] = pd.factorize(tries["user"])[0]
    good = tries["successful"] & (tries["user"] != NOBODY)
    ordered = tries[good].sort_values(["person", "moment"], kind="stable")
    first = ordered["person"].ne(ordered["person"].shift())
    changed = ~first & ordered["ip"].ne(ordered["ip"].shift())
    tries["first_login"] = first.reindex(tries.index, fill_value=False)
    tries["changed_address"] = changed.reindex(tries.index, fill_value=False)
    return tries, tries[good], tries[~tries["successful"]]


def monthly(rows, make):
    """The clues at the start of each month, from the 90 days before it."""
    tables = {}
    for month in pd.date_range("2020-03-01", "2020-11-01", freq="MS"):
        past = rows[(rows["time"] >= month - HISTORY) & (rows["time"] < month)]
        tables[month] = make(past, month)
        print(".", end="", flush=True)
    return pd.concat(tables, names=["month"])


if __name__ == "__main__":
    tries, logins, failed = prepare(pd.read_pickle(DATA / "tries.pkl"))
    print("prepared", flush=True)
    tables = {
        "networks": monthly(tries, network_clues),
        "people": monthly(logins, lambda past, month: person_clues(past)),
        "logins": login_clues(logins, logins, failed),
    }
    ranges = {}
    for name, table in tables.items():
        assert not set(MARKS) & set(table.columns) and table.notna().all(axis=None)
        table.to_pickle(DATA / f"clues_{name}.pkl")
        early = table[logins["time"] < LATER] if name == "logins" else table[table.index.get_level_values("month") < LATER]
        # the average and spread of February to August put all clues on the same scale
        exact = {column: early[column].astype("float64") for column in early}
        ranges[name] = pd.DataFrame({column: {"lowest": numbers.min(), "average": numbers.mean(), "highest": numbers.max(),
                                              "spread": numbers.std()} for column, numbers in exact.items()}).T
        print(name, len(table), flush=True)
    logins[["time", "person", "ip", "country", "network", "agent"]].to_pickle(DATA / "logins.pkl")
    logins[MARKS].to_pickle(DATA / "marks.pkl")
    save_table(pd.concat(ranges).round(6), "02_clue_ranges")
