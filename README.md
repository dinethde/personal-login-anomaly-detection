# personal-login-anomaly-detection

Spotting account takeover from logins that look strange for that person. University coursework, version 2.

Version 2 is at the start: only the project setup is here so far. Version 1 is finished and lives on the `dev` branch.

The logins come from the public [Login Data Set for Risk-Based Authentication](https://github.com/das-group/rba-dataset). Its makers
rebuilt the values artificially from real logins.

## Setup

Python 3.14:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .githooks/* .git/hooks/
```
