# fail if any net module is imported anywhere in the pkg
import ast
from pathlib import Path

BANNED = {"socket", "urllib", "requests", "http", "httpx", "urllib3", "aiohttp", "pyodide_http"}
PKG = Path(__file__).resolve().parents[1] / "blueprnt"


def test_no_network_imports():
    bad = []
    for f in PKG.rglob("*.py"):
        for node in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            elif isinstance(node, ast.Call) and getattr(node.func, "id", "") == "__import__":
                names = [a.value for a in node.args if isinstance(a, ast.Constant)]
            bad += [f"{f.name}: {n}" for n in names if n.split(".")[0] in BANNED]
    assert not bad, bad
