# personal-login-anomaly-detection

Spotting account takeover from logins that look strange. University coursework, version 3.

**Status:** planned, nothing is built yet. The plan is in [.claude/PLAN.md](.claude/PLAN.md).

**The idea:** thieves differ, so one model is not enough. Three specialists each look for one kind of thief, and there is an alarm if any of them is very sure.

| Path | What it is |
|---|---|
| `.claude/` | The plan, task cards, rules, hooks and skills |
| `research/` | What we know so far, notes and their checks |
| `sections/` | The code, one file per stage, in the order it runs |
| `checks/` | Tests with answers worked out by hand |
| `outputs/` | The tables and charts of the last run |
| `docs/` | The report, the locked decisions and the LLM use log |

Finished versions: `dev` (version 1) and `dev-v2` (version 2).

The logins come from the public [Login Data Set for Risk-Based Authentication](https://github.com/das-group/rba-dataset). Its makers
rebuilt the values artificially from real logins.

## Setup

Python 3.14:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .githooks/* .git/hooks/
```
