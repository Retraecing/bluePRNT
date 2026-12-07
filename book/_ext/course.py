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
CHECKLIST = ('<fieldset class="handin"><legend>All three finish this module.</legend>'
             + CODE +
             '<label><input type="checkbox" data-item="built"> I saved the lab and what I built (File &gt; Download, and the image at the end)</label>'
             '<label><input type="checkbox" data-item="quiz" disabled> Check yourself: every answer right (this ticks itself)</label>'
             '<p class="handin-code" hidden>Your hand-in code, for the lab and Check yourself: <code></code><br>Give this one to your teacher.</p></fieldset>')


def rail(m, body):
    # the module's steps, in order, linked to their sections. progress.js marks done steps and the one in view
    if m["id"] == "project":
        steps = [("the-idea", "The idea", "", ""), ("are-you-ready", "Ready?", "", ""), ("choose-a-brief", "Choose a brief", "", ""),
                 ("how-it-s-graded", "Grading", "", ""), ("hand-in-your-project", "Hand in", "", "handin")]
    else:
        lab = re.search(r'<section class="assignment lab" id="([^"]+)">.*?<p class="assignment-meta">Required · about (\d+) minutes', body, re.S)
        exp = re.search(r'<section class="assignment experiment" id="([^"]+)">.*?<p class="assignment-meta">Optional · about (\d+) minutes', body, re.S)
        steps = [("learn", "Learn", "", ""), ("try-it", "Try it", "", ""),
                 (lab[1], "Lab", f"{lab[2]} min", "lab") if lab else None,
                 (exp[1], "Experiment", "Optional", "") if exp else None,
                 ("check-yourself", "Check", "", "quiz"), ("wrap-up", "Wrap up", "", ""), ("hand-in-this-module", "Hand in", "", "handin")]
    items = "".join(f'<li{f" data-step={chr(34)}{k}{chr(34)}" if k else ""}><a href="#{sid}"><span class="step-name">{name}</span>'
                    f'{f"<span class={chr(34)}step-sub{chr(34)}>{sub}</span>" if sub else ""}</a></li>'
                    for sid, name, sub, k in filter(None, steps) if f'id="{sid}"' in body)
    return f'<nav class="step-rail" aria-label="Steps in this module"><ol>{items}</ol></nav>'


def header(m, body):
    # the at-a-glance box becomes the module's header: what you'll be able to do, what you'll build, the facts, then the steps
    box = re.search(r'<div class="at-a-glance admonition">\s*<p class="admonition-title">[^<]*</p>(.*?)</div>', body, re.S)
    if not box:
        return body
    paras = re.findall(r"<p>.*?</p>", box[1], re.S)
    meta = next((x for x in paras if "Time:" in x), "").replace("<p>", '<p class="module-meta">', 1)
    build = next((x for x in paras if "build:" in x), "").replace("<p>", '<p class="module-build">', 1)
    goal = m["outcome"][0].lower() + m["outcome"][1:]
    intro = f'<div class="module-intro"><p class="goal">By the end, you can {goal}</p>{build}{meta}</div>'
    return body.replace(box[0], intro + rail(m, body), 1)


def marks(mid, time):
    # home course map: which parts of a module are done on this device (progress.js fills in the states)
    parts = [("lab", "Lab code"), ("quiz", "Quiz"), ("built", "Saved")] if mid != "project" else [("lab", "Code"), ("handed", "Handed in")]
    items = "".join(f'<li data-part="{k}">{label}<span class="visually-hidden">: not done</span></li>' for k, label in parts)
    return f'<td class="st" data-module="{mid}"><span class="t">{time}</span><ul class="marks" aria-label="Your progress">{items}</ul></td>'


# how many checks each lab has, read from the helpers (blueprnt/checks.py MODULE_CHECKS) so the two can't drift
CHECKS = {k: len(re.findall(r'"check_\w+"', v)) for k, v in re.findall(
    r'^    "(\d\d|project)": \[(.*?)\],$', (Path(__file__).parents[2] / "blueprnt" / "checks.py").read_text(encoding="utf-8"), re.M)}
