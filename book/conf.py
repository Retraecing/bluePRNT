# sphinx cfg for mlblueprnt.org
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "bluePRNT"
author = "bluePRNT contributors"
copyright = "bluePRNT contributors. Code MIT, content CC BY 4.0"
html_baseurl = "https://mlblueprnt.org/"
html_title = "bluePRNT"
html_logo = "_static/logo.svg"  # the bluePRNT() wordmark, drawn by scripts/make_logo.py
html_favicon = "_static/favicon.svg"


extensions = [
    "myst_nb",
    "jupyterlite_sphinx",
    "sphinx_reredirects",
    "sphinx.ext.githubpages",  # writes .nojekyll + CNAME from html_baseurl
    "quiz",
    "course",
]
exclude_patterns = ["_build", "_ext", "jupyter_lite_config.json", "jupyter-lite.json", "**/.ipynb_checkpoints", "_contents", ".labs", "_snippets", "_extra"]
nb_execution_mode = "off"  # notebooks run in ci via nbmake, not at build

myst_enable_extensions = ["colon_fence", "deflist", "attrs_block", "attrs_inline", "substitution", "html_image"]
myst_heading_anchors = 3

# anon form links. replace with real urls once forms exist (see forms/README.md)
FORMS = {
    "finished": "https://tally.so/r/FORM_FINISHED",
    "question": "https://tally.so/r/FORM_QUESTION",
    "project": "https://tally.so/r/FORM_PROJECT",
}

# --- theme ---
html_theme = "sphinx_book_theme"
html_static_path = ["_static"]
html_extra_path = ["_extra"]  # 404.html, copied as is to the site root
html_css_files = ["blueprnt.css"]
html_js_files = ["quiz.js", "progress.js", "sidebar.js", "tools.js"]
templates_path = ["_templates"]
html_context = {"default_mode": "light"}  # one static paper theme; the switch is hidden in css
html_theme_options = {
    "pygments_light_style": "xcode",  # one code palette on the paper theme: ink text, cobalt keywords
    "pygments_dark_style": "xcode",
    # header kept to search + theme toggle: download/fullscreen/repo buttons were noise for learners
    "use_download_button": False,
    "use_fullscreen_button": False,
    "home_page_in_toc": False,  # the logo already links home
    "show_navbar_depth": 1,
    "footer_content_items": ["bp-footer.html"],  # replaces author + copyright with the site footer
}
html_last_updated_fmt = None

# --- jupyterlite: self-hosted pyodide + local wheels (scripts/build_lite_assets.py) ---
jupyterlite_config = "jupyter_lite_config.json"
jupyterlite_dir = str(Path(__file__).parent)
# doit db outliving a deleted lite/ -> build skips the pyodide addon (no pyodideUrl, labs open on "No Kernel")
if not (Path(__file__).parent / "_build" / "html" / "lite").exists():
    (Path(__file__).parent / ".jupyterlite.doit.db").unlink(missing_ok=True)
from course import LABS, REVIEWED, stage_labs  # noqa: E402

html_context["reviewed"] = REVIEWED

stage_labs(Path(__file__).parent / ".labs")  # git-ignored; jupyterlite-sphinx wipes _contents itself
jupyterlite_contents = [f".labs/{LABS}"]  # copied in under its own name; lesson links are rewritten to lite/notebooks/index.html?path=<LABS>/NN_lab.ipynb
replite_show_banner = False
replite_auto_execute = False  # code lands in the editable prompt; learner edits, then shift+enter runs it
replite_prompt_cell_position = "top"  # code box on top, results underneath: same shape as a notebook cell

# --- short links: mlblueprnt.org/<key> ---
redirects = {
    "start/index": "../index.html",
    "start-here": "placement.html",  # the old start page: the home page does its job now
    "coming-soon": "project/brief.html",  # every module is written now; old links land on the project
    "project/index": "../project/brief.html",
    "teachers/index": "../teachers.html",
    "verify/index": "../verify.html",
    **{f"m{i:02d}/index": f"../modules/{i:02d}/index.html" for i in range(11)},
    # form links go via these pages so the real urls live only in FORMS
    **{f"forms/finished-m{i:02d}/index": f"{FORMS['finished']}?module={i:02d}" for i in range(11)},
    "forms/finished-project/index": f"{FORMS['finished']}?module=project",
    "forms/question/index": FORMS["question"],
    "forms/project/index": FORMS["project"],
}


def setup(app):
    # jupyterlite-sphinx always adds a google fonts css; drop it (no 3rd-party reqs)
    app.registry.css_files[:] = [c for c in app.registry.css_files if "googleapis" not in c[0]]
    app.connect("html-page-context", fix_lite_paths)


def fix_lite_paths(app, pagename, templatename, ctx, doctree):
    # jupyterlite-sphinx builds iframe urls w/ os.path.relpath -> "..\..\lite" on windows (js eats the "\")
    if "body" in ctx:
        ctx["body"] = re.sub(r"(?:\.\.\\)+lite", lambda m: m.group().replace("\\", "/"), ctx["body"])
