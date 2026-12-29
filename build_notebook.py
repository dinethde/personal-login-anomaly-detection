"""Joins the report, the code and the data into one notebook.

python build_notebook.py          writes cw1.ipynb without outputs
python build_notebook.py --run    also runs it in an empty folder, and keeps the notebook's outputs and the files in outputs/
"""
import base64
import gzip
import lzma
import re
import shutil
import sys
import tempfile
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

HERE = Path(__file__).parent
DATA_CELL = '''# The sample, packed as text. This cell unpacks it into sample.csv.gz beside the notebook
import base64
import gzip
import lzma
from pathlib import Path

SAMPLE = """
{packed}
"""
rows = lzma.decompress(base64.b85decode(SAMPLE.replace("\\n", "")))
Path("sample.csv.gz").write_bytes(gzip.compress(rows, mtime=0))
del SAMPLE, rows
print("the data is ready")'''


def data_cell():
    packed = base64.b85encode(
        lzma.compress(gzip.decompress((HERE / "sample.csv.gz").read_bytes()), preset=9)
    ).decode()
    lines = "\n".join(packed[at:at + 2000] for at in range(0, len(packed), 2000))
    cell = new_code_cell(DATA_CELL.replace("{packed}", lines))
    cell.metadata = {"jupyter": {"source_hidden": True}}
    return cell


def text_cell(text, folder):
    """A text cell that holds its own pictures."""
    pictures = {}

    def keep(link):
        name = Path(link[2]).name
        pictures[name] = {"image/png": base64.b64encode((folder / link[2]).read_bytes()).decode()}
        return f"![{link[1]}](attachment:{name})"

    cell = new_markdown_cell(re.sub(r"!\[(.*?)\]\((.*?\.png)\)", keep, text.strip()))
    if pictures:
        cell["attachments"] = pictures
    return cell


def report_cells(name):
    """One part of the report, with a cell for each heading."""
    path = HERE / "docs" / f"{name}.md"
    return [
        text_cell(piece, path.parent)
        for piece in re.split(r"\n(?=## )", path.read_text(encoding="utf-8"))
    ] if path.exists() else []


def section_cells(path):
    """Splits a section file at its `# %%` marks. Its headings go two levels down, because the code belongs to Part C."""
    cells = []
    for piece in re.split(r"^# %%", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        first_line, _, body = piece.partition("\n")
        if "[markdown]" in first_line:
            lines = [re.sub(r"^# ?", "", line) for line in body.strip().splitlines()]
            cells.append(new_markdown_cell("\n".join(re.sub(r"^(#+ )", r"##\1", line) for line in lines)))
        else:
            cells.append(new_code_cell(body.strip()))
    return cells


def build():
    cells = [
        *report_cells("title"),
        *report_cells("part-a"),
        *report_cells("part-b"),
        *report_cells("part-c"),
        data_cell(),
    ]
    for path in sorted((HERE / "sections").glob("*.py")):
        cells += section_cells(path)
    script = (HERE / "make_sample.py").read_text(encoding="utf-8").strip()
    cells += [
        *report_cells("part-d"),
        *report_cells("part-e"),
        *report_cells("references"),
        *report_cells("extra-look"),
        new_markdown_cell(f"# Appendix 2: how the sample was cut (shown, not run)\n\n```python\n{script}\n```"),
    ]
    for number, cell in enumerate(cells):
        cell["id"] = f"cell-{number:03d}"  # the same file every time
    return new_notebook(
        cells=cells,
        metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}},
    )


def run(book):
    """Runs the notebook in an empty folder and copies its result files into outputs/."""
    from nbclient import NotebookClient

    with tempfile.TemporaryDirectory() as empty:
        NotebookClient(
            book,
            timeout=1200,
            resources={"metadata": {"path": empty}},
            on_cell_executed=lambda cell, cell_index, execute_reply: print(
                f"cell {cell_index} of {len(book.cells)}", flush=True
            ),
        ).execute()
        shutil.copytree(Path(empty) / "outputs", HERE / "outputs", dirs_exist_ok=True)


if __name__ == "__main__":
    book = build()
    if "--run" in sys.argv:
        run(book)
    nbformat.write(book, HERE / "cw1.ipynb")
    print(f"cw1.ipynb: {len(book.cells)} cells, {(HERE / 'cw1.ipynb').stat().st_size / 1e6:.1f} MB")