assert len(CHECKS) == 12 and all(CHECKS.values()), CHECKS


def assignment(x, mid):
    # the lab and experiment sections become assignment panels, with their time and what they ask for up top
    kind, head, body = x[1], x[2], x[3]
    mins = re.search(r" Allow about (\d+) minutes\.", body)
    body = body.replace(mins[0], "", 1) if mins else body
    t = f"about {mins[1]} minutes" if mins else ""
    meta = (f"Required · {t} · {CHECKS.get(mid, '')} checks, then your completion code" if kind == "lab"
            else f"Optional · {t} · predict, run, then explain what happened")
    status = '<p class="code-status"></p>' if kind == "lab" else ""
    head = head.replace("Lab (guided) – ", "Lab: ", 1).replace("Experiment (open-ended) – ", "Experiment: ", 1)
    return f'<section class="assignment {kind}" {head}<p class="assignment-meta">{meta}</p>{body}{status}</section>'


# for teachers, collapsed under each lesson: what to watch for, one question for the class, what a good experiment write-up shows
# (watch for, ask the class, look for). the project has the rubric instead
TEACHER = {
    "00": (["Mixing up <code>=</code> (store a value) and <code>==</code> (compare two values).",
            "Printing a result inside a function instead of returning it, so the next line gets <code>None</code>."],
           "An error message is Python telling you what it expected. Which error today told you the most, and how?",
           "The error's name and line for each broken piece, and the fix explained in their own words, not just code that now runs."),
    "01": (["Dropping every row with a missing value without first counting how many rows that removes.",
            "Charts with no axis labels or units, which can't be read without the code."],
           "We left out penguins with missing measurements. Which penguins might that remove, and could it change our answers?",
           "A prediction written before running, a choice backed by the scores, and a note on why units matter when two measurements are combined."),
    "02": (["Scoring the model on its training data and reading 100% as a great model.",
            "Thinking a bigger k is always better, or always worse."],
           "Why isn't a model that's 100% right on its training data good news on its own?",
           "The gap between training and test accuracy at small k, and how much one lucky split moved the score."),
    "03": (["A sign slip in the update: adding the gradient instead of subtracting it, so the loss climbs.",
            "Thinking a bigger learning rate is always faster."],
           "How is gradient descent like walking down a hill in fog? Where does the comparison break down?",
           "The three loss curves linked to step size (slow, steady, blowing up), and which rate they'd pick and why."),
    "04": (["Reading the sigmoid's output as a certain answer rather than a probability.",
            "Thinking a straight line can always separate the groups if it trains for longer."],
           "The model says 0.51 for one penguin and 0.99 for another. Should we treat those two guesses the same way?",
           "That overlap caps how well any straight line can do, and that more data doesn't remove overlap."),
    "05": (["Using the test set to choose between models, so the test score is no longer a fair test.",
            "Judging a model by accuracy alone when one group is rare."],
           "If you try 200 models and report the best test score, what have you actually measured?",
           "Why the winning model fails on fresh data, linked to how many models were tried, not only the numbers."),
    "06": (["Thinking a deeper tree is always a better tree.",
            "Reading Gini impurity as accuracy: lower Gini means purer groups, not more right answers."],
           "Why would a vote of many shaky trees be steadier than one careful tree?",
           "The spread of 20 single trees compared with 20 forests, with numbers, and a reason averaging narrows it."),
    "07": (["Forgetting the biases when counting a network's numbers.",
            "Deciding the code is broken after one bad run, when the random start was unlucky."],
           "Two classmates train the same network and get very different scores. Is one of them wrong?",
           "The range of results across random starts, not just the best one, and whether the bigger network depended less on luck."),
    "08": (["Assuming the network sees shapes the way we do, rather than numbers in fixed positions.",
            "Trusting a prediction because the network was very sure."],
           "Moving a digit one pixel can fool the network. What does that tell us about what it learned?",
           "The drop in accuracy measured, and a clear split between what training on moved copies fixed and what it didn't."),
    "09": (["Reporting one overall accuracy, which can hide a group the model fails.",
            "Thinking bias in a model only comes from someone meaning harm."],
           "Our model scored well overall but failed one species. If a model did that to people, who could be harmed?",
           "How the number of examples of a group relates to its score, and what a dataset card should warn about."),
    "10": (["Thinking the model understands words, when it only counts which letters follow which.",
            "Thinking temperature changes what the model knows, rather than how it picks from what it knows."],
           "When the model writes a real name it was trained on, is that creative? When is copying a problem for real AI?",
           "Copies counted at each memory length, and the trade-off between names that look real and names that are new."),
}


