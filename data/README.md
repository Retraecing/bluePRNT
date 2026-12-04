# Data

Every dataset BluePRNT uses is small, openly licensed, and bundled with the site.
Nothing is downloaded while a lesson runs.

The files live inside the `blueprnt` package (`blueprnt/data/`) so they load the
same way in JupyterLite, Colab and on a laptop: `blueprnt.load_penguins()`.

| File | Used in | Source | Licence |
|---|---|---|---|
| `blueprnt/data/penguins.csv` | Modules 01, 02 | Palmer Penguins: Horst AM, Hill AP, Gorman KB (2020). [palmerpenguins](https://github.com/allisonhorst/palmerpenguins) R package, `inst/extdata/penguins.csv`. Data collected by Dr. Kristen Gorman and the Palmer Station Long Term Ecological Research Program. | CC0 1.0 |
| scikit-learn built-ins (e.g. `load_digits`) | Module 08 | Shipped with scikit-learn | BSD-3-Clause (scikit-learn); see dataset docs |
| Synthetic data | Modules 03 to 07, 09 | Generated in the notebooks with fixed seeds | n/a (made here) |

Module 10's public-domain text will be added in M3, with its source and status recorded here.
