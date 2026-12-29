"""Draws docs/diagram.png, the system diagram of Part C. Run it from any folder."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

INK, SOFT = "#1f2933", "#52606d"
BLUE, AMBER, GREY = ("#e6f0fa", "#2a6fb0"), ("#fdf1dc", "#b36b00"), ("#f0f2f4", "#7b8794")
WIDTH, HEIGHT = 3.12, 1.42

figure, axis = plt.subplots(figsize=(15, 10.2))
axis.set(xlim=(0, 15), ylim=(0, 10.2))
axis.axis("off")


def lane(bottom, top, title, colour, title_at=0.4):
    axis.add_patch(FancyBboxPatch((0.15, bottom), 14.7, top - bottom, boxstyle="round,pad=0,rounding_size=0.15",
                                  facecolor=colour[0], edgecolor="none", alpha=0.55))
    axis.text(title_at, top - 0.3, title, fontsize=12.5, weight="bold", color=colour[1], va="center")


def box(x, y, title, text, colour, width=WIDTH, height=HEIGHT):
    axis.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0,rounding_size=0.1",
                                  facecolor="white", edgecolor=colour[1], linewidth=1.6))
    axis.text(x + width / 2, y + height - 0.24, title, fontsize=11, weight="bold", color=INK, ha="center", va="center")
    axis.text(x + width / 2, y + (height - 0.36) / 2, text, fontsize=9.6, color=INK, ha="center", va="center", linespacing=1.35)


def arrow(start, end, text="", dashed=False, at=None):
    axis.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=15, linewidth=1.5, color=SOFT,
                                   linestyle="--" if dashed else "-", shrinkA=0, shrinkB=0))
    if text:
        x, y = at or ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
        axis.text(x, y, text, fontsize=9.2, color=SOFT, style="italic", va="center", linespacing=1.25)


# 1 and 2: the same for every login
box(0.4, 8.5, "1. Data", "Sample of the public login file\n(Wiefling et al., 2022): successful\nlogins, and failed logins from\naddresses marked as attackers", GREY, 3.5)
box(4.4, 8.5, "2. Clean, and split by date", "Names without versions, empty device = unknown\nTrain: 3 Feb to 31 Aug 2020   |   week left out\nTest: 8 Sep to 30 Nov 2020", GREY, 4.5)
box(9.35, 8.5, "Simulated attacks", "Built from the failed logins:\nnaive, VPN and targeted.\nSeparate ones for training\nand for testing (box 7)", GREY, 2.7)
box(12.35, 8.5, "Past of each user", "Successful logins in time\norder. Only logins before\nthe judged one count\n(boxes 3, 4 and 8)", GREY, 2.25)
arrow((3.9, 9.2), (4.4, 9.2))
arrow((8.9, 9.2), (9.35, 9.2))

# Learning
lane(5.35, 8.0, "LEARNING: training months", BLUE, 4.6)
learn = [("3. Make clues", "Rare for everyone?  (9 clues)\nRare for this user?  (12 clues)\nCounts are blended with the\nshares for everyone"),
         ("4. Similar users", "K-means on how users behave,\n7 groups.  Rare for the other\nusers of the group?  (1 clue)"),
         ("5. Scale and train", "Autoencoder copies normal clues.\nA: everyone   B: + this user\nC: + similar users.   Rival: logistic\nregression, normal or attack?"),
         ("6. Set two alarm lines", "On normal logins of users kept\naside: 5% are above the line.\nOne line for a short past (< 8),\none for a long past")]
xs = [0.4, 4.08, 7.76, 11.45]
for x, (title, text) in zip(xs, learn):
    box(x, 5.75, title, text, BLUE)
for left, right in zip(xs[:-1], xs[1:]):
    arrow((left + WIDTH, 6.46), (right, 6.46))
arrow((4.95, 8.5), (3.1, 7.17), "normal logins", at=(2.35, 7.72))
arrow((10.4, 8.5), (9.9, 7.17), "simulated training\nattacks, for logistic\nregression only", at=(10.35, 7.65))

# Judging
lane(1.85, 4.45, "JUDGING ONE LOGIN: test months", AMBER)
judge = [("7. A login arrives", "Normal login, simulated attack\n(naive, VPN, targeted) or\nmarked takeover"),
         ("8. The same clues, scaled", "Shares and groups come from\nlearning, habits from this user's\nearlier logins"),
         ("9. Score", "How badly does the network\ncopy the clues?\nBig mistake = surprising"),
         ("10. Decide", "Above the line: ask for more\nproof, and name the clue that\nwas copied worst.\nBelow: let the user in")]
for x, (title, text) in zip(xs, judge):
    box(x, 2.2, title, text, AMBER)
for left, right in zip(xs[:-1], xs[1:]):
    arrow((left + WIDTH, 2.91), (right, 2.91))
arrow((5.64, 5.75), (5.64, 3.62), "shares, groups\nand scaling", True, (5.76, 4.9))
arrow((9.32, 5.75), (9.32, 3.62), "trained\nmodels", True, (9.44, 4.9))
arrow((13.01, 5.75), (13.01, 3.62), "two lines", True, (13.13, 4.9))

# Judging the system
box(0.4, 0.15, "Rivals, on the same logins", "Logistic regression and one clue alone (network ratio) use the\nclues of box 8. The Freeman score uses the raw values.", GREY, 6.8, 1.2)
box(7.76, 0.15, "11. Results", "Share of attacks caught at one line per model that 5% of normal\nlogins go above; five seeds; false alarms by group (two lines)", GREY, 6.81, 1.2)
arrow((7.2, 0.75), (7.76, 0.75), "", False)
arrow((5.64, 2.2), (5.64, 1.35), "clues", at=(5.76, 1.62))
arrow((1.96, 2.2), (1.96, 1.35), "raw values", at=(2.08, 1.62))
arrow((9.32, 2.2), (9.32, 1.35), "scores", at=(9.44, 1.62))
arrow((13.01, 2.2), (13.01, 1.35), "alarms", at=(13.13, 1.62))

figure.savefig(Path(__file__).with_name("diagram.png"), dpi=130, bbox_inches="tight", facecolor="white")
