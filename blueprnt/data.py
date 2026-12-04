# loaders for bundled data; never downloads
from importlib.resources import files

PENGUIN_FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm"]


def load_penguins(dropna=False):
    # palmer penguins, cc0 (horst, hill & gorman 2020). 344 rows
    import pandas as pd

    df = pd.read_csv(files("blueprnt") / "data" / "penguins.csv")
    return df.dropna(subset=PENGUIN_FEATURES + ["sex"]).reset_index(drop=True) if dropna else df
