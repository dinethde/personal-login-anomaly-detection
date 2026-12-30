"""Marks a card as done in the card and in the plan: python .claude/finish_card.py 3 'what the check showed'"""
import sys
from pathlib import Path

number, result = sys.argv[1:]
card, plan = Path(f".claude/tasks/{number}.md"), Path(".claude/PLAN.md")
text = card.read_text()
assert "not done yet." in text
card.write_text(text.replace("🔄 in progress", "✅ done and checked").replace(
    "**Result of the check:** not done yet.", f"**Result of the check (30 December 2026):** {result}"))
lines = plan.read_text().split("\n")
plan.write_text("\n".join(line.replace("🔄", "✅") if line.startswith(f"| [{number}]") else line for line in lines))
