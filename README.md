# personal-login-anomaly-detection: finding patterns

A small side study on its own branch. It groups logins, people and internet networks **without telling the computer which logins are thefts**,
then checks where the marked thefts landed. The aim is to choose better clues and methods for spotting account takeover.

The findings are in [`docs/findings.md`](docs/findings.md). To run it: `python sections/01_data.py`, then the other stages in order, from this folder. [`.claude/PLAN.md`](.claude/PLAN.md) holds the steps and the decisions. Version 2 is on `dev-v2`, version 1 on `dev`.

The logins come from the public [Login Data Set for Risk-Based Authentication](https://github.com/das-group/rba-dataset). Its makers
rebuilt the values artificially from real logins. The full file (9 GB) is not in this repo, and neither
are the tables cut from it: they go into `data/`, which git ignores.

## Setup

Python 3.14, with the same packages as version 2:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .githooks/* .git/hooks/
```
