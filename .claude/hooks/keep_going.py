#!/usr/bin/env python3
"""Stop hook. While /run-plan is on, the session may not end its turn before every task card is finished.
.claude/state/run holds "on" while it runs. Writing "wait" there allows one stop, to wait for a job, an agent or the user.
After 3 tries with no card changed it lets the session stop, so that it cannot go round in circles."""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
switch = root / "state/run"
json.load(sys.stdin)
if not switch.exists(): sys.exit()

cards = {p.stem: p.read_text(encoding="utf-8") for p in (root / "tasks").glob("*.md")}
left = [c for c in cards if not re.search(r"^\*\*Status:\*\* (✅|🚫|⏸)", cards[c], re.M)]
if not left:
    switch.unlink()
    sys.exit()
word, tries, seen = (switch.read_text().split() + ["0", ""])[:3] if " " in switch.read_text() else [switch.read_text().strip(), "0", ""]
if word == "wait":
    switch.write_text("on")
    sys.exit()
now = str(sum(p.stat().st_mtime_ns for p in (root / "tasks").glob("*.md")))
tries = int(tries) + 1 if seen == now else 1
if tries > 3:
    switch.write_text("on")
    sys.exit()
switch.write_text(f"on {tries} {now}")
nxt = min(left, key=lambda c: (c[0] != "R", [int(n) for n in c.strip("R").split(".")]))  # research first
print(json.dumps({"decision": "block", "reason": f"/run-plan is on and {len(left)} cards are not finished. Go on with card {nxt}. "
      "If you must wait for a job, an agent or the user, write `wait` to .claude/state/run first."}))
