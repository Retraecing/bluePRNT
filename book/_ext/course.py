# course map from the home table (book/index.md is the one source for stage, week, outcome, status)
# adds to each module page: a "where am i" breadcrumb, the outcome in the at-a-glance box,
# and on unwritten modules the outcome + a way back.
import re
from pathlib import Path
from urllib.parse import unquote

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

ROW = re.compile(r'<tr(?: class="later")?><td class="wk">(\d+)</td><td><a href="([^"]+)">(?:<span class="num">(\d\d)</span>)?'
                 r'([^<]+)</a></td><td>([^<]+)</td><td class="st">(\w*)')


def load(src):
    # ret [{id, title, stage, stage_no, outcome, ready, href}] in course order
    mods, stage, no = [], None, 0
    for line in src.splitlines():
        if m := re.search(r'<tr class="stage"><th[^>]*>([^<]+)</th>', line):
            stage, no = m[1], no + 1
        elif m := ROW.search(line):
            mods.append({"id": m[3] or "project", "title": m[4], "stage": stage, "stage_no": no, "outcome": m[5],
                         "ready": m[6] == "Ready", "href": m[2]})
    return mods


def labs_folder():
    # labs are served from a folder named after their content: jupyterlite keeps a learner's saved copy per path,
    # so a new folder whenever any notebook changes means everyone opens the updated lab (old copies stay under File > Open)
    import hashlib
    nbs = sorted((Path(__file__).parents[2] / "notebooks").glob("*.ipynb"))
    h = hashlib.sha256(b"".join(p.read_bytes() for p in nbs)).hexdigest()[:6]
    return f"labs-{h}", nbs


LABS, _NBS = labs_folder()


def stage_labs(contents_dir):
    # copy the notebooks into jupyterlite's contents under LABS (book/_contents is git-ignored, rebuilt every time)
    import shutil
    shutil.rmtree(contents_dir, ignore_errors=True)
    (contents_dir / LABS).mkdir(parents=True)
    for p in _NBS:
        shutil.copy2(p, contents_dir / LABS / p.name)


MODS = load((Path(__file__).parents[1] / "index.md").read_text(encoding="utf-8"))
assert len(MODS) == 12 and MODS[0]["id"] == "00" and MODS[-1]["id"] == "project", "home course table changed shape"
STAGES = max(m["stage_no"] for m in MODS)


def static_code(src):
    code = highlight(src, PythonLexer(), HtmlFormatter(nowrap=True))
    return (f'<div class="highlight-python notranslate try-code"><div class="highlight"><pre>{code}</pre></div></div>'
            '<p class="lab-note">Start the console below to run this code and change it. Running code works best on a laptop or Chromebook.</p>')


def first_use():
    # ret {term: module id} for the first ready module whose lesson links the term
    seen = {}
    for m in MODS:
        if m["ready"]:
            src = (Path(__file__).parents[1] / m["href"].replace(".html", ".md")).read_text(encoding="utf-8")
            for text, target in re.findall(r"\{term\}`([^`<]+?)(?:\s*<([^>]+)>)?`", src):
                seen.setdefault((target or text).strip().lower(), m["id"])
    return seen


def glossary(body):
    seen, letters = first_use(), {}

    def dt(x):
        tid, term = x[1], x[2]
        letters.setdefault(term[0].upper(), tid)
        mid = seen.get(term.strip().lower())
        intro = f'<p class="introduced">Introduced in <a href="modules/{mid}/index.html">Module {mid}</a></p>' if mid else ""
        return x[0] + intro
    body = re.sub(r'<dt id="([^"]+)">([^<]+)<a.*?</dt><dd>', dt, body)
    jump = "".join(f'<a href="#{t}">{c}</a>' for c, t in letters.items())
    return body.replace('<dl class="', f'<nav class="az" aria-label="Jump to letter">{jump}</nav><dl class="', 1)