def teacher_notes(mid):
    if mid not in TEACHER:
        return ""
    watch, question, look = TEACHER[mid]
    items = "".join(f"<li>{w}</li>" for w in watch)
    return (f'<details class="teacher-notes" id="for-teachers"><summary>For teachers</summary>'
            f'<p class="tn-label">Watch for</p><ul>{items}</ul>'
            f'<p class="tn-label">Ask the class</p><p>{question}</p>'
            f'<p class="tn-label">In the experiment write-up, look for</p><p>{look}</p></details>')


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


# home masthead: the wordmark's letters, then a call whose argument types and changes (tools.js runs it).
# phrases stay at 16 characters or fewer: the call reserves room for the longest, so nothing moves while it types
# title case, like the module titles they come from
PHRASES = ["Machine Learning", "Zero-to-ML", "Your First Model", "Gradient Descent", "Decision Trees",
           "Neural Networks", "Computer Vision", "How AI Writes"]
REST = "Zero-to-ML"  # what shows without javascript or with reduced motion
# the argument is set in jost 500, the closest free match to the drawn letters. its caps are 0.70 em, so at 100 they
# stand exactly as tall as the name's (10..80), and the logo's parentheses fit it; they reach a little lower to hold g and y
FS, TX = 100, 30  # argument font size, where the text starts
# widths at FS, measured in the browser with quotes: the longest phrase ("Machine Learning") and REST. re-measure if phrases change
LONGEST, REST_W = 880, 546
CALL_H, PAREN_END = 104, 99       # the call's viewbox height and where its parentheses end


def lockup(arg, arg_w, width, typing=False):
    # bluePRNT("arg"): the wordmark's letters, then a call in the logo's parentheses (scripts/make_logo.py paren():
    # from y 3, depth 11, weight 9, here longer to hold descenders). typing adds the clip and carets the home title animates
    logo = (Path(__file__).parents[1] / "_static" / "logo.svg").read_text(encoding="utf-8")
    stops = re.search(r'data-stops="([^"]+)"', logo)[1]
    end = float(stops.split()[-1]) + 8
    inner = re.sub(r'<g class="parens".*?</g>', "", logo.split("</title>", 1)[1].rsplit("</svg>", 1)[0], flags=re.S)
    if typing:  # a clip the script widens one letter at a time, with a caret that follows
        inner = (f'<clipPath id="wm-type"><rect x="-1" y="0" width="{end + 1:g}" height="90"/></clipPath>'
                 f'<g clip-path="url(#wm-type)">{inner}</g><rect class="caret" x="0" y="20" width="4" height="66"/>')
    letters = (f'<svg class="wm" viewBox="-1 0 {end:g} 90" data-stops="{stops}" aria-hidden="true" focusable="false">{inner}</svg>')
    hh = (PAREN_END - 3) / 2
    r = (hh * hh + 11 * 11) / 22
    text = f'"{arg}"' if arg else ""
    call = (f'<svg class="call" viewBox="0 0 {width:g} {CALL_H}" preserveAspectRatio="xMinYMin meet" aria-hidden="true" focusable="false">'
            f'<g class="parens" fill="none" stroke-width="9"><path d="M17,3 A{r:.2f},{r:.2f} 0 0 0 17,{PAREN_END}"/>'
            f'<path class="rp" d="M0,3 A{r:.2f},{r:.2f} 0 0 1 0,{PAREN_END}" transform="translate({TX + arg_w + 12})"/></g>'
            f'<text x="{TX}" y="80" font-size="{FS}">{text}</text>'
            + ('<rect class="caret" x="0" y="8" width="5" height="90"/>' if typing else "") + "</svg>")
    return letters + call


