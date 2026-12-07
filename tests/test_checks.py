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


def test_extra_00(capsys):
    assert ok(capsys, bp.check_fahrenheit, lambda c: c * 9 / 5 + 32)
    assert "add 32" in hint(capsys, bp.check_fahrenheit, lambda c: c * 9 / 5)
    assert ok(capsys, bp.check_describe, lambda t: "cold" if t < 15 else "mild" if t < 25 else "hot")
    assert "edges" in hint(capsys, bp.check_describe, lambda t: "cold" if t <= 15 else "mild" if t < 25 else "hot")
    assert ok(capsys, bp.check_biggest, max)
    assert "numbers[0]" in hint(capsys, bp.check_biggest, lambda n: max([0, *n]))
    assert ok(capsys, bp.check_mean_of, lambda n: sum(n) / len(n))
    assert "line by line" in hint(capsys, bp.check_mean_of, lambda n: sum(n) / 7)


def test_extra_01(capsys):
    df = bp.load_penguins(dropna=True)
    assert ok(capsys, bp.check_filter, df[df["body_mass_g"] > 5000], df)
    assert "light" in hint(capsys, bp.check_filter, df[df["body_mass_g"] < 5000], df)
    assert "no bill_ratio" in hint(capsys, bp.check_ratio, df)
    df2 = df.assign(bill_ratio=df["bill_depth_mm"] / df["bill_length_mm"])
    assert "upside down" in hint(capsys, bp.check_ratio, df2)
    assert ok(capsys, bp.check_ratio, df.assign(bill_ratio=df["bill_length_mm"] / df["bill_depth_mm"]))
    assert ok(capsys, bp.check_longest_flipper, "gentoo", df)
    assert "not that one" in hint(capsys, bp.check_longest_flipper, "Adelie", df)


def test_extra_02(capsys):
    import numpy as np
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    df = bp.load_penguins(dropna=True)
    Xtr, Xte, ytr, yte = train_test_split(df[bp.PENGUIN_FEATURES], df["species"], test_size=0.25, random_state=0)
    preds = KNeighborsClassifier(5).fit(Xtr, ytr).predict(Xte)
    n = int((preds != yte).sum())
    assert ok(capsys, bp.check_wrong, n, preds, yte)
    assert "right guesses" in hint(capsys, bp.check_wrong, len(yte) - n, preds, yte)

    def knn(row, X, y, k):
        idx = np.argsort(((X - row) ** 2).sum(1))[:k]
        vals, counts = np.unique(y[idx], return_counts=True)
        return vals[counts.argmax()]
    assert ok(capsys, bp.check_knn, knn, Xtr, ytr)
    assert "sklearn" in hint(capsys, bp.check_knn, lambda r, X, y, k: y[0], Xtr, ytr)
    assert ok(capsys, bp.check_scaled, make_pipeline(StandardScaler(), KNeighborsClassifier(5)).fit(Xtr, ytr), Xte, yte)
    assert "make_pipeline" in hint(capsys, bp.check_scaled, KNeighborsClassifier(5).fit(Xtr, ytr), Xte, yte)


def test_extra_03_04(capsys):
    import math
    from sklearn.linear_model import LogisticRegression

    x, y = bp.make_line_data()
    loss = lambda w: ((y - (w * x + 2.0)) ** 2).mean()
    assert ok(capsys, bp.check_numeric_grad, (loss(1.0001) - loss(1.0)) / 0.0001, x, y)
    assert "divide by h" in hint(capsys, bp.check_numeric_grad, loss(1.0001) - loss(1.0), x, y)
    assert ok(capsys, bp.check_prediction, 3 * 12 + 4, 3, 4)
    assert "intercept" in hint(capsys, bp.check_prediction, 36, 3, 4)
    df = bp.load_penguins(dropna=True)
    two = df[df["species"].isin(["Adelie", "Chinstrap"])]
    X = two[["bill_length_mm", "bill_depth_mm"]]
    m = LogisticRegression().fit(X, two["species"])
    z = float(X.to_numpy()[0] @ m.coef_[0] + m.intercept_[0])
    assert ok(capsys, bp.check_score, z, m, X)
    assert "intercept" in hint(capsys, bp.check_score, z - m.intercept_[0], m, X)
    assert ok(capsys, bp.check_log_loss, lambda p, c: -math.log(p if c else 1 - p))
    assert "minus" in hint(capsys, bp.check_log_loss, lambda p, c: math.log(p if c else 1 - p))


