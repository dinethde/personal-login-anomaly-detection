#!/usr/bin/env python3
"""Nothing outside this repo may change. The module folder around it may be read, never written.
  outside.py save    remember every outside file (size and time). Only the owner decides to do this again
  outside.py         list what changed since then. The git hook runs it before each commit
It notices a change afterwards; it cannot prevent one."""
import json, os, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MODULE = REPO.parents[2]  # Applied-Ai: lectures, brief, papers, version 2 and the raw file
SAVED = REPO / ".claude/state/outside.json"
SKIP = {".git", "__pycache__", "state", ".obsidian"}  # changed by git, Python, the hooks and Obsidian on their own


def outside_files():
    found = {}
    for folder, folders, names in os.walk(MODULE):
        folders[:] = [f for f in folders if f not in SKIP and Path(folder, f) != REPO]
        for name in set(names) - {".DS_Store"}:
            info = os.lstat(Path(folder, name))
            found[str(Path(folder, name).relative_to(MODULE))] = [info.st_size, info.st_mtime_ns]
    return found


now = outside_files()
if sys.argv[1:] == ["save"]:
    SAVED.parent.mkdir(exist_ok=True)
    SAVED.write_text(json.dumps(now))
    print(f"{len(now)} outside files remembered")
elif SAVED.exists():
    before = json.loads(SAVED.read_text())
    changed = sorted(f for f in before.keys() | now.keys() if before.get(f) != now.get(f))
    if changed:
        sys.exit("Commit stopped: files outside this repo changed. Tell the owner, do not repair them yourself:\n"
                 + "\n".join(f"- {f}" for f in changed[:20]))
