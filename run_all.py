"""Runs the section files in order in one shared namespace, as the notebook will.

python run_all.py                run everything, with the test months closed
python run_all.py --until 04     stop after section 04
python run_all.py --quick        few users, for a fast check
python run_all.py --open-test    score the test months (only after the settings are locked)
"""
import argparse
import os
import time
from pathlib import Path

HERE = Path(__file__).parent


def main():
    options = argparse.ArgumentParser()
    options.add_argument("--until", default="99")
    options.add_argument("--quick", action="store_true")
    options.add_argument("--open-test", action="store_true")
    options = options.parse_args()
    os.chdir(HERE)
    os.environ.setdefault("MPLBACKEND", "Agg")  # charts go to outputs/, not to a window
    shared = {"__name__": "__main__", "QUICK": options.quick, "OPEN_TEST": options.open_test}
    for path in sorted(Path("sections").glob("[0-9][0-9]_*.py")):
        if path.name[:2] > options.until[:2]:
            break
        start = time.perf_counter()
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), shared)
        print(f"--- {path.name}: {time.perf_counter() - start:.1f} s", flush=True)


if __name__ == "__main__":
    main()