def test_name_error_hint():
    from blueprnt.hints import name_error_hint
    assert "Run All Above" in name_error_hint("x")
    assert "first code cell" in name_error_hint("bp")


def test_name_error_shown_with_hint():
    # the handler must display the error itself (ipython ignores its return value)
    from IPython.core.interactiveshell import InteractiveShell
    from blueprnt import hints

    shown = []
    ip = InteractiveShell.instance()
    ip._showtraceback = lambda etype, value, stb: shown.append(stb)
    hints.install()
    ip.run_cell("not_made_yet + 1")
    assert shown and "not_made_yet" in shown[-1][-1] and "Run All" in shown[-1][-1]


def test_module_05(capsys):
    import numpy as np

    def poly_error(d, xf, yf, xe, ye):
        return ((ye - np.polyval(np.polyfit(xf, yf, d), xe)) ** 2).mean()
    assert ok(capsys, bp.check_poly_error, poly_error)
    assert "x_eval" in hint(capsys, bp.check_poly_error, lambda d, xf, yf, xe, ye: poly_error(d, xf, yf, xf, yf))
    degrees, val = [1, 3, 9], [0.4, 0.1, 0.9]
    assert ok(capsys, bp.check_best_degree, 3, degrees, val)
    assert "argmin" in hint(capsys, bp.check_best_degree, 9, degrees, val)
    assert "degrees[" in hint(capsys, bp.check_best_degree, 1, degrees, val)
    assert ok(capsys, bp.check_precision_recall, lambda tp, fp: tp / (tp + fp), lambda tp, fn: tp / (tp + fn))
    assert "swapped" in hint(capsys, bp.check_precision_recall, lambda tp, fn: tp / (tp + fn + 2), lambda tp, fp: 0.8)


def test_module_06(capsys):
    from collections import Counter

    df = bp.load_penguins(dropna=True)
    _, X_test, _, y_test = train_test_split(df[bp.PENGUIN_FEATURES], df["species"], test_size=0.25, random_state=0)

    def rule(p):
        if p.flipper_length_mm > 206:
            return "Gentoo"
        return "Chinstrap" if p.bill_length_mm > 44 else "Adelie"
    assert ok(capsys, bp.check_my_rule, rule, X_test, y_test)
    assert "None" in hint(capsys, bp.check_my_rule, lambda p: "Gentoo" if p.flipper_length_mm > 206 else None, X_test, y_test)
    assert "chart" in hint(capsys, bp.check_my_rule, lambda p: "Adelie", X_test, y_test)

    def gini(c):
        return 1 - sum((x / sum(c)) ** 2 for x in c)
    assert ok(capsys, bp.check_gini, gini)
    assert "1 minus" in hint(capsys, bp.check_gini, lambda c: sum((x / sum(c)) ** 2 for x in c))

    def split(l, r):
        return (sum(l) * gini(l) + sum(r) * gini(r)) / (sum(l) + sum(r))
    assert ok(capsys, bp.check_split_score, split)
    assert "plain average" in hint(capsys, bp.check_split_score, lambda l, r: (gini(l) + gini(r)) / 2)

    assert ok(capsys, bp.check_vote, lambda p: Counter(p).most_common(1)[0][0])
    assert "most often" in hint(capsys, bp.check_vote, lambda p: p[1])


def test_module_07(capsys):
    relu = lambda z: max(0, z)
    assert ok(capsys, bp.check_relu, relu)
    assert "become 0" in hint(capsys, bp.check_relu, lambda z: z)
    assert ok(capsys, bp.check_neuron, lambda x1, x2, w1, w2, b: relu(w1 * x1 + w2 * x2 + b))
    assert "pass it through relu" in hint(capsys, bp.check_neuron, lambda x1, x2, w1, w2, b: w1 * x1 + w2 * x2 + b)
    assert "bias" in hint(capsys, bp.check_neuron, lambda x1, x2, w1, w2, b: relu(w1 * x1 + w2 * x2))
    assert ok(capsys, bp.check_band_net, lambda x: relu(x - 1) + relu(-x - 1))
    assert "left side" in hint(capsys, bp.check_band_net, lambda x: relu(x - 1))

    def n_params(sizes):
        return sum(a * b + b for a, b in zip(sizes, sizes[1:]))
    assert ok(capsys, bp.check_n_params, n_params)
    assert "bias" in hint(capsys, bp.check_n_params, lambda s: sum(a * b for a, b in zip(s, s[1:])))


