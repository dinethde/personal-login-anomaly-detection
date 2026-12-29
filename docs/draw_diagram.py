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


def arrow(start, end, text="", at=None):
    axis.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=17, linewidth=1.7, color=INK,
                                   shrinkA=0, shrinkB=0))
    if text:
        axis.text(*at, text, fontsize=10.5, style="italic", color=INK, va="center")


def row(y, colour, boxes):
    for x, (title, text) in zip(LEFT, boxes):
        box(x, y, title, text, colour)
    for x, following in zip(LEFT, LEFT[1:]):
        arrow((x + WIDTH, y + HEIGHT / 2), (following, y + HEIGHT / 2))


lane(7.95, "PREPARE", GREY)
row(8.1, GREY, [
    ("1. Data", "330,741 rows of a public\nlogin file, packed inside\nthe notebook"),
    ("2. Clean", "Version numbers off names,\nempty device = unknown,\nrepeated attack rows out"),
    ("3. Split by date", "Learn: Feb to Aug 2020\nPractice: Sep to Nov\nExam: Dec to Feb 2021"),
    ("4. Make clues", "From the person's earlier\nlogins, and the shares among\neverybody else: 16 numbers"),
])
lane(4.95, "LEARN: February to August 2020", BLUE)
row(5.1, BLUE, [
    ("5. Simulated thieves", "Failed attack rows in the place\nof real logins, with the same\nclues as honest ones"),
    ("6. Train", "Logistic regression and one\ndecision tree, on honest logins\nof 6,714 people and box 5"),
    ("7. Choose", "Settings and the rival, on\n2,000 people kept aside"),
    ("Locked", "Settings, code and exam rules\nare saved, after a trial on the\npractice months"),
])
lane(1.95, "JUDGE: December 2020 to February 2021", ORANGE)
row(2.1, ORANGE, [
    ("8. A login arrives", "From step 3, exam months:\nan honest login, or a simulated\nthief (all four kinds)"),
    ("9. Clues and score", "The same clues, then logistic\nregression. Beside it: network\nscore, checklist, tree"),
    ("10. Alarm line", "1% of the honest logins\nmay raise an alarm\n(5% as a second view)"),
    ("11. Decide", "Above the line: ask for\nmore proof.\nBelow: let the person in"),
])
box(4.15, 0.55, "12. Results", "Share of simulated thieves caught in five repeats,\nfalse alarms by group, running cost", GREY, 6.9, 1.1)

axis.plot([2.05, 13.15, 13.15], [7.62, 7.62, 8.1], color=INK, linewidth=1.7)
axis.text(7.6, 7.75, "clues of logins from the learning months", fontsize=10.5, style="italic", ha="center", va="center")
arrow((2.05, 7.62), (2.05, 6.6))
axis.plot([5.75, 13.15, 13.15], [4.62, 4.62, 5.1], color=INK, linewidth=1.7)
axis.text(9.4, 4.75, "settings, and models trained anew for each of five repeats", fontsize=10.5, style="italic", ha="center", va="center")
arrow((5.75, 4.62), (5.75, 3.6))
arrow((9.45, 2.1), (9.45, 1.65), "alarms", (9.6, 1.83))
figure.savefig(Path(__file__).with_name("diagram.png"), dpi=120, bbox_inches="tight", facecolor="white")
