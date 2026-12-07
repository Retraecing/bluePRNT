from .data import load_penguins, load_names, make_line_data, PENGUIN_FEATURES
from .plots import PALETTE, MARKERS, style, save_figure, save_text, save_poster, plot_boundary
from .checks import *  # noqa: F401,F403
from .checks import __all__ as _checks
from . import hints as _hints

_hints.install()

__version__ = "0.11.0"
__all__ = ["load_penguins", "load_names", "make_line_data", "PENGUIN_FEATURES", "PALETTE", "MARKERS", "style", "save_figure", "save_text", "save_poster", "plot_boundary", *_checks]
