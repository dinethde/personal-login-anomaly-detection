"""Joins the report, the code and the data into one notebook.

python build_notebook.py             writes cw1.ipynb without outputs
python build_notebook.py --run       also runs it in an empty folder and keeps the outputs (about 7 minutes)
"""
import argparse
import base64
import gzip
import lzma
import re
import tempfile
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

HERE = Path(__file__).parent
TITLE = """# Spotting account takeover from surprising logins

**6COSC020W Applied AI, Coursework 1**

[TO FILL: student number and full name]

**The question.** Does a model that knows the *user* catch more account takeovers than a model that only knows *everyone*, at the
same number of false alarms? Does knowing *similar users* help further?

**The short answer.** No, not by the rule I fixed before training. Part D shows the results and why.

| Part | What it holds |
|---|---|
| A | Earlier work on the problem, and how I used large language models |
| B | Three techniques compared, and my choice |
| C | System diagram, data, preprocessing and the design, then the working prototype (sections 1 to 11) |
| D | Tests, results and what they mean |
| E | Equity, diversity, inclusion (EDI) and sustainability |

**To run it:** choose *Run All*. It needs only the packages in the list below, no other file and no internet. It takes about
7 minutes on one processor core. Packages: """
FILES = """# %% [markdown]
# # The prototype
# The code of Part C starts here. The next cell holds the data (the sample, packed as text) and the settings, and writes them to
# files beside the notebook. Its long text is hidden in some viewers."""


def attach_images(text, folder):
    """Puts every linked picture inside the cell itself."""
    attachments = {}

    def swap(found):
        path = (folder / found[2]).resolve()
        attachments[path.name] = {"image/png": base64.b64encode(path.read_bytes()).decode()}
        return f"![{found[1]}](attachment:{path.name})"

    text = re.sub(r"!\[(.*?)\]\((.*?\.png)\)", swap, text)
    cell = new_markdown_cell(text)
    if attachments:
        cell["attachments"] = attachments
    return cell


def part_cells(name):
    """One cell per heading of level 1 or 2, so that the notebook is easy to move through."""
    text = (HERE / f"docs/part-{name}.md").read_text(encoding="utf-8").strip()
    return [attach_images(piece.strip(), HERE / "docs") for piece in re.split(r"\n(?=## )", text)]


def section_cells(text):
    """Splits a section file at its `# %%` marks. Headings go two levels down, because the sections belong to Part C."""
    cells = []
    for piece in re.split(r"^# %%", text, flags=re.M)[1:]:
        head, _, body = piece.partition("\n")
        if "[markdown]" in head:
            lines = [re.sub(r"^# ?", "", line) for line in body.strip().splitlines()]
            cells.append(new_markdown_cell("\n".join(re.sub(r"^(#+ )", r"##\1", line) for line in lines)))
        else:
            cells.append(new_code_cell(body.strip()))
    return cells


def data_cell():
    rows = lzma.compress(gzip.decompress((HERE / "sample.csv.gz").read_bytes()), preset=9 | lzma.PRESET_EXTREME)
    packed = base64.b85encode(rows).decode()
    packed = "\n".join(packed[at:at + 2000] for at in range(0, len(packed), 2000))
    small = "".join(f'Path("{name}").write_text("""{(HERE / name).read_text(encoding="utf-8")}""", encoding="utf-8")\n'
                    for name in ("settings.json", "population.csv", "tuning.csv"))
    cell = new_code_cell(f'''import base64
import gzip
import lzma
from pathlib import Path

OPEN_TEST = True  # the settings were locked before the test months were opened
QUICK = False  # True: few users, about a minute, for a fast look. The numbers are then not those of the report

{small}
SAMPLE = """
{packed}
"""
rows = lzma.decompress(base64.b85decode(SAMPLE.replace("\\n", "")))
Path("sample.csv.gz").write_bytes(gzip.compress(rows, mtime=0))
del SAMPLE, rows
print("data and settings are ready")''')
    cell.metadata = {"jupyter": {"source_hidden": True}, "collapsed": False, "tags": ["data"]}
    return cell


def appendix_cells():
    """The two scripts that made the sample and the tuning table. They are shown, not run."""
    intro = ("# Appendix: code that is not run here\n\nThe sample was cut from the 9 GB file, and the settings were tuned, before this "
             "notebook was made. These are the two scripts. The tuning tries themselves are in `tuning.csv`, written above.")
    scripts = [new_markdown_cell(f"## {title}\n\n```python\n{(HERE / name).read_text(encoding='utf-8').strip()}\n```")
               for title, name in (("Making the sample", "make_sample.py"), ("Tuning", "tune.py"))]
    return [new_markdown_cell(intro), *scripts]


def build():
    needs = [line for line in (HERE / "requirements.txt").read_text().splitlines() if line and not line.startswith("#")]
    cells = [new_markdown_cell(TITLE + ", ".join(needs) + "."), *part_cells("a"), *part_cells("b")]
    *part_c, references_c = part_cells("c")  # the code belongs to Part C, so its references come after it
    cells += part_c
    cells += [*section_cells(FILES), data_cell()]
    for path in sorted((HERE / "sections").glob("[0-9][0-9]_*.py")):
        cells += section_cells(path.read_text(encoding="utf-8"))
    cells += [references_c, *part_cells("d"), *part_cells("e"), *appendix_cells()]
    for number, cell in enumerate(cells):
        cell["id"] = f"cell-{number:03d}"  # the same file every time
    book = new_notebook(cells=cells)
    book.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                     "language_info": {"name": "python"}}
    nbformat.validate(book)
    return book


def run(book):
    from nbclient import NotebookClient

    def progress(cell, cell_index):
        if cell.cell_type == "code":
            print(f"cell {cell_index} of {len(book.cells)}", flush=True)

    with tempfile.TemporaryDirectory() as empty:  # nothing but the notebook itself
        NotebookClient(book, timeout=1200, resources={"metadata": {"path": empty}}, on_cell_executed=
                       lambda cell, cell_index, execute_reply: progress(cell, cell_index)).execute()
        made = Path(empty) / "outputs"
        return {path.name: path.read_bytes() for path in made.glob("*.csv")}


def main():
    options = argparse.ArgumentParser()
    options.add_argument("--run", action="store_true")
    options.add_argument("--quick", action="store_true", help="run with few users, only to try the notebook out")
    options.add_argument("--to", default="cw1.ipynb")
    options = options.parse_args()
    book = build()
    if options.quick:
        cell = next(c for c in book.cells if "tags" in c.metadata)
        cell.source = cell.source.replace("QUICK = False", "QUICK = True")
    if options.run or options.quick:
        tables = run(book)
        if not options.quick:  # the same numbers as the files the report was written from
            changed = [name for name, data in sorted(tables.items()) if data != (HERE / "outputs" / name).read_bytes()]
            print(f"{len(tables)} tables, different from outputs/:", changed or "none")
    nbformat.write(book, options.to)
    print(f"{options.to}: {len(book.cells)} cells, {Path(options.to).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
