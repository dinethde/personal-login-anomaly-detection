"""Draws docs/diagram.png, the system diagram of Part C."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

INK, GREY, BLUE, ORANGE = "#1f2933", "#66727f", "#1f6fb2", "#b85c00"
WIDTH, HEIGHT = 3.2, 1.5
LEFT = [0.45, 4.15, 7.85, 11.55]

figure, axis = plt.subplots(figsize=(15, 10.4))
axis.set(xlim=(0, 15.2), ylim=(0.4, 10.5))
axis.axis("off")


def lane(bottom, title, colour):
    axis.add_patch(FancyBboxPatch((0.15, bottom), 14.9, 2.4, boxstyle="round,pad=0,rounding_size=0.15",
                                  facecolor=colour, edgecolor="none", alpha=0.10))
    axis.text(14.75, bottom + 2.1, title, fontsize=13, weight="bold", color=colour, ha="right", va="center")


def box(x, y, title, text, colour, width=WIDTH, height=HEIGHT):
    axis.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0,rounding_size=0.1",
                                  facecolor="white", edgecolor=colour, linewidth=1.8))
    axis.text(x + width / 2, y + height - 0.25, title, fontsize=12, weight="bold", color=INK, ha="center", va="center")
    axis.text(x + width / 2, y + (height - 0.38) / 2, text, fontsize=10.5, color=INK, ha="center", va="center", linespacing=1.35)


def arrow(start, end):
    axis.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=17, linewidth=1.7, color=INK, shrinkA=0, shrinkB=0))


def row(y, colour, boxes):
    for x, (title, text) in zip(LEFT, boxes):
        box(x, y, title, text, colour)
    for x, following in zip(LEFT, LEFT[1:]):
        arrow((x + WIDTH, y + HEIGHT / 2), (following, y + HEIGHT / 2))


def down(from_y, to_y, text):
    """From the last box of one lane to the first box of the next."""
    middle = to_y + HEIGHT + 1.0
    axis.plot([13.15, 13.15, 2.05], [from_y, middle, middle], color=INK, linewidth=1.7)
    arrow((2.05, middle), (2.05, to_y + HEIGHT))
    axis.text(7.6, middle + 0.13, text, fontsize=10.5, style="italic", ha="center", va="center")


lane(7.95, "PREPARE", GREY)
row(8.1, GREY, [
    ("1. Data", "Logins of people drawn at\nrandom, and daily counts of\nthe whole file"),
    ("2. Clean", "Version numbers off names,\nempty device = unknown"),
    ("3. Split by date", "History, learning, a month\nfor the alarm line, test.\n7 days between the last three"),
    ("4. Make clues", "10 numbers from earlier\nlogins: rare for everybody?\nUnusual for this person?"),
])
lane(4.95, "LEARN: from earlier months. Methods chosen up to November", BLUE)
row(5.1, BLUE, [
    ("5. Simulated thieves", "Far-away, same country and\ncopycat, each in the place\nof a real honest login"),
    ("6. Contests", "Simple rule or k-means?\nPlain or fairer share?\nRegression or boosting?"),
    ("7. Three specialists", "Far-away: simple rule\nRisky network: plain share\nCareful: logistic regression"),
    ("8. One scale, one line", "On the month before the test:\n1% of honest logins may\nbe above the line"),
])
lane(1.95, "JUDGE: later months", ORANGE)
row(2.1, ORANGE, [
    ("9. A login arrives", "Honest, marked theft or\nsimulated thief (also hidden\nkinds). Same cleaning, clues"),
    ("10. Three scores", "Each on one scale, 0 to 1.\nConfirmed thefts feed the\nrisky network after 7 days"),
    ("11. The highest counts", "It is enough if one\nspecialist is very sure"),
    ("12. Decide", "Above the line: ask for a\nsecond proof, with a reason.\nBelow: let the person in"),
])
box(4.15, 0.55, "13. Results", "Thieves caught by kind, honest logins stopped by group,\nand the running cost", GREY, 6.9, 1.1)
down(8.1, 5.1, "clues of the learning months")
down(5.1, 2.1, "trained specialists, scale and line")
axis.plot([13.15, 13.15], [2.1, 1.1], color=INK, linewidth=1.7)
arrow((13.15, 1.1), (11.05, 1.1))
figure.savefig(Path(__file__).with_name("diagram.png"), dpi=120, bbox_inches="tight", facecolor="white")
