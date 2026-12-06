# gen static figs for book/_static/fig (home strip + lesson diagrams). rerun after data/style changes
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch

import blueprnt as bp

OUT = Path(__file__).resolve().parents[1] / "book" / "_static" / "fig"
OUT.mkdir(parents=True, exist_ok=True)
bp.style()
# site figures sit on the reading sheet, so draw them in its palette: paper, ink, grey-blue rules
BG, INK, MUTED, LINE = "#fbfaf6", "#17223b", "#4b5568", "#cbd3dd"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "axes.edgecolor": LINE,
                     "text.color": INK, "axes.labelcolor": INK, "axes.titlecolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "grid.color": MUTED, "legend.facecolor": "#fbfaf6", "legend.edgecolor": LINE, "patch.edgecolor": INK})
rng = np.random.default_rng(0)


def save(fig, name):
    fig.savefig(OUT / name, dpi=120, bbox_inches="tight")
    plt.close(fig)


def tile(title):
    fig, ax = plt.subplots(figsize=(3.2, 2.6))
    ax.set_title(title, fontsize=11)
    return fig, ax


# --- home strip ---
def line_fit():
    x = rng.uniform(0, 10, 30); y = 2 * x + 1 + rng.normal(0, 2, 30)
    fig, ax = tile("A line that fits itself")
    ax.scatter(x, y, s=15)
    for i, (m, ls) in enumerate([(0.3, ":"), (1.2, "--"), (2.0, "-")]):  # illustrative snapshots, not real steps
        ax.plot([0, 10], [1, 1 + 10 * m], ls=ls, color=bp.PALETTE[1 + i], label=["start", "learning", "fitted"][i])
    ax.set(xlabel="x", ylabel="y"); ax.legend(fontsize=8)
    save(fig, "home_line.png")