RESULT_ALT = {
    "00": "A line chart of 7 daily temperatures, day 1 to 7, between 18 and 24 degrees, one dot per day.",
    "01": "A scatter plot of bill length against bill depth for every penguin; Adelie, Chinstrap and Gentoo each form their own cluster, with a different colour and marker shape.",
    "02": "A scatter plot of the test penguins by bill length and flipper length, marked by the species the model guessed, with rings around the few wrong guesses.",
    "03": "Forty points rising from left to right, with four lines: a flat dotted line at step 0, steeper lines at steps 10 and 50, and a solid line through the middle of the points at step 999.",
    "05": "Training error and validation error against curve bendiness from 1 to 12: training error keeps falling, validation error is lowest at degree 3 and higher for every bendier curve, and a dotted line marks degree 3 as chosen.",
    "06": "A decision tree drawn as boxes and arrows: the first question is flipper length at most 206.5 mm, then bill length on the left and bill depth on the right, ending in four leaves labelled Adelie, Chinstrap, Gentoo and Chinstrap, with test accuracy 0.98 in the title.",
    "07": "Two rings of points, an inner ring and an outer ring, with a closed, many-sided boundary drawn around the inner ring by a network with 8 hidden neurons, and validation accuracy 1.00 in the title.",
    "08": "A handwritten 7 drawn as an 8 by 8 grid of black squares, next to a bar chart of the network's confidence for each digit from 0 to 9. The bar for 7 is tallest at about 0.83, with small bars for 2, 3 and 5, and the title says the network says 7, 83% sure.",
    "09": "A bar chart titled Who does the model work for, with two bars for each species. Trained on two islands, the model scores about 0.82 for Adelie, 0.85 for Chinstrap and 0.47 for Gentoo. Trained on all three islands, it scores about 0.82, 0.80 and 0.86.",
    "10": "A list of twelve made-up names under the title Names my model invented, memory of 3 letters: Rohamza, Amie, Chael, Aler, Kimberto, Suzanna, Dorent, Rendan, Kurtina, Geranthonda, Han and Frey.",
    "project": "An example verdict poster. On the left: the model's name, who it is for, the question, the rule set before testing (at least 0.8 for every species), what it was trained on, which group it works worst for, and the verdict, use it only for some groups. On the right, a bar chart of the test score for each species, with a dashed line at 0.8: Adelie is below the line and marked below rule, Chinstrap and Gentoo are above it.",
    "04": "Adelie and Chinstrap penguins plotted by bill length and depth, with the area on each side of a slanted boundary line shaded in that species' colour.",
}


CODE = ('<div class="code-item"><label>Completion code from the last cell of the lab <input type="text" class="code-input" data-item="lab" placeholder="BP-{tag}-XXXX-XX" autocomplete="off" spellcheck="false" maxlength="20"></label><span class="code-msg" aria-live="polite"></span></div>')
REVIEWED = "December 2026"  # shortcut: one date for every module, make it per-module once they're revised separately
# what counts towards finishing (syllabus "Finishing the course"); the checklist ticks are kept by progress.js
PARTS = ('<p class="parts"><strong>Required:</strong> the lesson, the guided lab and Check yourself. '
         '<strong>Optional:</strong> the experiment, the Challenge and Go deeper.</p>')
CHECKLIST = ('<fieldset class="handin"><legend>All three finish this module.</legend>'
             + CODE +
             '<label><input type="checkbox" data-item="built"> I saved the lab and what I built (File &gt; Download, and the image at the end)</label>'
             '<label><input type="checkbox" data-item="quiz" disabled> Check yourself: every answer right (this ticks itself)</label></fieldset>')


def marks(mid, time):
    # home course map: which parts of a module are done on this device (progress.js fills in the states)
    parts = [("lab", "Lab code"), ("quiz", "Quiz"), ("built", "Saved")] if mid != "project" else [("lab", "Code"), ("handed", "Handed in")]
    items = "".join(f'<li data-part="{k}">{label}<span class="visually-hidden">: not done</span></li>' for k, label in parts)
    return f'<td class="st" data-module="{mid}"><span class="t">{time}</span><ul class="marks" aria-label="Your progress">{items}</ul></td>'


def assignment(x):
    # the lab and experiment sections become assignment panels, with their time and what they ask for up top
    kind, head, body = x[1], x[2], x[3]
    mins = re.search(r" Allow about (\d+) minutes\.", body)
    body = body.replace(mins[0], "", 1) if mins else body
    t = f"about {mins[1]} minutes" if mins else ""
    meta = (f"Required · {t} · checks your work as you go and ends with your completion code" if kind == "lab"
            else f"Optional · {t} · predict, run, then explain what happened")
    status = '<p class="code-status"></p>' if kind == "lab" else ""
    return f'<section class="assignment {kind}" {head}<p class="assignment-meta">{meta}</p>{body}{status}</section>'


