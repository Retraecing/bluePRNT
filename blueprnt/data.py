# loaders for bundled data; never downloads
from importlib.resources import files

PENGUIN_FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm"]


def load_penguins(dropna=False):
    # palmer penguins, cc0 (horst, hill & gorman 2020). 344 rows
    import pandas as pd

    df = pd.read_csv(files("blueprnt") / "data" / "penguins.csv")
    return df.dropna(subset=PENGUIN_FEATURES + ["sex"]).reset_index(drop=True) if dropna else df


def make_line_data(n=40, seed=0):
    # synthetic, so the true rule is known: y = 3x + 4 plus noise. ret (x, y) numpy arrays
    import numpy as np

    rng = np.random.default_rng(seed)
    x = np.sort(rng.uniform(0, 10, n))
    return x, 3 * x + 4 + rng.normal(0, 2, n)


def load_names():
    # 828 common first names, one per line, lowercase a-z. a list written for this course (names aren't copyrightable)
    return (files("blueprnt") / "data" / "names.txt").read_text(encoding="utf-8").split()
