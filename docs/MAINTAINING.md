# Maintaining BluePRNT

## One-time setup

```powershell
python -m venv .venv
.venv\Scripts\pip install -e ".[dev]"
```

(macOS/Linux: `python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"`.) Python 3.14, to match Pyodide 314.0.6.

## Everyday loop

| Task | Command |
|---|---|
| Edit a lab or experiment | edit `notebooks/src/NN_*.txt`, then `python scripts/make_notebooks.py` |
| Package + notebook tests | `pytest -q tests` |
| Run every notebook | `pytest -q --nbmake notebooks solutions` |
| Regenerate static figures | `python scripts/make_figures.py` |
| Build JupyterLite assets | `python scripts/build_lite_assets.py` (first run downloads ~350 MB of Pyodide into `_output/`) |
| Build the site | `sphinx-build -W --keep-going -b html book book/_build/html` |
| Test the built site | `pytest -q site_tests` |
| Preview | `python -m http.server 8765 -d book/_build/html`, open http://localhost:8765 |

Never edit `notebooks/*.ipynb` or `solutions/*.ipynb` by hand: CI fails if they differ from `notebooks/src/`.

After changing the `blueprnt` package, rerun `scripts/build_lite_assets.py` (it rebuilds the wheel JupyterLite installs). If a lab still shows old behaviour, hard-reload the page or clear site data: browsers cache the wheel.

A clean rebuild of the site: delete `book/_build`, `book/_contents`, `book/.jupyterlite.doit.db`, then build.

## Bumping versions

1. Check the Pyodide version `jupyterlite-pyodide-kernel` expects: `PYODIDE_VERSION` in `jupyterlite_pyodide_kernel/constants.py`.
2. Update `PYODIDE` in `scripts/build_lite_assets.py`, then delete `_output/`.
3. Update the `course` pins in `pyproject.toml` to the package versions in that Pyodide release (`pyodide-lock.json`), so CI and the browser run the same versions.
4. Update the CI Python version to match Pyodide's Python.
5. Rebuild everything, run all tests, and open each lab in the local preview once.

## Adding a module

1. Copy `book/modules/02/index.md` (the template) and `notebooks/src/02_*.txt`.
2. Add any new `check_*` to `blueprnt/checks.py` with tests for the right answer and common wrong ones.
3. Add new terms to `book/glossary.md`; add the video kit `video/mNN.md`.
4. Go through the quality checklist in the spec.

## Forms

See `forms/README.md`. Form URLs live only in `FORMS` in `book/conf.py`.

## Deploys and rollback

Every push to `main` runs CI; the site deploys only if all jobs pass.

To roll back a bad deploy:

1. `git revert <bad commit>` and push. CI redeploys the previous state.
2. Faster, without a commit: GitHub > Actions > **ci** > pick the last good run on `main` > **Re-run all jobs**. That redeploys the old artifact's code.

## Ignored files

`BLUEPRNT_SPEC.md`, `docs/decisions.md`, `pilot/notes/` and `impact/raw/` are git-ignored on purpose. Pilot notes and raw impact data may contain free text from minors: never commit them.