def test_module_08(capsys):
    import numpy as np
    assert ok(capsys, bp.check_flatten, lambda g: [v for row in g for v in row])
    assert "grid" in hint(capsys, bp.check_flatten, lambda g: [list(r) for r in g])
    assert "columns" in hint(capsys, bp.check_flatten, lambda g: [v for col in zip(*g) for v in col])
    closest = lambda p, a: int(np.argmin(((np.asarray(a) - p) ** 2).sum(axis=1)))
    assert ok(capsys, bp.check_closest, closest)
    assert "farthest" in hint(capsys, bp.check_closest, lambda p, a: int(np.argmax(((a - p) ** 2).sum(axis=1))))
    assert "distance" in hint(capsys, bp.check_closest, lambda p, a: float(((a - p) ** 2).sum(axis=1).min()))

    def draw(d):
        return [1 if c == "#" else 0 for row in d.split() for c in row]
    assert ok(capsys, bp.check_drawing, draw)
    assert "inside out" in hint(capsys, bp.check_drawing, lambda d: [0 if c == "#" else 1 for row in d.split() for c in row])
    assert "0 to 1" in hint(capsys, bp.check_drawing, lambda d: [16 if c == "#" else 0 for row in d.split() for c in row])
    assert "8 rows" in hint(capsys, bp.check_drawing, lambda d: [[1 if c == "#" else 0 for c in row] for row in d.split()])
    assert "64" in hint(capsys, bp.check_drawing, lambda d: [1 if c == "#" else 0 for c in d])


def test_name_error_inside_fn(capsys):
    def flatten(image):
        pixels = []
        for row in image:
            pixels.append(value)  # noqa: F821
        return pixels
    out = hint(capsys, bp.check_flatten, flatten)
    assert "`value`" in out and "for value in" in out


def test_module_09(capsys):
    def shares(counts):
        total = sum(counts.values())
        return {k: v / total for k, v in counts.items()}
    assert ok(capsys, bp.check_shares, shares)
    assert "percentages" in hint(capsys, bp.check_shares, lambda c: {k: 100 * v / sum(c.values()) for k, v in c.items()})
    assert "count" in hint(capsys, bp.check_shares, lambda c: dict(c))

    def group_accuracy(y_true, y_pred, groups):
        out = {}
        for g in set(groups):
            idx = [i for i, x in enumerate(groups) if x == g]
            out[g] = sum(y_true[i] == y_pred[i] for i in idx) / len(idx)
        return out
    assert ok(capsys, bp.check_group_accuracy, group_accuracy)
    import numpy as np, pandas as pd
    yt, yp, gr = ["male", "female", "male"], ["male", "male", "male"], ["A", "A", "B"]
    assert group_accuracy(pd.Series(yt).tolist(), np.array(yp), gr) == {"A": 0.5, "B": 1.0}
    assert "overall" in hint(capsys, bp.check_group_accuracy, lambda t, p, g: {x: sum(a == b for a, b in zip(t, p)) / len(t) for x in set(g)})
    assert "counts" in hint(capsys, bp.check_group_accuracy, lambda t, p, g: {x: sum(t[i] == p[i] for i in range(len(g)) if g[i] == x) for x in set(g)})

    assert ok(capsys, bp.check_worst_group, lambda acc: min(acc, key=acc.get))
    assert "key, not the value" in hint(capsys, bp.check_worst_group, lambda acc: min(acc.values()))
    assert "best group" in hint(capsys, bp.check_worst_group, lambda acc: max(acc, key=acc.get))

    card = {f: "a full answer here" for f in bp.checks.CARD_FIELDS} | {"name": "Palmer penguins"}
    assert ok(capsys, bp.check_card, card)
    assert "isn't filled" in hint(capsys, bp.check_card, {**card, "not_for": "..."})
    assert "short" in hint(capsys, bp.check_card, {**card, "good_for": "sex"})


