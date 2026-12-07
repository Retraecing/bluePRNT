import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "bluePRNT"
author = "bluePRNT contributors"
copyright = "bluePRNT contributors. Code MIT, content CC BY 4.0"
html_baseurl = "https://mlblueprnt.org/"
html_title = "bluePRNT"
html_logo = "_static/logo.svg"
html_favicon = "_static/favicon.svg"


extensions = [
    "myst_nb",
    "jupyterlite_sphinx",
    "sphinx_reredirects",
    "sphinx.ext.githubpages",
    "quiz",
    "course",
]
exclude_patterns = ["_build", "_ext", "jupyter_lite_config.json", "jupyter-lite.json", "**/.ipynb_checkpoints", "_contents", ".labs", "_snippets", "_extra"]
nb_execution_mode = "off"

myst_enable_extensions = ["colon_fence", "deflist", "attrs_block", "attrs_inline", "substitution", "html_image"]
myst_heading_anchors = 3

FORMS = {
    "finished": "https://tally.so/r/aO6dyB",
    "question": "https://tally.so/r/e56RPe",  # "ask a question"
}

# --- theme ---
html_theme = "sphinx_book_theme"
html_static_path = ["_static"]
html_extra_path = ["_extra"]
html_css_files = ["blueprnt.css"]
html_js_files = ["quiz.js", "progress.js", "sidebar.js", "tools.js"]
templates_path = ["_templates"]
html_context = {"default_mode": "light"}
html_theme_options = {
    "pygments_light_style": "xcode",
    "pygments_dark_style": "xcode",
    "use_download_button": False,
    "use_fullscreen_button": False,
    "home_page_in_toc": False,
    "show_navbar_depth": 1,
    "footer_content_items": ["bp-footer.html"],
}
html_last_updated_fmt = None

jupyterlite_config = "jupyter_lite_config.json"
jupyterlite_dir = str(Path(__file__).parent)
if not (Path(__file__).parent / "_build" / "html" / "lite").exists():
    (Path(__file__).parent / ".jupyterlite.doit.db").unlink(missing_ok=True)
from course import LABS, REVIEWED, stage_labs  # noqa: E402

html_context["reviewed"] = REVIEWED

stage_labs(Path(__file__).parent / ".labs")
jupyterlite_contents = [f".labs/{LABS}"]
replite_show_banner = False
replite_auto_execute = False
replite_prompt_cell_position = "top"

redirects = {
    "start/index": "../index.html",
    "start-here": "placement.html",
    "coming-soon": "project/brief.html",
    "project/index": "../project/brief.html",
    "teachers/index": "../teachers.html",
    "verify/index": "../verify.html",
    **{f"m{i:02d}/index": f"../modules/{i:02d}/index.html" for i in range(11)},
    **{f"forms/finished-m{i:02d}/index": f"{FORMS['finished']}?module={i:02d}" for i in range(11)},
    "forms/finished-project/index": f"{FORMS['finished']}?module=project",
    "forms/question/index": FORMS["question"],
}


def setup(app):
    app.registry.css_files[:] = [c for c in app.registry.css_files if "googleapis" not in c[0]]
    app.connect("html-page-context", fix_lite_paths)


def fix_lite_paths(app, pagename, templatename, ctx, doctree):
    if "body" in ctx:
        ctx["body"] = re.sub(r"(?:\.\.\\)+lite", lambda m: m.group().replace("\\", "/"), ctx["body"])
