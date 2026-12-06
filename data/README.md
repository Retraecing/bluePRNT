# Data

Every dataset BluePRNT uses is small, openly licensed, and bundled with the site.
Nothing is downloaded while a lesson runs.

The files live inside the `blueprnt` package (`blueprnt/data/`) so they load the
same way in JupyterLite, Colab and on a laptop: `blueprnt.load_penguins()`.

| File | Used in | Source | Licence |
|---|---|---|---|
| `blueprnt/data/penguins.csv` | Modules 01 to 06, 09, final project | Palmer Penguins: Horst AM, Hill AP, Gorman KB (2020). [palmerpenguins](https://github.com/allisonhorst/palmerpenguins) R package, `inst/extdata/penguins.csv`. Data collected by Dr. Kristen Gorman and the Palmer Station Long Term Ecological Research Program. | CC0 1.0 |
| scikit-learn `load_digits` | Module 08, final project | Alpaydin E, Kaynak C (1998). Optical Recognition of Handwritten Digits. UCI Machine Learning Repository. Shipped with scikit-learn. | CC BY 4.0 |
| `blueprnt/data/names.txt` | Module 10, final project | 828 common first names, a list written for this course. | CC BY 4.0, with the course |
| Synthetic data | Modules 03 to 07 | Generated in the notebooks with fixed seeds | n/a (made here) |

The site's [credits page](../book/credits.md) lists these sources and the research the lessons describe.
