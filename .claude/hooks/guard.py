#!/usr/bin/env python3
"""PreToolUse guard. Reads the tool call on stdin and prints a deny if needed. A safety net against mistakes, not a security boundary."""
import json, os, sys
from pathlib import Path
sys.dont_write_bytecode = True
from git_rules import git_problem

d = json.load(sys.stdin)
repo = Path(__file__).resolve().parents[2]
module = repo.parents[2]  # Applied-Ai: everything around this repo is read only
inp = d.get("tool_input", {})
why = None
if d.get("tool_name") == "Bash":
    why = git_problem(inp.get("command", ""))
elif raw := inp.get("file_path") or inp.get("notebook_path"):
    path = Path(os.path.realpath(os.path.join(d.get("cwd", str(repo)), raw)))
    if path.is_relative_to(module) and not path.is_relative_to(repo): why = "Outside this repo everything is read only. Read it, but write in the repo."
if why:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
          "permissionDecision": "deny", "permissionDecisionReason": why}}))