def boundary():
    from sklearn.linear_model import LogisticRegression
    a = rng.normal([2, 2], 1, (40, 2)); b = rng.normal([5, 5], 1, (40, 2))
    X = np.vstack([a, b]); y = np.r_[np.zeros(40), np.ones(40)]
    m = LogisticRegression().fit(X, y)
    gx, gy = np.meshgrid(np.linspace(-1, 8, 200), np.linspace(-1, 8, 200))
    z = m.predict(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
    fig, ax = tile("A decision boundary")
    ax.contourf(gx, gy, z, alpha=0.15, colors=[bp.PALETTE[0], bp.PALETTE[1]])
    ax.contour(gx, gy, z, levels=[0.5], colors=INK, linewidths=1)
    ax.scatter(*a.T, marker="o", s=15, label="class A"); ax.scatter(*b.T, marker="^", s=15, label="class B")
    ax.set(xlabel="feature 1", ylabel="feature 2"); ax.legend(fontsize=8)
    save(fig, "home_boundary.png")


def digit():
    from sklearn.datasets import load_digits
    d = load_digits()
    fig, ax = tile("A digit recognizer")
    ax.imshow(d.images[0], cmap="gray_r"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    ax.set_xlabel(f"8 x 8 pixels, label: {d.target[0]}")
    save(fig, "home_digit.png")


def text():
    fig, ax = tile("A tiny text generator")
    ax.axis("off")
    ax.text(0.5, 0.5, "next letter: ?\n\nbuilt in Module 10", ha="center", va="center", fontsize=12, family="monospace")
    save(fig, "home_text.png")


# --- lesson diagrams ---
def m00_cell():
    fig, ax = plt.subplots(figsize=(7, 2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 2)
    for x, label in [(0.2, 'code cell\nprint(2 + 3)'), (3.7, "Python\nruns it"), (7.2, "output\n5")]:
        ax.add_patch(FancyBboxPatch((x, 0.4), 2.6, 1.2, boxstyle="round,pad=0.05", fc="#e8edf2", ec=bp.PALETTE[0]))
        ax.text(x + 1.3, 1.0, label, ha="center", va="center", fontsize=11, family="monospace")
    for x in (2.9, 6.4):
        ax.annotate("", (x + 0.7, 1.0), (x, 1.0), arrowprops=dict(arrowstyle="->", lw=2, color=INK))
    ax.text(3.25, 1.75, "Shift + Enter", ha="center", fontsize=9)
    save(fig, "m00_cell.png")


def m01_table():
    df = bp.load_penguins(dropna=True)
    fig, ax = plt.subplots(figsize=(6, 4))
    for s, c, mk in zip(sorted(df.species.unique()), bp.PALETTE, bp.MARKERS):
        d = df[df.species == s]
        ax.scatter(d.bill_length_mm, d.bill_depth_mm, c=c, marker=mk, label=s, alpha=0.8)
    ax.set(title="Each dot is one penguin (one row of the table)", xlabel="bill length (mm)", ylabel="bill depth (mm)")
    ax.legend(title="species")
    save(fig, "m01_scatter.png")


def m02_knn():
    df = bp.load_penguins(dropna=True)
    X = df[["bill_length_mm", "flipper_length_mm"]].to_numpy()
    new = np.array([46.0, 205.0])
    near = np.argsort(((X - new) ** 2 * [1, 0.05]).sum(1))[:5]  # scale so the circle reads ok
    fig, ax = plt.subplots(figsize=(6, 4))
    for s, c, mk in zip(sorted(df.species.unique()), bp.PALETTE, bp.MARKERS):
        d = df[df.species == s]
        ax.scatter(d.bill_length_mm, d.flipper_length_mm, c=c, marker=mk, label=s, alpha=0.4)
    ax.scatter(*X[near].T, s=120, facecolors="none", edgecolors=INK, label="5 nearest neighbours")
    ax.scatter(*new, marker="*", s=300, c=INK, label="new penguin")
    ax.set(title="kNN: the new penguin gets the most common species\namong its 5 nearest neighbours",
           xlabel="bill length (mm)", ylabel="flipper length (mm)")
    ax.legend(fontsize=8)
    save(fig, "m02_knn.png")


def m03_downhill():
    x, y = bp.make_line_data()
    b = np.polyfit(x, y, 1)[1]  # hold b at its best value so the hill is 1-d
    loss = lambda w: ((y - (w * x + b)) ** 2).mean()
    ws = np.linspace(-0.5, 6, 200)
    steps, w = [], 0.0
    for _ in range(6):
        steps.append(w)
        w -= 0.006 * 2 * (((w * x + b) - y) * x).mean()
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.plot(ws, [loss(v) for v in ws], color=bp.PALETTE[0], label="loss for each slope")
    ax.plot(steps, [loss(v) for v in steps], "o--", color=bp.PALETTE[1], label="gradient descent steps")
    for i, v in enumerate(steps[:3]):
        ax.annotate(f"step {i}", (v, loss(v)), textcoords="offset points", xytext=(8, 4), fontsize=9)
    ax.set(title="Walking downhill: each step lowers the loss", xlabel="slope w", ylabel="loss (mean squared error)")
    ax.legend()
    save(fig, "m03_downhill.png")


def m04_boundary():
    from sklearn.linear_model import LogisticRegression
    df = bp.load_penguins(dropna=True)
    two = df[df.species.isin(["Adelie", "Chinstrap"])]
    X, y = two[["bill_length_mm", "bill_depth_mm"]], two.species
    model = LogisticRegression().fit(X, y)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8))
    bp.plot_boundary(model, X, y, ax=a)
    a.set_title("1. A line splits the chart in two")
    z = np.linspace(-6, 6, 200)
    b.plot(z, 1 / (1 + np.exp(-z)), color=bp.PALETTE[0])
    b.axhline(0.5, ls="--", color=MUTED); b.axvline(0, ls=":", color=MUTED)
    b.annotate("on the line: 50/50", (0, 0.5), xytext=(0.6, 0.3), fontsize=9, arrowprops={"arrowstyle": "->", "color": INK})
    b.set(title="2. The sigmoid turns a score into a probability", xlabel="score (distance past the line)", ylabel="probability of Chinstrap")
    fig.tight_layout()
    save(fig, "m04_boundary.png")


def m05_data():
    # the lab's own data and split (notebooks/src/05_lab.txt), so the lesson shows what the learner will see
    from sklearn.model_selection import train_test_split
    rng_ = np.random.default_rng(1)
    x = np.sort(rng_.uniform(0, 1, 30)); y = np.sin(2 * np.pi * x) + rng_.normal(0, 0.25, 30)
    xf, xv, yf, yv = train_test_split(x, y, test_size=10, random_state=0)
    err = lambda d, xe, ye: ((ye - np.polyval(np.polyfit(xf, yf, d), xe)) ** 2).mean()
    degrees = list(range(1, 13))
    return x, y, degrees, [err(d, xf, yf) for d in degrees], [err(d, xv, yv) for d in degrees]


def m05_overfit():
    import warnings
    warnings.simplefilter("ignore")  # degree 15 is meant to be badly conditioned
    x, y, degrees, tr, va = m05_data()
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8))
    xs = np.linspace(0, 1, 200); a.scatter(x, y, color=MUTED, s=15, label="data")
    for d, ls in [(1, ":"), (3, "--"), (15, "-")]:
        a.plot(xs, np.polyval(np.polyfit(x, y, d), xs), linestyle=ls, label=f"degree {d}")
    a.set(ylim=(-2, 2), title="1. More bends fit the points more closely", xlabel="x", ylabel="y"); a.legend(fontsize=8)
    b.plot(degrees, tr, marker="o", label="training error"); b.plot(degrees, va, marker="s", linestyle="--", label="validation error")
    b.set(yscale="log", title="2. Validation error finds the sweet spot", xlabel="degree (how bendy the curve is)", ylabel="error (log scale)"); b.legend(fontsize=8)
    fig.tight_layout(); save(fig, "m05_overfit.png")