def up_next(m, root):
    i = MODS.index(m)
    if i + 1 >= len(MODS):
        return ""
    n = MODS[i + 1]
    num = f"{n['id']} " if n["id"] != "project" else ""
    return (f'<a class="up-next" href="{root}{n["href"]}"><span class="up-next-title">Up next: {num}{n["title"]}</span>'
            f'<span class="up-next-desc">{n["outcome"]}</span></a>')


def result_fig(mid, root):
    return (f'<figure class="result"><img src="{root}_static/fig/result_m{mid}.png" alt="{RESULT_ALT[mid]}">'
            '<figcaption>What yours should look like. Your numbers may differ a little if you changed the code.</figcaption></figure>')


def crumb(m, root):
    pos = f"Module {m['id']} of 11" if m["id"] != "project" else "Final project"
    return (f'<nav class="kicker" aria-label="Breadcrumb"><a href="{root}index.html#the-course">Course</a>'
            f'<span>Stage {m["stage_no"]} of {STAGES}: {m["stage"]}</span><span>{pos}</span></nav>')


def page(app, pagename, templatename, ctx, doctree):
    if "body" not in ctx:
        return
    root = "../" * pagename.count("/")
    m = next((m for m in MODS if m["href"] == pagename + ".html"), None)
    if m:
        body = ctx["body"].replace("<h1", crumb(m, root) + "<h1", 1)
        body = re.sub(r"<h1>(\d\d) ", r'<h1><span class="mod-num">\1</span> ', body, count=1)  # chapter number, set apart
        goal = f'<p class="goal"><strong>By the end, you can:</strong> {m["outcome"]}</p>'
        if m["id"] != "project":
            goal += PARTS
        goal += f'<p class="reviewed">Last reviewed {REVIEWED}</p>'
        if m["ready"]:  # goal goes first in the at-a-glance box
            body = re.sub(r'(<div class="at-a-glance admonition">\s*<p class="admonition-title">[^<]*</p>)',
                          lambda x: x[1] + goal, body, count=1)
        else:
            body = body.replace("</h1>", "</h1>" + goal, 1)
        if m["ready"]:  # you built this: show what the lab's final chart looks like (scripts/make_figures.py results())
            body = re.sub(r'(<section id="you-built-this">.*?</p>)', lambda x: x[1] + result_fig(m["id"], root), body, count=1, flags=re.S)
        body = body.replace('<label><input type="checkbox"> I finished this module</label>', CHECKLIST.replace("{tag}", m["id"]))
        body = re.sub(r'<section (id="(lab|experiment)-[^"]*">\s*<span[^>]*></span><h3>.*?</h3>)(.*?)</section>',
                      lambda x: assignment((None, x[2], x[1], x[3])), body, flags=re.S)
        # the next step leaves the hand-in box and becomes its own card
        body = re.sub(r'\s*<p><a class="start-button" href="[^"]+">Next: [^<]+</a></p>\s*</div>', lambda x: "</div>" + up_next(m, root), body, count=1)
        ctx["body"] = body
    ctx["body"] = re.sub(r"\?path=((?:\d\d_(?:lab|experiment)|project_\w+)\.ipynb)", rf"?path={LABS}/\1", ctx["body"])
    # try-it: show the console's starter code as a plain block, readable before (or without) starting python
    ctx["body"] = re.sub(r'<div[^>]*?class="jupyterlite_sphinx_iframe_container".*?&code=([^&\']*)',
                         lambda x: static_code(unquote(x[1])) + x[0], ctx["body"], flags=re.S)
    if pagename == "index":
        ctx["body"] = re.sub(r'<td class="st">Ready <span class="t">([^<]+)</span>(?: <span class="done-mark" data-module="(\d\d)"></span>)?</td>',
                             lambda x: marks(x[2] or "project", x[1]), ctx["body"])
    if pagename == "glossary":
        ctx["body"] = glossary(ctx["body"])


def setup(app):
    app.connect("html-page-context", page)
    # these pages are built from other files (home table, lesson sources), so never trust the incremental cache
    app.connect("env-get-outdated", lambda *a: ["glossary", *(m["href"][:-5] for m in MODS)])
    return {"parallel_read_safe": True}