def hero():
    import html, json
    assert all(len(p) <= 16 for p in PHRASES) and REST in PHRASES  # 16 characters is about LONGEST wide in jost
    pause = ('<button class="type-pause" type="button" aria-pressed="false" hidden>'
             '<svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-pause" d="M4.5 3h2.5v10H4.5zM9 3h2.5v10H9z"/>'
             '<path class="i-play" d="M5 3l8 5-8 5z"/></svg><span class="visually-hidden">Pause the title animation</span></button>')
    # click the phrase (or tab to it) and write your own; nothing is kept
    own = ('<input class="own-arg visually-hidden" type="text" maxlength="24" autocomplete="off" spellcheck="false" '
           'aria-label="Write your own words in the title (just for fun, nothing is saved)">')
    return (f'<div class="wordmark-row"><h1 class="wordmark" data-phrases="{html.escape(json.dumps(PHRASES))}">'
            f'<span class="visually-hidden">bluePRNT</span>{lockup(REST, REST_W, TX + LONGEST + 34, typing=True)}</h1>{own}{pause}</div>')


# stage stickers: the brand's parentheses around a small mark for each stage of the course, earned when every
# module in the stage is finished (progress.js). drawn on a 64 box in one stroke, like the logo
STICKER_MARKS = {
    "Foundations": '<path d="M22,21 L30,28 L22,35 M32,41 H42"/>',                               # >_ a first line of code
    "How models learn": '<path d="M21,21 Q32,49 43,21"/><circle cx="32" cy="29.6" r="3.3" class="dot"/>',  # a ball resting at the bottom of the loss valley
    "Models you can trust": '<path d="M21,33 L28,40 L43,23"/>',                                   # a check that passed
    "Neural networks": '<path d="M24,24 L40,32 L24,40"/><circle cx="24" cy="24" r="3.2"/><circle cx="24" cy="40" r="3.2"/><circle cx="40" cy="32" r="3.2"/>',
    "ML in the world": '<circle cx="32" cy="32" r="10.5"/><ellipse cx="32" cy="32" rx="4.5" ry="10.5"/><path d="M21.5,32 H42.5"/>',
    "Your own model": '<path d="M25,45 V19 M25,20 H41 L37,26.5 L41,33 H25"/>',                    # a flag: you planted your own
}


assert set(STICKER_MARKS) == {m["stage"] for m in MODS}, "a stage in the home table has no sticker"


def sticker(stage):
    return (f'<svg class="sticker" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle class="disc" cx="32" cy="32" r="30"/>'
            f'<g class="mark" fill="none" stroke-width="4.2"><path d="M15,15 A26,26 0 0 0 15,49"/><path d="M49,15 A26,26 0 0 1 49,49"/>'
            f'{STICKER_MARKS[stage]}</g></svg>')


def stage_rows(body):
    # course map: each stage heading carries its sticker and the modules that earn it
    def row(x):
        mods = " ".join(m["id"] for m in MODS if m["stage"] == x[1])
        return (f'<tr class="stage"><th colspan="4" scope="rowgroup"><span class="sticker-slot" data-mods="{mods}">{sticker(x[1])}</span>'
                f'{x[1]}<span class="visually-hidden stage-state"></span></th></tr>')
    return re.sub(r'<tr class="stage"><th colspan="4" scope="rowgroup">([^<]+)</th></tr>', row, body)