def m06_forest():
    # the lab's moons (notebooks/src/06_lab.txt step 11): one deep tree next to a forest of 100
    from sklearn.datasets import make_moons
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier
    X, y = make_moons(400, noise=0.35, random_state=0)
    Xf, Xv, yf, yv = train_test_split(X, y, test_size=0.3, random_state=0)
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    for ax, m, name in zip(axes, [DecisionTreeClassifier(random_state=0), RandomForestClassifier(100, random_state=0)],
                           ["1. One deep tree", "2. A forest of 100 deep trees"]):
        m.fit(Xf, yf); bp.plot_boundary(m, Xf, yf, ax=ax)
        ax.set_title(f"{name}: validation {m.score(Xv, yv):.2f}")
    fig.tight_layout(); save(fig, "m06_forest.png")


def m07_circles():
    # the lab's rings (notebooks/src/07_lab.txt steps 6-7)
    import warnings
    from sklearn.datasets import make_circles
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    from sklearn.neural_network import MLPClassifier
    warnings.simplefilter("ignore")
    X, y = make_circles(300, noise=0.1, factor=0.4, random_state=0)
    Xf, Xv, yf, yv = train_test_split(X, y, test_size=0.3, random_state=0)
    net = MLPClassifier((8,), learning_rate_init=0.01, max_iter=1000, random_state=0).fit(Xf, yf)
    return Xf, yf, Xv, yv, LogisticRegression().fit(Xf, yf), net


def m07_network():
    # left: a 2-3-1 network drawn as layers; right: line vs network on the rings
    Xf, yf, Xv, yv, line, net = m07_circles()
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(14, 4), gridspec_kw={"width_ratios": [1.1, 1, 1]})
    layers = [[0.3, 0.7], [0.15, 0.5, 0.85], [0.5]]
    for i, (l, r) in enumerate(zip(layers, layers[1:])):
        for y0 in l:
            for y1 in r:
                a.plot([i, i + 1], [y0, y1], color=LINE, lw=1, zorder=1)
    for i, layer in enumerate(layers):
        for y0 in layer:
            a.add_patch(Circle((i, y0), 0.09, facecolor=BG, edgecolor=INK, lw=1.5, zorder=2))
    for i, name in enumerate(["inputs", "hidden layer", "output"]):
        a.text(i, -0.08, name, ha="center", va="top", fontsize=10, color=MUTED)
    a.text(1, 1.02, "each hidden neuron: relu(w1·x1 + w2·x2 + b)", ha="center", fontsize=10)
    a.set(xlim=(-0.3, 2.3), ylim=(-0.2, 1.1), aspect="equal", title="1. Neurons in layers"); a.axis("off")
    for ax, m, name in [(b, line, "2. A straight line"), (c, net, "3. A network, 8 hidden neurons")]:
        bp.plot_boundary(m, Xf, yf, ax=ax); ax.set_title(f"{name}: validation {m.score(Xv, yv):.2f}")
    fig.tight_layout(); save(fig, "m07_network.png")


def m08_digits():
    # the lab's digits and network (notebooks/src/08_lab.txt steps 2-5)
    import warnings
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    from sklearn.neural_network import MLPClassifier
    warnings.simplefilter("ignore")
    d = load_digits()
    Xtr, Xte, ytr, yte = train_test_split(d.data / 16, d.target, test_size=0.25, random_state=0)
    net = MLPClassifier((32,), learning_rate_init=0.01, max_iter=300, random_state=0).fit(Xtr, ytr)
    return d, Xtr, ytr, Xte, yte, net


