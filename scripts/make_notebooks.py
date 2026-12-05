# build .ipynb from notebooks/src/*.txt (src = source of truth; edit those, then rerun)
# src fmt: blocks start w/ a line "=== md|code|task|solution"
#   task     -> "your turn" cell, lab only
#   solution -> replaces the preceding task cell in solutions/NN_solutions.ipynb
# NN_lab.txt -> notebooks/NN_lab.ipynb + solutions/NN_solutions.ipynb
# NN_experiment.txt -> notebooks/NN_experiment.ipynb
import re, sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
REPO = "Retraecing/BluePRNT"
SETUP = '''# run this cell first: it loads the course helpers (about 20 seconds the first time)
import sys
if sys.platform == "emscripten":  # jupyterlite, in the browser
    await __import__("piplite").install("blueprnt")
elif "google.colab" in sys.modules:  # colab
    import subprocess
    subprocess.run(["pip", "install", "-q", "git+https://github.com/{repo}"])
import blueprnt as bp
bp.style()
print("ready")'''.format(repo=REPO)


def parse(text):
    # ret [(kind, body)]
    parts = re.split(r"^=== (md|code|task|solution)\s*$", text, flags=re.M)
    return [(k, b.strip("\n")) for k, b in zip(parts[1::2], parts[2::2])]


def badge(path):
    url = f"https://colab.research.google.com/github/{REPO}/blob/main/{path}"
    # text link, not the badge image: the image would be a 3rd-party req inside jupyterlite
    howto = ("**How to use this notebook:** run the cells in order, from the top. To run a cell, click it and press "
             "**Shift + Enter**, or click the ▶ button in the toolbar. While a cell runs you'll see `[*]` beside it; "
             "when it's done, a number appears and any result shows underneath. To change code, click inside a grey cell and type. "
             "To write in a text cell, double-click it, type, then press Shift + Enter. "
             "If something goes wrong, choose **Kernel > Restart Kernel and Run All Cells**.\n\n"
             "**Coming back later, or reloaded the page?** Python forgets everything, even though old results still show. "
             "Click the cell you want to carry on from and choose **Run > Run All Above Selected Cell** first. "
             "Otherwise you'll see errors like `name 'x' is not defined` (`'bp'` means the first code cell hasn't run yet).")
    return f"{howto}\n\n[Open in Colab]({url}) (optional, needs a Google account)"


def build(blocks, path, solutions):
    cells = []
    for i, (kind, body) in enumerate(blocks):
        if kind == "md":
            first = not cells
            if first:
                body = body.replace("\n", f"\n\n{badge(path)}\n\n", 1) if "\n" in body else f"{body}\n\n{badge(path)}"
            cells.append(nbf.v4.new_markdown_cell(body))
            if first:  # title + how-to come first, then the setup cell: the page opens with words, not code
                cells.append(nbf.v4.new_code_cell(SETUP))
        elif kind == "code":
            cells.append(nbf.v4.new_code_cell(body))
        elif kind == "task" and not (solutions and i + 1 < len(blocks) and blocks[i + 1][0] == "solution"):
            cells.append(nbf.v4.new_code_cell(body, metadata={"tags": ["your-turn"]}))
        elif kind == "solution" and solutions:
            cells.append(nbf.v4.new_code_cell(body, metadata={"tags": ["solution"]}))
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata.update({
        "kernelspec": {"name": "python", "display_name": "Python (Pyodide)", "language": "python"},  # jupyterlite's name; "python3" pops a select-kernel dialog
        "language_info": {"name": "python"},
    })
    return nb


def outputs():
    # ret {out path: notebook}
    res = {}
    for src in sorted((ROOT / "notebooks" / "src").glob("*.txt")):
        blocks = parse(src.read_text(encoding="utf-8"))
        rel = f"notebooks/{src.stem}.ipynb"
        res[rel] = build(blocks, rel, solutions=False)
        if src.stem.endswith("_lab"):
            srel = f"solutions/{src.stem.replace('_lab', '_solutions')}.ipynb"
            res[srel] = build(blocks, srel, solutions=True)
    return res


def render(nb):
    # strip random cell ids so output is stable
    for c in nb.cells:
        c.pop("id", None)
    nb.nbformat_minor = 4
    return nbf.writes(nb) + "\n"


if __name__ == "__main__":
    check = "--check" in sys.argv  # ci: fail if .ipynb is stale
    stale = []
    for rel, nb in outputs().items():
        p, txt = ROOT / rel, render(nb)
        if check:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                stale.append(rel)
        else:
            p.parent.mkdir(exist_ok=True)
            p.write_text(txt, encoding="utf-8", newline="\n")
    if stale:
        sys.exit("stale notebooks, run scripts/make_notebooks.py: " + ", ".join(stale))
