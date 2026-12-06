# plot helpers: colorblind-safe palette (okabe-ito) + distinct markers so color is never the only cue
PALETTE = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#F0E442", "#000000"]
MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]


def style():
    # apply course defaults to matplotlib
    import matplotlib.pyplot as plt
    from cycler import cycler

    plt.rcParams.update({
        "axes.prop_cycle": cycler(color=PALETTE),
        "figure.figsize": (6, 4),
        "figure.dpi": 100,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "font.size": 11,
    })


def save_figure(fig, filename):
    # save png next to the notebook + show a one-click download link (data url: no server, works offline)
    import io

    fig.savefig(filename, dpi=150, bbox_inches="tight")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    return _offer(filename, buf.getvalue(), "image/png")


def save_text(text, filename):
    # same as save_figure, for plain text (eg the m09 dataset card as markdown)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return _offer(filename, text.encode("utf-8"), "text/markdown")


def _offer(filename, data, mime):
    import base64
    from html import escape

    href = f"data:{mime};base64," + base64.b64encode(data).decode()
    try:
        from IPython.display import HTML, display
        display(HTML(f'<a download="{escape(filename)}" href="{href}">Download {escape(filename)}</a>'))
    except ImportError:  # plain python: the file is saved, nothing to click
        pass
    print(f"saved {filename}.")  # no return: a returned name would echo under the cell


def _axis_label(name):
    # "bill_length_mm" -> "bill length (mm)"
    name = str(name)
    return name[:-3].replace("_", " ") + " (mm)" if name.endswith("_mm") else name.replace("_", " ")


def plot_boundary(model, X, y, ax=None):
    # shade each class region of a fitted 2-feature classifier, draw the boundary, scatter the points. ret ax
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    ax = ax or plt.subplots()[1]
    xs = np.asarray(X, dtype=float)
    lo, hi = xs.min(0), xs.max(0)
    pad = (hi - lo) * 0.05
    g0, g1 = np.meshgrid(np.linspace(lo[0] - pad[0], hi[0] + pad[0], 200), np.linspace(lo[1] - pad[1], hi[1] + pad[1], 200))
    grid = np.c_[g0.ravel(), g1.ravel()]
    if hasattr(X, "columns"):
        grid = pd.DataFrame(grid, columns=X.columns)  # keep feature names so sklearn doesn't warn
    classes = list(model.classes_)
    z = pd.Series(model.predict(grid)).map({c: i for i, c in enumerate(classes)}).to_numpy(float).reshape(g0.shape)
    n = len(classes)
    ax.contourf(g0, g1, z, levels=np.arange(n + 1) - 0.5, colors=PALETTE[:n], alpha=0.12)
    ax.contour(g0, g1, z, levels=np.arange(n - 1) + 0.5, colors=plt.rcParams["text.color"], linewidths=1)  # ink follows the theme (black in labs)
    labels = np.asarray(y)
    for i, c in enumerate(classes):
        m = labels == c
        ax.scatter(xs[m, 0], xs[m, 1], c=PALETTE[i], marker=MARKERS[i], label=str(c), edgecolors=plt.rcParams["axes.facecolor"], linewidths=0.4)
    if hasattr(X, "columns"):
        ax.set_xlabel(_axis_label(X.columns[0]))
        ax.set_ylabel(_axis_label(X.columns[1]))
    ax.legend()
    return ax