def m08_pixels():
    # one digit as a grid of numbers next to its picture, then the 10 average digits
    d, Xtr, ytr, *_ = m08_digits()
    fig = plt.figure(figsize=(14, 4.2))
    gs = fig.add_gridspec(2, 10, height_ratios=[2.2, 1], hspace=0.6)
    a, b = fig.add_subplot(gs[0, 1:4]), fig.add_subplot(gs[0, 5:8])
    img = d.images[0].astype(int)
    a.imshow(img, cmap="Blues", vmin=0, vmax=40)
    for (r, c), v in np.ndenumerate(img):
        a.text(c, r, v, ha="center", va="center", fontsize=9, color=INK)
    a.set_title("1. One digit as numbers (0 to 16)"); a.set_xticks([]); a.set_yticks([]); a.grid(False)
    b.imshow(img, cmap="gray_r"); b.set_title("2. The same numbers as a picture")
    fig.text(0.5, 0.36, "3. The average of every training image of each digit", ha="center", fontsize=11); b.axis("off")
    for k in range(10):
        ax = fig.add_subplot(gs[1, k]); ax.imshow(Xtr[ytr == k].mean(axis=0).reshape(8, 8), cmap="gray_r"); ax.axis("off")
        ax.set_title(f"average {k}", fontsize=9)
    save(fig, "m08_pixels.png")


def m09_models():
    # the lab's team (two islands) and fair (all islands) models (notebooks/src/09_lab.txt steps 3-6)
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    df = bp.load_penguins(dropna=True); size = ["body_mass_g", "flipper_length_mm"]
    train, test = train_test_split(df, test_size=0.3, random_state=0, stratify=df["species"])
    fit = lambda d: make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)).fit(d[size], d["sex"])
    team, fair = fit(train[train["island"] != "Biscoe"]), fit(train)
    by_species = lambda m: {s: m.score(d[size], d["sex"]) for s, d in test.groupby("species")}
    return df, test, size, team, by_species(team), by_species(fair)


def m09_gap():
    # left: sizes by species and sex; right: the team's own test vs every island vs gentoo only
    df, test, size, team, acc, _ = m09_models()
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.3, 1]})
    for i, s in enumerate(sorted(df.species.unique())):
        for sex, mk in (("female", "o"), ("male", "^")):
            d = df[(df.species == s) & (df.sex == sex)]
            a.scatter(d.flipper_length_mm, d.body_mass_g, color=bp.PALETTE[i], marker=mk, s=18, alpha=0.8, label=f"{s} {sex}")
    a.set(xlabel="flipper length (mm)", ylabel="body mass (g)", title="1. Gentoo females are bigger than most other males"); a.legend(fontsize=8)
    own = test[test.island != "Biscoe"]; g = test[test.species == "Gentoo"]
    vals = [team.score(own[size], own.sex), team.score(test[size], test.sex), team.score(g[size], g.sex)]
    b.bar(range(3), vals, color=[bp.PALETTE[0], bp.PALETTE[0], bp.PALETTE[5]])
    for i, v in enumerate(vals):
        b.text(i, v + 0.02, f"{v:.2f}", ha="center")
    b.set_xticks(range(3), ["the team's test\n(two islands)", "every island", "Gentoo only"])
    b.set(ylim=(0, 1), ylabel="accuracy: male or female", title="2. A model trained on two islands")
    fig.tight_layout(); save(fig, "m09_gap.png")


def m09_result():
    *_, acc, fair = m09_models(); names = sorted(acc)
    fig, ax = plt.subplots()
    ax.bar(np.arange(3) - 0.2, [acc[s] for s in names], width=0.4, label="trained on two islands")
    ax.bar(np.arange(3) + 0.2, [fair[s] for s in names], width=0.4, label="trained on all three", hatch="//")
    ax.set_xticks(range(3), names); ax.set(ylim=(0, 1.2), yticks=np.arange(0, 1.01, 0.2), ylabel="test accuracy for this species", title="Who does the model work for?")
    ax.legend(loc="upper center", ncol=2, fontsize=9); save(fig, "result_m09.png")


def m10_build(n):
    # the lab's build(n) (notebooks/src/10_lab.txt step 6)
    from collections import Counter
    table = {}
    for name in bp.load_names():
        s = "." * n + name + "."
        for i in range(n, len(s)):
            table.setdefault(s[i - n:i], Counter())[s[i]] += 1
    return table


