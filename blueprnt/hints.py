# plain-language help under python errors learners hit by running cells out of order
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
        # ret the normal traceback + the hint as its last line: jupyterlite's kernel only shows what's returned
        stb = shell.InteractiveTB.structured_traceback(etype, value, tb, tb_offset=tb_offset)
        return stb + ["", name_error_hint(getattr(value, "name", None) or str(value))]

    ip.set_custom_exc((NameError,), on_name_error)
