# bluePRNT

[![ci](https://github.com/Retraecing/BluePRNT/actions/workflows/ci.yml/badge.svg)](https://github.com/Retraecing/BluePRNT/actions/workflows/ci.yml)

A free machine-learning course for high-school students and other beginners, from a first line of Python to models you can trust. Everything runs in the browser: no installs, no accounts, no personal data.

**[mlblueprnt.org](https://mlblueprnt.org)** · [For teachers](https://mlblueprnt.org/teachers.html)

## What's inside

- 11 modules (00 to 10) and a final project, about 2½ hours each.
- Each module has a lesson, an in-page Python console, a guided lab, an open-ended experiment and a short quiz.
- Labs run in [JupyterLite](https://jupyterlite.readthedocs.io), served from the site itself, so a school network only needs to allow `mlblueprnt.org`.

## Layout

| Path | What |
|---|---|
| `book/` | The website (Sphinx, MyST-NB, jupyterlite-sphinx) |
| `notebooks/src/` | Lab sources; `scripts/make_notebooks.py` builds `notebooks/` and `solutions/` |
| `blueprnt/` | The helper package every lab imports |
| `tests/`, `site_tests/` | Package, notebook and site tests |
| `docs/`, `forms/` | How to build, deploy and run the forms |

To build and test locally, see [docs/MAINTAINING.md](docs/MAINTAINING.md).

## Licence

Code: [MIT](LICENSE). Lessons, text and images: [CC BY 4.0](LICENSE-CONTENT). Datasets keep their own licences; see the [credits](book/credits.md).

## Credits

Built by Retraecing (Sebastian Sparks) with assistance from Claude (Anthropic).