def m10_model():
    # left: the 27 x 27 count table; right: what comes after "ja" with a memory of 2
    one, two = m10_build(1), m10_build(2)
    letters = list(".abcdefghijklmnopqrstuvwxyz")
    grid = np.array([[one.get(a, {}).get(b, 0) for b in letters] for a in letters])
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1, 1.2]})
    a.imshow(grid, cmap="Blues"); a.grid(False)
    a.set_xticks(range(27), letters, fontsize=8); a.set_yticks(range(27), letters, fontsize=8)
    a.set(xlabel="next letter", ylabel="this letter", title='1. The model: counts of what follows each letter\n("." marks the start and end of a name)')
    c = two["ja"]; total = sum(c.values()); top = c.most_common(8)
    b.bar([k if k != "." else "end" for k, _ in top], [v / total for _, v in top])
    b.set(ylabel="probability", title=f'2. With a memory of 2: what comes after "ja"?\n(from the {total} times "ja" appears in the names)')
    fig.tight_layout(); save(fig, "m10_model.png")


def m10_result():
    # the lab's "you built this" cell, with invent written inline
    import random
    n, table, rng, names = 3, m10_build(3), random.Random(0), set(bp.load_names())
    new = []
    while len(new) < 12:
        name, context = "", "." * n
        while True:
            counts = table[context]; letter = rng.choices(list(counts), weights=list(counts.values()))[0]
            if letter == ".":
                break
            name, context = name + letter, (context + letter)[-n:]
        if name not in names and len(name) > 2:
            new.append(name.capitalize())
    fig, ax = plt.subplots(figsize=(6, 4)); ax.axis("off"); ax.set_title(f"Names my model invented (memory of {n} letters)")
    for i, name in enumerate(new):
        ax.text(0.05 + 0.33 * (i % 3), 0.85 - 0.22 * (i // 3), name, fontsize=15, family="monospace")
    save(fig, "result_m10.png")
    return new


DRAWN_7 = [".######.", "......#.", ".....#..", "....#...", "...#....", "...#....", "...#....", "...#...."]


def m08_result():
    *_, net = m08_digits()
    px = np.array([1 if ch == "#" else 0 for row in DRAWN_7 for ch in row])
    probs = net.predict_proba([px])[0]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.5), gridspec_kw={"width_ratios": [1, 2]})
    a.imshow(px.reshape(8, 8), cmap="gray_r"); a.set_title("your drawing"); a.axis("off")
    b.bar(range(10), probs); b.set(xticks=range(10), ylim=(0, 1), xlabel="digit", ylabel="confidence")
    b.set_title(f"the network says {probs.argmax()} ({probs.max():.0%} sure)")
    save(fig, "result_m08.png")


