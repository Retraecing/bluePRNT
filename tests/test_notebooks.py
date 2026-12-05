# notebook standards (spec s7) + solutions pass every check
import subprocess, sys
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NBS = sorted((ROOT / "notebooks").glob("*.ipynb")) + sorted((ROOT / "solutions").glob("*.ipynb"))


def test_notebooks_in_sync():
    r = subprocess.run([sys.executable, ROOT / "scripts" / "make_notebooks.py", "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


@pytest.mark.parametrize("path", NBS, ids=lambda p: p.name)
def test_standards(path):
    cells = nbformat.read(path, as_version=4).cells
    # title + how-to first, then setup
    assert cells[0].cell_type == "markdown" and "How to use this notebook" in cells[0].source
    assert cells[1].cell_type == "code" and "blueprnt" in cells[1].source
    for i, c in enumerate(cells[1:], 1):
        if c.cell_type != "code":
            continue
        assert len(c.source.splitlines()) <= 15, f"cell {i} too long"
        prev = cells[i - 1]
        tags = prev.metadata.get("tags", [])
        # md before every code cell, except a check right after a your-turn/solution cell
        assert prev.cell_type == "markdown" or ("check_" in c.source and {"your-turn", "solution"} & set(tags)) \
            or (c.source.startswith("still_broken")), f"cell {i} has no markdown before it"
    for c in cells:
        if "your-turn" in c.metadata.get("tags", []):
            assert c.source.startswith("# your code here")


@pytest.mark.parametrize("path", sorted((ROOT / "solutions").glob("*.ipynb")), ids=lambda p: p.name)
def test_solutions_pass_checks(path):
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=600, resources={"metadata": {"path": str(path.parent)}}).execute()
    out = "".join(o.get("text", "") for c in nb.cells for o in c.get("outputs", []))
    assert "💡" not in out
    assert out.count("✅") == sum("bp.check_" in c.source for c in nb.cells)