def certificate(body):
    # the certificate's mark is bluePRNT("their name") (tools.js fills it in), and it shows the six stickers
    mark = (f'<div class="cert-mark">{lockup("", 0, TX + 34)}</div>')
    stickers = '<div class="cert-stickers">' + "".join(
        f'<figure>{sticker(s)}<figcaption>{s}</figcaption></figure>' for s in STICKER_MARKS) + "</div>"
    body = body.replace('<p class="cert-kicker">bluePRNT · A free machine-learning course</p>',
                        mark + '<p class="cert-kicker">A free machine-learning course</p>', 1)
    return body.replace('<div class="cert-foot">', stickers + '<div class="cert-foot">', 1)


def crumb(m, root):
    pos = f"Module {m['id']} of 11" if m["id"] != "project" else "Final project"
    return (f'<nav class="kicker" aria-label="Breadcrumb"><a href="{root}index.html#the-course">Course</a>'
            f'<span>Stage {m["stage_no"]} of {STAGES}: {m["stage"]}</span><span>{pos}</span></nav>')


SITE_DESC = ("A free, self-paced machine-learning course for beginners: 11 modules and a final project, "
             "with real Python that runs in your browser. No account needed.")


def share_tags(app, pagename, ctx, m):
    # what a shared link shows (classroom, chat, search): a description, the share image, the phone home-screen icon
    import html
    if pagename == "index":
        ctx["title"] = "A free machine-learning course"  # the tab read "bluePRNT — bluePRNT"
        desc = SITE_DESC
    elif m:
        desc = f'Module {m["id"]} of bluePRNT, a free machine-learning course. By the end, you can {m["outcome"][0].lower() + m["outcome"][1:]}'
        if m["id"] == "project":
            desc = f'The final project of bluePRNT, a free machine-learning course: {m["outcome"][0].lower() + m["outcome"][1:]}'
    else:  # the page's first paragraph
        first = re.search(r"</h1>.*?<p>(.*?)</p>", ctx["body"], re.S)
        desc = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", first[1])).strip() if first else SITE_DESC
    if len(desc) > 200:
        desc = desc[:197].rsplit(" ", 1)[0] + "…"
    base = app.config.html_baseurl
    url = base if pagename == "index" else f"{base}{pagename}.html"
    title = html.escape(re.sub(r"<[^>]+>", "", ctx.get("title", "")) + " — bluePRNT" if pagename != "index" else "bluePRNT: a free machine-learning course")
    d, root = html.escape(desc), "../" * pagename.count("/")
    ctx["metatags"] = ctx.get("metatags", "") + (
        f'\n<meta name="description" content="{d}">'
        f'\n<meta property="og:type" content="website"><meta property="og:site_name" content="bluePRNT">'
        f'\n<meta property="og:title" content="{title}"><meta property="og:description" content="{d}">'
        f'\n<meta property="og:url" content="{url}"><meta property="og:image" content="{base}_static/share.png">'
        f'\n<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'\n<meta property="og:image:alt" content="bluePRNT: a free machine-learning course, in your browser">'
        f'\n<meta name="twitter:card" content="summary_large_image">'
        f'\n<link rel="apple-touch-icon" href="{root}_static/apple-touch-icon.png">')