# --- "you built this": each lab's final chart, made with the lab's own code, shown at the end of the lesson ---
def results():
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier

    temps = [18, 21, 19, 24, 22, 20, 23]
    fig, ax = plt.subplots(); ax.plot(range(1, 8), temps, marker="o")
    ax.set(title="A week of temperatures", xlabel="day of the week (1 to 7)", ylabel="temperature (°C)")
    save(fig, "result_m00.png")

    df = bp.load_penguins(dropna=True)
    fig, ax = plt.subplots()
    for s_, c, mk in zip(sorted(df.species.unique()), bp.PALETTE, bp.MARKERS):
        d = df[df.species == s_]; ax.scatter(d.bill_length_mm, d.bill_depth_mm, c=c, marker=mk, label=s_, alpha=0.8)
    ax.set(title="Bill length vs bill depth", xlabel="bill length (mm)", ylabel="bill depth (mm)"); ax.legend(title="species")
    save(fig, "result_m01.png")

    X, y = df[bp.PENGUIN_FEATURES], df["species"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0)
    preds = KNeighborsClassifier(n_neighbors=5).fit(Xtr, ytr).predict(Xte)
    fig, ax = plt.subplots()
    for s_, c, mk in zip(sorted(y.unique()), bp.PALETTE, bp.MARKERS):
        d = Xte[preds == s_]; ax.scatter(d.bill_length_mm, d.flipper_length_mm, c=c, marker=mk, label=f"guessed {s_}")
    w = Xte[preds != yte]
    ax.scatter(w.bill_length_mm, w.flipper_length_mm, s=200, facecolors="none", edgecolors=INK, label="wrong guess")
    ax.set(title="Model guesses on the test penguins", xlabel="bill length (mm)", ylabel="flipper length (mm)"); ax.legend()
    save(fig, "result_m02.png")

    x, y3 = bp.make_line_data(); w_, b_, hist = 0.0, 0.0, []
    for _ in range(1000):
        e = (w_ * x + b_) - y3; w_, b_ = w_ - 0.02 * 2 * (e * x).mean(), b_ - 0.02 * 2 * e.mean(); hist.append((w_, b_))
    fig, ax = plt.subplots(); ax.scatter(x, y3, color="grey", label="data")
    for st, c, ls in zip([0, 10, 50, 999], bp.PALETTE[1:], [":", "-.", "--", "-"]):
        ax.plot(x, hist[st][0] * x + hist[st][1], color=c, linestyle=ls, label=f"step {st}")
    ax.set(title="A line fitting itself to data", xlabel="x", ylabel="y"); ax.legend()
    save(fig, "result_m03.png")

    two = df[df.species.isin(["Adelie", "Chinstrap"])]
    X2, y2 = two[["bill_length_mm", "bill_depth_mm"]], two.species
    fig, ax = plt.subplots(); bp.plot_boundary(LogisticRegression().fit(X2, y2), X2, y2, ax=ax)
    ax.set_title("Where the model draws the line between Adelie and Chinstrap")
    save(fig, "result_m04.png")

    _, _, degrees, tr, va = m05_data(); best = degrees[int(np.argmin(va))]
    fig, ax = plt.subplots()
    ax.plot(degrees, tr, marker="o", label="training error"); ax.plot(degrees, va, marker="s", linestyle="--", label="validation error")
    ax.axvline(best, color="grey", linestyle=":", label=f"chosen: degree {best}")
    ax.set(yscale="log", title="Catching a model memorising", xlabel="degree (how bendy the curve is)", ylabel="mean squared error (log scale)"); ax.legend()
    save(fig, "result_m05.png")

    from sklearn.tree import DecisionTreeClassifier, plot_tree
    tree = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xtr, ytr)
    fig, ax = plt.subplots(figsize=(10, 5))
    plot_tree(tree, feature_names=bp.PENGUIN_FEATURES, class_names=list(tree.classes_), impurity=False, ax=ax)
    ax.set_title(f"A penguin species tree (test accuracy {tree.score(Xte, yte):.2f})")
    save(fig, "result_m06.png")

    Xf7, yf7, Xv7, yv7, _, net = m07_circles()
    fig, ax = plt.subplots(); bp.plot_boundary(net, Xf7, yf7, ax=ax)
    ax.set_title(f"A network with 8 hidden neurons (validation {net.score(Xv7, yv7):.2f})")
    save(fig, "result_m07.png")


def project_result():
    # an example poster, from the project notebook's starter model (not the best one: students should beat it)
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from blueprnt.plots import poster_figure
    df = bp.load_penguins().dropna()
    rest, test = train_test_split(df, test_size=0.25, random_state=0, stratify=df["species"])
    train, _ = train_test_split(rest, test_size=0.25, random_state=0, stratify=rest["species"])
    f = ["body_mass_g", "flipper_length_mm"]
    preds = KNeighborsClassifier(5).fit(train[f], train["sex"]).predict(test[f])
    right = preds == test["sex"]
    groups = {s: round(float(right[test["species"] == s].mean()), 2) for s in sorted(test["species"].unique())}
    plan = {"client": "A penguin field team", "question": "Can body mass and flipper length tell male and female penguins apart, so the team can skip the blood test?",
            "rule": "I'd let the team use it only if it's right at least 0.8 of the time for every species.", "min_score": 0.8}
    card = {"name": "Example: the starter model", "trained_on": f"{len(train)} penguins from three islands, measured 2007 to 2009",
            "works_worst_for": f"Adelie, at {groups['Adelie']:.2f}", "verdict": "use it only for some groups",
            "why": "Adelie is below my rule. Chinstrap passes, but with only 17 test penguins, one more mistake would drop it to 0.76."}
    save(poster_figure(plan, card, right.mean(), 1, groups), "result_mproject.png")


if __name__ == "__main__":
    for f in (line_fit, boundary, digit, text, m00_cell, m01_table, m02_knn, m03_downhill, m04_boundary, m05_overfit, m06_forest, m07_network, m08_pixels, m08_result, m09_gap, m09_result, m10_model, m10_result, project_result, results):
        f()
