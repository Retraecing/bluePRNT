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
SETUP = '''# run me first: this loads the course helpers (about 20 seconds the first time)
import sys, subprocess
if sys.platform == "emscripten": await __import__("piplite").install("blueprnt")
elif "google.colab" in sys.modules: subprocess.run(["pip", "install", "-q", "git+https://github.com/{repo}"])
import blueprnt as bp; bp.style()'''.format(repo=REPO)


def parse(text):
    # ret [(kind, body)]
    parts = re.split(r"^=== (md|code|task|solution)\s*$", text, flags=re.M)
    return [(k, b.strip("\n")) for k, b in zip(parts[1::2], parts[2::2])]


def badge(path):
    url = f"https://colab.research.google.com/github/{REPO}/blob/main/{path}"
    # text link, not the badge image: the image would be a 3rd-party req inside jupyterlite
    howto = ("**How to use this notebook:** click a grey code cell and press **Shift + Enter** to run it. "
             "To change code, click inside the cell and type. To write in a text cell like this one, double-click it, "
             "type, then press Shift + Enter. Start with the first cell, it loads the course helpers.")
    return f"{howto}\n\n[Open in Colab]({url}) (optional, needs a Google account)"


def build(blocks, path, solutions):
    cells = [nbf.v4.new_code_cell(SETUP)]
    for i, (kind, body) in enumerate(blocks):
        if kind == "md":
            if not any(c.cell_type == "markdown" for c in cells):
                body = body.replace("\n", f"\n\n{badge(path)}\n\n", 1) if "\n" in body else f"{body}\n\n{badge(path)}"
            cells.append(nbf.v4.new_markdown_cell(body))
        elif kind == "code":
            cells.append(nbf.v4.new_code_cell(body))
        elif kind == "task" and not (solutions and i + 1 < len(blocks) and blocks[i + 1][0] == "solution"):
            cells.append(nbf.v4.new_code_cell(body, metadata={"tags": ["your-turn"]}))
        elif kind == "solution" and solutions:
            cells.append(nbf.v4.new_code_cell(body, metadata={"tags": ["solution"]}))
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata.update({
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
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
