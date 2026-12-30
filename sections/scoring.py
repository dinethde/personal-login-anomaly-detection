"""One way of counting thefts and honest logins, used for every method and both periods."""
import pandas as pd
from common import DATA

THEFTS_NEEDED, HONEST_ALLOWED = 0.25, 0.01  # decision 5
KNOWN_BROWSER = "Chrome/79.0.3945.192.218.117"  # on Mac OS X 10_14_6, found before this study


def marked_logins(start, end):
    """The successful logins of a period with their marks. A login from an attack address without a theft mark is neither honest nor theft."""
    logins = pd.read_pickle(DATA / "logins.pkl").join(pd.read_pickle(DATA / "marks.pkl"))
    logins = logins[(logins["time"] >= start) & (logins["time"] < end)]
    agents = pd.read_pickle(DATA / "values.pkl")["agent"]
    known = [code for code, text in enumerate(agents) if KNOWN_BROWSER in text and "10_14_6" in text]
    return logins.assign(honest=~logins["theft"] & ~logins["attack_ip"], known_browser=logins["agent"].isin(known),
                         month=logins["time"].dt.to_period("M").dt.to_timestamp())


def group_of_login(groups, kind, logins):
    """The group of each login. People and networks have one group for each month. -1: no description, so not in a group."""
    if kind == "logins":
        return groups.reindex(logins.index, fill_value=-1)
    key = pd.MultiIndex.from_frame(logins[["month", {"people": "person", "networks": "network"}[kind]]])
    return pd.Series(groups.reindex(key, fill_value=-1).to_numpy(), index=logins.index)


def count_groups(label, logins):
    """Thefts and honest logins in each group."""
    return logins.groupby(label)[["theft", "honest"]].sum().rename_axis("group")


def choose_groups(counts):
    """The groups with the most thefts for each honest login, added one by one while at most 1% of the honest logins are inside."""
    rate = counts["theft"] / (counts["honest"] + 1)
    ranked = counts.assign(rate=rate)[(counts["theft"] > 0) & (counts.index >= 0)].sort_values("rate", ascending=False)
    fits = ranked["honest"].cumsum() <= HONEST_ALLOWED * counts["honest"].sum()
    return ranked.index[fits.cummin()].tolist()


def score(inside, logins):
    """What a pattern catches. `inside` says for each login if it is in the pattern."""
    thefts, honest = logins[logins["theft"]], logins["honest"]
    caught, unknown = thefts[inside[thefts.index]], ~logins["known_browser"]
    share, false_alarms = len(caught) / max(len(thefts), 1), inside[honest].mean()
    return {
        "thefts": len(thefts), "caught": len(caught), "share caught": round(share, 3), "honest inside": round(false_alarms, 5),
        "passes": share >= THEFTS_NEEDED and false_alarms <= HONEST_ALLOWED,
        "victims": caught["person"].nunique(), "networks": caught["network"].nunique(),
        "thefts without known browser": (~thefts["known_browser"]).sum(),
        "caught without known browser": (~caught["known_browser"]).sum(),
        "honest inside without known browser": round(inside[honest & unknown].mean(), 5),
    }