def test_save_text(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    bp.save_text("# card", "c.md")
    assert (tmp_path / "c.md").read_text(encoding="utf-8") == "# card"


def test_module_10(capsys):
    from collections import Counter

    def pairs(name):
        s = "." + name + "."
        return [(s[i], s[i + 1]) for i in range(len(s) - 1)]
    assert ok(capsys, bp.check_pairs, pairs)
    assert "start or end" in hint(capsys, bp.check_pairs, lambda n: [(n[i], n[i + 1]) for i in range(len(n) - 1)])
    assert "None" in hint(capsys, bp.check_pairs, lambda n: [None] * (len(n) + 1))

    assert ok(capsys, bp.check_next_probs, lambda c: {k: v / sum(c.values()) for k, v in c.items()})
    assert "counts" in hint(capsys, bp.check_next_probs, lambda c: dict(c))

    def make_name(pick_next):
        name, letter = "", "."
        while True:
            letter = pick_next(letter)
            if letter == ".":
                return name
            name = name + letter
    assert ok(capsys, bp.check_make_name, make_name)

    def with_dot(pick_next):
        name, letter = "", "."
        while True:
            letter = pick_next(letter)
            name = name + letter
            if letter == ".":
                return name
    assert "stop" in hint(capsys, bp.check_make_name, with_dot)
    assert len(bp.load_names()) == 828 and Counter(bp.load_names()).most_common(1)[0][1] == 1


def test_make_name_never_stops(capsys):
    def forever(pick_next):
        name, letter = "", "."
        while True:
            letter = pick_next(letter)
            name = name + letter
    assert "never stopped" in hint(capsys, bp.check_make_name, forever)


PLAN = {"client": "a penguin field team", "question": "can size tell males from females", "prediction": "about 0.85 overall",
        "rule": "at least 0.8 for every species", "min_score": 0.8}
CARD = {"name": "Field guide", "trained_on": "186 penguins, three islands", "works_worst_for": "Adelie, at 0.70",
        "verdict": "use it only for some groups", "why": "Adelie is below my rule of 0.8"}


def test_plan(capsys):
    assert ok(capsys, bp.check_plan, PLAN)
    assert "filled" in hint(capsys, bp.check_plan, {**PLAN, "rule": "..."})
    assert "short" in hint(capsys, bp.check_plan, {**PLAN, "question": "male?"})
    assert "between 0 and 1" in hint(capsys, bp.check_plan, {**PLAN, "min_score": 85})
    assert "lost" in hint(capsys, bp.check_plan, {"client": "x y z"})


def test_tried(capsys):
    t = {"a": 0.7, "b": 0.8, "c": 0.75}
    bp.check_tried(t, "a")
    assert "isn't the best" in capsys.readouterr().out
    assert ok(capsys, bp.check_tried, t, "b")
    assert "at least 3" in hint(capsys, bp.check_tried, {"a": 0.7}, "a")
    assert "copied exactly" in hint(capsys, bp.check_tried, t, "d")
    assert "0 to 1" in hint(capsys, bp.check_tried, {**t, "d": 80}, "a")


def test_test_looks(capsys):
    bp.check_test(1)
    assert "honest" in capsys.readouterr().out
    assert ok(capsys, bp.check_test, 3)
    assert "run the test cell" in hint(capsys, bp.check_test, 0)


def test_verdict(capsys):
    g = {"Adelie": 0.7, "Chinstrap": 0.9, "Gentoo": 0.95}
    assert ok(capsys, bp.check_verdict, CARD, g, PLAN)
    assert ok(capsys, bp.check_verdict, {**CARD, "verdict": "Don’t use it"}, g, PLAN)
    assert "Adelie" in hint(capsys, bp.check_verdict, {**CARD, "verdict": "use it"}, g, PLAN)
    assert ok(capsys, bp.check_verdict, {**CARD, "verdict": "use it"}, {"x": 0.9}, PLAN)
    assert "no group" in hint(capsys, bp.check_verdict, CARD, {"x": 0.5}, PLAN)
    assert "one of" in hint(capsys, bp.check_verdict, {**CARD, "verdict": "maybe"}, g, PLAN)
    assert "filled" in hint(capsys, bp.check_verdict, {**CARD, "why": "..."}, g, PLAN)
    assert "empty" in hint(capsys, bp.check_verdict, CARD, {}, PLAN)


def test_poster(tmp_path, monkeypatch, capsys):
    import matplotlib
    matplotlib.use("Agg")
    monkeypatch.chdir(tmp_path)
    bp.save_poster(PLAN, CARD, 0.87, 1, {"Adelie": 0.7, "Gentoo": 0.95})
    bp.save_poster({"client": "..."}, {}, 0.5, 2, {"x": 0.5})  # unfinished cells still draw
    assert (tmp_path / "project_poster.png").exists()


def test_completion_code(capsys):
    from blueprnt import checks
    checks._passed.clear()
    assert "3 of 3" in hint(capsys, bp.completion_code, "08")
    bp.check_flatten(lambda img: [v for row in img for v in row])
    capsys.readouterr()
    assert "2 of 3" in hint(capsys, bp.completion_code, 8)
    bp.check_flatten(lambda img: None)  # a later failing run takes the pass back
    capsys.readouterr()
    assert "3 of 3" in hint(capsys, bp.completion_code, "08")
    checks._passed.update(checks.MODULE_CHECKS["project"])
    bp.completion_code("project")
    code = capsys.readouterr().out.split(": ")[1].split()[0]
    assert code.startswith("BP-PR-") and checks._valid_code(code) and not checks._valid_code(code[:-1] + ("X" if code[-1] != "X" else "Y"))
    assert "no module" in hint(capsys, bp.completion_code, "zz")
    checks._passed.clear()


def test_code_scheme_matches_js():
    # the lesson pages check codes in js (progress.js bpCodeOk): both sides must agree
    import shutil, subprocess
    from pathlib import Path
    from blueprnt import checks
    if not shutil.which("node"):
        pytest.skip("node not installed")
    js = (Path(__file__).resolve().parents[1] / "book" / "_static" / "progress.js").read_text(encoding="utf-8")
    lib = js[:js.index("function bpPlaceCall")]  # the pure functions at the top, no page needed
    codes = [checks._code(t, r) for t, r in (("03", "A7KQ"), ("PR", "ZZ22"), ("10", "MNPQ"))]
    script = lib + f"console.log(JSON.stringify({codes}.map((c) => [bpCodeOk(c), bpCodeOk(c.slice(0, -1) + (c.endsWith('X') ? 'Y' : 'X'))])))"
    out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout
    assert out.strip() == "[[true,false],[true,false],[true,false]]"
    # hand-in codes (lab code + quiz chars): genuine, tampered, and the older lab-only form
    script = lib + (f"const c = {codes[0]!r}; const h = bpHandin(c);"
                    "console.log(JSON.stringify([h.length, bpCheckCode(h), bpCheckCode(c), bpCheckCode(h.slice(0, -1) + (h.endsWith('X') ? 'Y' : 'X')),"
                    " bpCheckCode(c + '-AB') === '' || bpHandin(c) === c + '-AB']))")
    out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout
    assert out.strip() == '[16,"both","lab","",true]'


def test_progress_code_round_trip():
    # move.html: a progress code carries codes and ticks to another device, refuses a typo, and merging never loses progress
    import json, shutil, subprocess
    from pathlib import Path
    from blueprnt import checks
    if not shutil.which("node"):
        pytest.skip("node not installed")
    js = (Path(__file__).resolve().parents[1] / "book" / "_static" / "progress.js").read_text(encoding="utf-8")
    lib = js[:js.index("function bpPlaceCall")]
    p = {"done": ["00", "project"], "codes": {"00": checks._code("00", "A7KQ"), "project": checks._code("PR", "ZZ22")},
         "items": {"00": ["built", "quiz"], "01": ["quiz"], "project": ["handed"]}}
    script = lib + f"""
const p = {json.dumps(p)};
const code = bpExport(p), back = bpImport(code);
const typo = code.replace(/ ([A-Z2-9]{{6}})/, (m, c) => " " + c.slice(0, 5) + (c[5] === "X" ? "Y" : "X"));
const here = {{ done: [], codes: {{}}, items: {{ "02": ["built"] }} }};
bpMerge(here, back);
console.log(JSON.stringify([code.length, back.codes, back.items["01"], bpImport(typo), bpImport(code.slice(0, -2)), here.done.sort(), here.items["02"]]));
"""
    out = json.loads(subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout)
    assert out[0] < 60 and out[1] == p["codes"] and out[2] == ["quiz"]
    assert out[3] is None and out[4] is None  # a changed character or a cut-short code is refused
    assert out[5] == ["00", "project"] and out[6] == ["built"]  # finished parts come across; what was here stays