def sitemap(app, exc):
    # every page the site builds, for search engines (robots.txt in _extra points here)
    if exc or app.builder.name != "html":
        return
    base = app.config.html_baseurl
    urls = sorted(base if d == "index" else f"{base}{d}.html" for d in app.env.found_docs)
    body = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    (Path(app.outdir) / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>\n', encoding="utf-8")


def page(app, pagename, templatename, ctx, doctree):
    if "body" not in ctx:
        return
    root = "../" * pagename.count("/")
    m = next((m for m in MODS if m["href"] == pagename + ".html"), None)
    share_tags(app, pagename, ctx, m)
    if m:
        body = ctx["body"].replace("<h1", crumb(m, root) + "<h1", 1)
        body = re.sub(r"<h1>(\d\d) ", r'<h1><span class="mod-num">\1</span> ', body, count=1)  # chapter number, set apart
        if not m["ready"]:
            body = body.replace("</h1>", f'</h1><p class="goal"><strong>By the end, you can:</strong> {m["outcome"]}</p>', 1)
        if m["ready"]:  # you built this: show what the lab's final chart looks like (scripts/make_figures.py results())
            body = re.sub(r'(<section id="you-built-this">.*?</p>)', lambda x: x[1] + result_fig(m["id"], root), body, count=1, flags=re.S)
        body = body.replace('<label><input type="checkbox"> I finished this module</label>', CHECKLIST.replace("{tag}", m["id"]))
        body = re.sub(r'<section (id="(lab|experiment)-[^"]*">\s*<span[^>]*></span><h3>.*?</h3>)(.*?)</section>',
                      lambda x: assignment((None, x[2], x[1], x[3]), m["id"]), body, flags=re.S)
        # the next step leaves the hand-in box and becomes its own card
        body = re.sub(r'\s*<p><a class="start-button" href="[^"]+">Next: [^<]+</a></p>\s*</div>', "</div>", body, count=1)
        body = re.sub(r'(<section id="hand-in-this-module">.*?)(</section>)', lambda x: x[1] + up_next(m, root) + x[2] + teacher_notes(m["id"]), body, count=1, flags=re.S)
        if m["ready"]:
            body = header(m, body)  # after the panels: the rail reads their times
        ctx["body"] = body
    ctx["body"] = re.sub(r"\?path=((?:\d\d_(?:lab|experiment)|project_\w+)\.ipynb)", rf"?path={LABS}/\1", ctx["body"])
    ctx["body"] = re.sub(r'</a> <a href="(https://colab\.research\.google\.com/[^"]+)">or open in Colab</a> \(optional, needs a Google account\)</p>',
                         r'</a></p><p class="colab-alt">Or <a href="\1">open it in Colab</a> (optional, needs a Google account)</p>', ctx["body"])
    # try-it: show the console's starter code as a plain block, readable before (or without) starting python
    ctx["body"] = re.sub(r'<div[^>]*?class="jupyterlite_sphinx_iframe_container".*?&code=([^&\']*)',
                         lambda x: static_code(unquote(x[1])) + x[0], ctx["body"], flags=re.S)
    if pagename == "index":
        ctx["body"] = re.sub(r"<h1>bluePRNT<a [^>]*>#</a></h1>", lambda x: hero(), ctx["body"], count=1)
        ctx["body"] = stage_rows(ctx["body"])
        def row(x):
            mid = x[4] or "project"
            node = f'<td class="wk" aria-hidden="true">{mid}</td>' if mid != "project" else '<td class="wk final" aria-hidden="true">Final</td>'
            return f"<tr>{node}{x[2]}{marks(mid, f'Week {x[1]} · {x[3]}')}</tr>"
        ctx["body"] = re.sub(r'<tr><td class="wk">(\d+)</td>(.*?)<td class="st">Ready <span class="t">([^<]+)</span>(?: <span class="done-mark" data-module="(\d\d)"></span>)?</td></tr>',
                             row, ctx["body"])
    if pagename == "glossary":
        ctx["body"] = glossary(ctx["body"])
    if pagename == "certificate":
        ctx["body"] = certificate(ctx["body"])


def setup(app):
    app.connect("html-page-context", page)
    app.connect("build-finished", sitemap)
    # these pages are built from other files (home table, lesson sources), so never trust the incremental cache
    app.connect("env-get-outdated", lambda *a: ["glossary", "index", "certificate", *(m["href"][:-5] for m in MODS)])
    return {"parallel_read_safe": True}
