#!/usr/bin/env python3
"""PreToolUse guard. Reads the tool call on stdin and prints a deny if needed. A safety net against mistakes, not a security boundary."""
import json, os, sys
from pathlib import Path
sys.dont_write_bytecode = True
from git_rules import git_problem

d = json.load(sys.stdin)
root = Path(__file__).resolve().parents[3]  # the folder that holds this repo and the raw dataset
inp = d.get("tool_input", {})
why = None
if d.get("tool_name") == "Bash":
    why = git_problem(inp.get("command", ""))
elif raw := inp.get("file_path") or inp.get("notebook_path"):
    path = Path(os.path.realpath(os.path.join(d.get("cwd", str(root)), raw)))
    if path.is_relative_to(root / "archive"): why = "archive/ is read only: it holds the raw dataset."
    elif path.is_relative_to(root / "research/previous/v1"): why = "This copy of version 1 is read only."
    elif path.name == "cw-plan.md" or path.name.startswith("2026_6COSC020W"): why = "The brief and the first project plan are not edited."
if why:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
          "permissionDecision": "deny", "permissionDecisionReason": why}}))
