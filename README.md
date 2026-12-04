# BluePRNT

[![ci](https://github.com/Retraecing/BluePRNT/actions/workflows/ci.yml/badge.svg)](https://github.com/Retraecing/BluePRNT/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey)](LICENSE-CONTENT)

A free, open, zero-to-hero machine-learning course for high-school students and other beginners.
Every lesson runs in the browser: no installs, no accounts, no personal data.

**Start learning: [blueprnt.tech/start](https://blueprnt.tech/start)** · Teachers: [blueprnt.tech/teachers](https://blueprnt.tech/teachers)

## What's inside

- 11 modules, from your first line of Python to a tiny text generator. Modules 00 to 02 are ready; 03 to 10 are in progress.
- Each module: a lesson, an in-page Python console, a guided lab, an open-ended experiment, instant-feedback questions.
- A final project you can submit anonymously.
- Labs run in [JupyterLite](https://jupyterlite.readthedocs.io) (Python in the browser via Pyodide), fully self-hosted, so school networks only need to allow `blueprnt.tech`.

## Repository layout

| Path | What |
|---|---|
| `book/` | The website (Sphinx + MyST-NB + jupyterlite-sphinx) |
| `notebooks/src/*.txt` | Source of truth for labs and experiments; `scripts/make_notebooks.py` builds `notebooks/*.ipynb` and `solutions/*.ipynb` |
| `blueprnt/` | Helper package used in every notebook (checks, data, plotting). No network calls. |
| `tests/`, `site_tests/` | Package/notebook tests and built-site tests |
| `forms/` | Question lists for the anonymous forms |
| `video/` | Reel scripts and YouTube outlines |
| `docs/` | `MAINTAINING.md`, `DOMAIN_SETUP.md` |

See [docs/MAINTAINING.md](docs/MAINTAINING.md) to build and test locally.

## Impact so far

No learners yet. The first pilot cohort starts after Milestone 1. Numbers will appear here monthly, including drop-off.

## Licence

Code: [MIT](LICENSE). Lessons, text and images: [CC BY 4.0](LICENSE-CONTENT). Datasets keep their own licences: [data/README.md](data/README.md).
