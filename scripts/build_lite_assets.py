# prep self-hosted jupyterlite assets in _output/:
#   pyodide.tar.bz2 -> pruned pyodide dist (only pkgs the course uses)
#   wheels/         -> piplite wheels (blueprnt + widgets)
# runs at build time only; the site itself makes no 3rd-party reqs
import json, shutil, subprocess, sys, tarfile, urllib.request
from pathlib import Path

PYODIDE = "314.0.6"  # must match jupyterlite-pyodide-kernel's PYODIDE_VERSION: 314.0.8 with kernel 0.8.7 fails at runtime (ASM_CONSTS error)
URL = f"https://github.com/pyodide/pyodide/releases/download/{PYODIDE}/pyodide-{PYODIDE}.tar.bz2"
KEEP = ["micropip", "packaging", "ipython", "comm", "jedi",  # jedi etc: kernel startup deps
        "numpy", "pandas",
        "matplotlib", "scikit-learn", "pyodide-http", "sqlite3", "ssl"]
WHEELS = ["ipywidgets==8.1.9", "comm==0.2.3", "jupyterlab_widgets==3.0.17"]

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_output"


def closure(pkgs, names):
    # dep closure over lock entries; skip names not in this dist
    norm = {k.lower().replace("_", "-"): k for k in pkgs}  # deps use mixed _/- names
    seen, todo = set(), list(names)
    while todo:
        n = norm.get(todo.pop().lower().replace("_", "-"))
        if n and n not in seen:
            seen.add(n)
            todo += pkgs[n]["depends"]
    return seen


def pyodide():
    OUT.mkdir(exist_ok=True)
    full, dst = OUT / f"pyodide-{PYODIDE}-full.tar.bz2", OUT / "pyodide.tar.bz2"
    stamp = OUT / "pyodide.version"  # rebuild the pruned dist when PYODIDE changes
    if dst.exists() and stamp.exists() and stamp.read_text() == PYODIDE:
        return
    if not full.exists():  # cached in ci
        urllib.request.urlretrieve(URL, full)
    work = OUT / "pyodide-work"
    shutil.rmtree(work, ignore_errors=True)
    with tarfile.open(full) as t:
        t.extractall(work, filter="data")
    d = work / "pyodide"
    lock = json.loads((d / "pyodide-lock.json").read_text())
    keep = closure(lock["packages"], KEEP)
    drop = {p["file_name"] for n, p in lock["packages"].items() if n not in keep}
    lock["packages"] = {n: p for n, p in lock["packages"].items() if n in keep}
    (d / "pyodide-lock.json").write_text(json.dumps(lock))
    for f in d.iterdir():  # only drop unused pkg files (+ .metadata); keep stdlib etc
        if f.name.removesuffix(".metadata") in drop:
            f.unlink()
    with tarfile.open(dst, "w:bz2") as t:
        t.add(d, arcname="pyodide")
    shutil.rmtree(work)
    stamp.write_text(PYODIDE)
    print(f"pyodide: kept {len(keep)} pkgs")


def wheels():
    w = OUT / "wheels"
    shutil.rmtree(w, ignore_errors=True)
    pip = [sys.executable, "-m", "pip"]
    subprocess.run(pip + ["wheel", "--no-deps", "-q", "-w", w, ROOT], check=True)
    subprocess.run(pip + ["download", "--no-deps", "-q", "-d", w] + WHEELS, check=True)


if __name__ == "__main__":
    pyodide()
    wheels()
