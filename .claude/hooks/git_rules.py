"""Git rules for the Bash guard. git_problem(command) returns the reason to refuse, or None.
A safety net against mistakes, not a security boundary. The code repo's own .githooks check messages and branches."""
import re

START = r"(?:^|[;&|(\n])\s*((?:git|gh)\s[^;&|\n]*)"  # only where a command starts, so text about git is not a git command


def without_text(cmd):
    """Removes heredoc bodies and quoted text."""
    cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n\s*\2(?=\s|$)", r"\3", cmd, flags=re.S)
    return re.sub(r"\"(?:\\.|[^\"\\])*\"|'[^']*'", "TEXT", cmd, flags=re.S)


def git_problem(cmd):
    for c in re.findall(START, without_text(cmd)):
        if "core.hooksPath=" in c: return "Do not switch the git hooks off."
        c = re.sub(r"^git(?:\s+-[Cc]\s+\S+)+", "git", c)
        if re.match(r"git\s+push\b", c):
            if re.search(r"\s(--force\S*|-f|--mirror|--all)(\s|$)", c): return "No forced or bulk pushes."
        if re.match(r"git\s+add\b.*\s(-A|--all|-u|--update|\.|\*|:/)(\s|$)", c):
            return "Stage by path, only the files of this one change (writing-commits skill)."
        if re.match(r"git\s+commit\b.*\s(-[a-zA-Z]*a[a-zA-Z]*|--all)(\s|$)", c):
            return "No `git commit -a`. Stage by path (writing-commits skill)."
        if re.match(r"git\s+(commit|merge|push)\b.*\s--no-verify\b", c) or re.match(r"git\s+commit\b.*\s-[a-zA-Z]*n[a-zA-Z]*(\s|$)", c):
            return "Do not skip the git hooks. Fix what they report."
        if re.match(r"gh\s+pr\s+create\b", c):
            if not re.search(r"\s(--base|-B)[ =]dev-v3(\s|$)", c): return "Pull requests go into dev-v3: add `--base dev-v3`."
        if re.match(r"gh\s+pr\s+merge\b.*\s(--squash|-s|--rebase|-r)(\s|$)", c):
            return "Use --merge, so that the atomic commits are kept."
    return None
