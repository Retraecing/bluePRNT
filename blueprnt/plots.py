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
    # save png next to the notebook; in jupyterlite it lands in the file browser
    fig.savefig(filename, dpi=150, bbox_inches="tight")
    print(f"saved {filename}. find it in the file browser on the left, then right-click > download.")
    return filename
