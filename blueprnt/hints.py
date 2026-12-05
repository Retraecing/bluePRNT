# plain-language help under python errors learners hit by running cells out of order
import textwrap

def name_error_hint(name):
    if name == "bp":
        return "👉 the course helpers aren't loaded. run the first code cell at the top (it prints \"ready\"), then this one again."
    return (f"👉 `{name}` hasn't been made yet. Python only remembers cells that have run since this page was opened, "
            "so a cell above this one hasn't run yet (or the page was reloaded, which makes Python forget everything). "
            "Fix: click this cell, choose Run > Run All Above Selected Cell, then run this cell again.")


def install():
    # show the normal error, then the hint. no-op outside ipython (scripts, tests)
    try:
        from IPython import get_ipython
    except ImportError:
        return
    ip = get_ipython()
    if ip is None:
        return

    def on_name_error(shell, etype, value, tb, tb_offset=None):
        # ipython ignores the return value here, so show it ourselves: the normal traceback + the hint as its last line.
        # _showtraceback is the per-kernel display hook (jupyterlite, ipykernel and the terminal each define it)
        stb = shell.InteractiveTB.structured_traceback(etype, value, tb, tb_offset=tb_offset)
        hint = textwrap.fill(name_error_hint(getattr(value, "name", None) or str(value)), 64)  # error boxes don't wrap
        stb = stb + ["", hint]
        shell._showtraceback(etype, value, stb)
        return stb

    ip.set_custom_exc((NameError,), on_name_error)
