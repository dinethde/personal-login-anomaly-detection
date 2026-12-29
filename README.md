# personal-login-anomaly-detection

Spotting account takeover from logins that look strange for that person. University coursework, version 2.

`cw1.ipynb` is the notebook. It holds the report, the code and the data, and needs no other file. Version 1 lives on the `dev` branch.

| Path | What it is |
|---|---|
| `sections/` | The code, one file per stage, in the order it runs |
| `docs/` | The report, the locked decisions and the LLM use log |
| `build_notebook.py` | Joins both with the data into `cw1.ipynb`. `--run` also runs it |
| `make_sample.py` | Cut `sample.csv.gz` out of the 9 GB file |
| `outputs/` | The tables and charts of the last run |

The logins come from the public [Login Data Set for Risk-Based Authentication](https://github.com/das-group/rba-dataset). Its makers
rebuilt the values artificially from real logins.

## Setup

Python 3.14:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .githooks/* .git/hooks/
```
