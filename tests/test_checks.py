# checks: right answers pass, common wrong ones get the specific hint
import pytest
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

import blueprnt as bp


def hint(capsys, fn, *args):
    fn(*args)
    out = capsys.readouterr().out
    assert out.startswith("💡"), out
    return out


def ok(capsys, fn, *args):
    fn(*args)
    out = capsys.readouterr().out
    assert out.startswith("✅"), out
    return True


def test_average(capsys):
    t = [10, 20, 30]
    assert ok(capsys, bp.check_average, 20, t)
    assert "total" in hint(capsys, bp.check_average, 60, t)
    assert "how many" in hint(capsys, bp.check_average, 3, t)
    assert "None" in hint(capsys, bp.check_average, None, t)


def test_double(capsys):
    assert ok(capsys, bp.check_double, lambda x: 2 * x)
    assert "return" in hint(capsys, bp.check_double, lambda x: None)
    assert "should be" in hint(capsys, bp.check_double, lambda x: x + 2)
    assert "function" in hint(capsys, bp.check_double, 5)
    assert "error" in hint(capsys, bp.check_double, lambda x: x / 0)


def test_count_vowels(capsys):
    assert ok(capsys, bp.check_count_vowels, lambda w: sum(c in "aeiou" for c in w.lower()))
    assert "lower" in hint(capsys, bp.check_count_vowels, lambda w: sum(c in "aeiou" for c in w))
    assert "None" in hint(capsys, bp.check_count_vowels, lambda w: None)


@pytest.fixture
def df():
    return bp.load_penguins()


def test_clean(capsys, df):
    assert ok(capsys, bp.check_clean, df.dropna(), df)
    assert "store it" in hint(capsys, bp.check_clean, df, df)
    assert "empty cells" in hint(capsys, bp.check_clean, df.dropna(subset=bp.PENGUIN_FEATURES), df)
    assert "None" in hint(capsys, bp.check_clean, None, df)


def test_mean_mass(capsys, df):
    c = df.dropna()
    assert ok(capsys, bp.check_mean_mass, c.groupby("species")["body_mass_g"].mean(), c)
    assert "groupby" in hint(capsys, bp.check_mean_mass, c["body_mass_g"].mean(), c)
    assert "median" in hint(capsys, bp.check_mean_mass, c.groupby("species")["body_mass_g"].median(), c)
    assert "match" in hint(capsys, bp.check_mean_mass, c.groupby("species")["flipper_length_mm"].mean(), c)


@pytest.fixture
def split(df):
    c = df.dropna()
    return train_test_split(c[bp.PENGUIN_FEATURES], c["species"], test_size=0.25, random_state=0)


def test_split(capsys, split):
    X_train, X_test, y_train, y_test = split
    assert ok(capsys, bp.check_split, X_train, X_test, y_train, y_test)
    assert "swapped" in hint(capsys, bp.check_split, y_train, y_test, X_train, X_test)
    assert "bigger" in hint(capsys, bp.check_split, X_test, X_train, y_test, y_train)
    assert "None" in hint(capsys, bp.check_split, None, X_test, y_train, y_test)


def test_accuracy(capsys, split):
    X_train, X_test, y_train, y_test = split
    m = KNeighborsClassifier(5)
    assert "fit" in hint(capsys, bp.check_accuracy, 0.9, m, X_test, y_test)
    m.fit(X_train, y_train)
    acc = m.score(X_test, y_test)
    assert ok(capsys, bp.check_accuracy, acc, m, X_test, y_test)
    assert "percentage" in hint(capsys, bp.check_accuracy, acc * 100, m, X_test, y_test)
    assert "random" in hint(capsys, bp.check_accuracy, 0.33, m, X_test, y_test)
    assert "doesn't match" in hint(capsys, bp.check_accuracy, m.score(X_train, y_train) - 0.1, m, X_test, y_test)


def test_load_penguins():
    assert len(bp.load_penguins()) == 344
    assert not bp.load_penguins(dropna=True)[bp.PENGUIN_FEATURES].isna().any().any()


def test_mse(capsys):
    assert ok(capsys, bp.check_mse, lambda t, p: ((t - p) ** 2).mean())
    assert "None" in hint(capsys, bp.check_mse, lambda t, p: None)
    assert "total" in hint(capsys, bp.check_mse, lambda t, p: ((t - p) ** 2).sum())
    assert "square root" in hint(capsys, bp.check_mse, lambda t, p: ((t - p) ** 2).mean() ** 0.5)
    assert "cancel" in hint(capsys, bp.check_mse, lambda t, p: (t - p).mean())
    assert "crashed" in hint(capsys, bp.check_mse, lambda t, p: 1 / 0)


def test_trained(capsys):
    import numpy as np

    x, y = bp.make_line_data()
    w, b = np.polyfit(x, y, 1)
    assert ok(capsys, bp.check_trained, w, b, x, y)
    assert "still 0" in hint(capsys, bp.check_trained, 0.0, 0.0, x, y)
    assert "blew up" in hint(capsys, bp.check_trained, 1e30, -1e29, x, y)
    assert "not at the bottom" in hint(capsys, bp.check_trained, 3.5, 0.7, x, y)
    assert "went up" in hint(capsys, bp.check_trained, -5.0, -5.0, x, y)


def test_sigmoid(capsys):
    import math

    import numpy as np

    assert ok(capsys, bp.check_sigmoid, lambda z: 1 / (1 + np.exp(-z)))
    assert "None" in hint(capsys, bp.check_sigmoid, lambda z: None)
    assert "flipped" in hint(capsys, bp.check_sigmoid, lambda z: 1 / (1 + np.exp(z)))
    assert "1 +" in hint(capsys, bp.check_sigmoid, lambda z: 1 / np.exp(-z))
    assert "np.exp" in hint(capsys, bp.check_sigmoid, lambda z: 1 / (1 + math.exp(-z)))


def test_plot_boundary():
    import matplotlib
    matplotlib.use("Agg")
    import numpy as np
    import pandas as pd
    from sklearn.linear_model import LogisticRegression

    rng = np.random.default_rng(0)
    X = pd.DataFrame(np.vstack([rng.normal(0, 1, (30, 2)), rng.normal(4, 1, (30, 2))]), columns=["bill_length_mm", "b"])
    y = np.r_[["a"] * 30, ["c"] * 30]
    ax = bp.plot_boundary(LogisticRegression().fit(X, y), X, y)
    assert ax.get_xlabel() == "bill length (mm)"
    assert [t.get_text() for t in ax.get_legend().get_texts()] == ["a", "c"]


def test_decide(capsys):
    assert ok(capsys, bp.check_decide, lambda p: "Chinstrap" if p > 0.5 else "Adelie")
    assert "None" in hint(capsys, bp.check_decide, lambda p: None)
    assert "flipped" in hint(capsys, bp.check_decide, lambda p: "Adelie" if p > 0.5 else "Chinstrap")
    assert "not True" in hint(capsys, bp.check_decide, lambda p: p > 0.5)
    assert "cut-off" in hint(capsys, bp.check_decide, lambda p: "Chinstrap" if p > 0.7 else "Adelie")


def test_pyodide_matches_kernel():
    # a pyodide the kernel wasn't built for loads but can't run code (ASM_CONSTS error in the browser)
    import re
    from pathlib import Path
    from jupyterlite_pyodide_kernel.constants import PYODIDE_VERSION
    src = (Path(__file__).resolve().parents[1] / "scripts" / "build_lite_assets.py").read_text(encoding="utf-8")
    assert re.search(r'^PYODIDE = "([^"]+)"', src, re.M).group(1) == PYODIDE_VERSION
