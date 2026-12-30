# personal-login-anomaly-detection

Spotting account takeover from logins that look strange. University coursework, version 3.

**Status:** in progress. The plan and what is finished are in [.claude/PLAN.md](.claude/PLAN.md).

**The idea:** thieves differ, so one model is not enough. Three specialists each look for one kind of thief, and there is an alarm if any of them is very sure.

| Path | What it is |
|---|---|
| `.claude/` | The plan, task cards, rules, hooks and skills |
| `research/` | What we know so far, notes and their checks |
| `make_sample.py`, `sample/` | Cuts the sample out of the raw file, and the sample |
| `sections/` | The code, one file per stage, in the order it runs |
| `checks/` | A second count of the raw file |
| `outputs/` | The tables and charts of the last run |
| `docs/` | The report, the locked decisions and the LLM use log |
| `build_notebook.py`, `cw1.ipynb` | Joins report, code and data into one notebook, and that notebook |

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

## Build the notebook

```bash
.venv/bin/python build_notebook.py --run
```
