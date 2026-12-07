# chk built site: internal links, alt text, short links, no 3rd-party reqs
# run after: sphinx-build -b html book book/_build/html
import json, re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

import pytest

SITE = Path(__file__).resolve().parents[1] / "book" / "_build" / "html"
HOST = "mlblueprnt.org"
SHORT = ["start", "project", "teachers", "verify"] + [f"m{i:02d}" for i in range(11)]
SKIP = ("_static", "lite", "_sources", "_images", "genindex", "search")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.imgs, self.ext_assets, self.refresh = [], [], [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag in ("script", "img", "iframe") and a.get("src", "").startswith(("http:", "https:", "//")):
            self.ext_assets.append(a["src"])
        if tag == "link" and a.get("rel") in ("stylesheet", "preload") and a.get("href", "").startswith(("http", "//")):
            self.ext_assets.append(a["href"])
        if tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            self.refresh = a["content"].split("url=", 1)[-1]


def parse(p):
    pg = Page()
    pg.feed(p.read_text(encoding="utf-8"))
    return pg


PAGES = [p for p in SITE.rglob("*.html") if not p.relative_to(SITE).parts[0].startswith(SKIP)] if SITE.exists() else []


def resolve(page, href):
    # ret local Path for an internal link, None if external
    u = urlparse(href)
    if u.scheme in ("mailto", "javascript"):
        return None
    if u.netloc:
        if u.netloc != HOST:
            return None
        target = SITE / unquote(u.path).lstrip("/")
    elif not u.path:
        return page  # same-page anchor
    else:
        target = (page.parent / unquote(u.path)).resolve()
    return target / "index.html" if target.is_dir() or u.path.endswith("/") else target


def test_site_built():
    assert (SITE / "index.html").exists(), "build the site first"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(SITE)))
def test_page(page):
    pg = parse(page)
    if pg.refresh:  # redirect page: target is chkd by test_short_links / forms
        return
    for img in pg.imgs:
        assert img.get("alt", "").strip(), f"img without alt: {img.get('src')}"
    assert not pg.ext_assets, f"3rd-party assets: {pg.ext_assets}"
    bad = [h for h in pg.links if (t := resolve(page, h)) is not None and not t.exists()]
    assert not bad, f"broken links: {bad}"


@pytest.mark.parametrize("key", SHORT)
def test_short_links(key):
    page = SITE / key / "index.html"
    assert page.exists(), f"/{key} missing"
    target = resolve(page, parse(page).refresh)
    assert target and target.exists(), f"/{key} -> missing {target}"


def test_lite_self_hosted():
    cfg = json.loads((SITE / "lite" / "jupyter-lite.json").read_text())["jupyter-config-data"]
    kernel = cfg["litePluginSettings"]["@jupyterlite/pyodide-kernel-extension:kernel"]
    assert not re.match(r"https?:", kernel["pyodideUrl"]), kernel["pyodideUrl"]
    assert kernel["disablePyPIFallback"] is True
    assert (SITE / "lite" / kernel["pyodideUrl"]).exists()
    assert list((SITE / "lite" / "pypi").glob("blueprnt-*.whl"))


def test_lite_kernel_ready():
    # no kernel ext (or a notebook asking for another kernel) -> labs open on "Select Kernel: No Kernel"
    cfg = json.loads((SITE / "lite" / "jupyter-lite.json").read_text())["jupyter-config-data"]
    ext = {e["name"]: e for e in cfg["federated_extensions"]}["@jupyterlite/pyodide-kernel-extension"]
    assert (SITE / "lite" / "extensions" / ext["name"] / ext["load"]).exists(), ext
    nbs = list((SITE / "lite" / "files").glob("*/*.ipynb"))
    assert nbs
    for nb in nbs:
        assert json.loads(nb.read_text(encoding="utf-8"))["metadata"]["kernelspec"]["name"] == cfg["defaultKernelName"], nb


def test_quiz_code_rendered():
    # quiz text must not leak raw markdown backticks
    for p in PAGES:
        html = p.read_text(encoding="utf-8")
        assert not re.search(r'<(p class="q"|button[^>]*data-choice)[^>]*>[^<]*`', html), p
    assert '<pre class="q-code">' in (SITE / "placement.html").read_text(encoding="utf-8")


def test_lite_urls_use_slashes():
    # windows builds once emitted "..\..\lite", which breaks the try-it console
    for p in PAGES:
        assert "..\\" not in p.read_text(encoding="utf-8"), p


def test_course_map():
    # every ready lesson says where it sits, states its goal, and shows its try-it code before python starts
    for i in range(11):
        html = (SITE / "modules" / f"{i:02d}" / "index.html").read_text(encoding="utf-8")
        assert f"Module {i:02d} of 11" in html and 'class="goal"' in html and "try-code" in html, i
    nxt = re.search(r'rel="next"[^>]*href="([^"]+)"', (SITE / "modules" / "10" / "index.html").read_text(encoding="utf-8"))
    assert nxt and nxt[1].endswith("project/brief.html")  # the course ends in the final project
    proj = (SITE / "project" / "brief.html").read_text(encoding="utf-8")
    assert "Final project</span>" in proj and 'class="goal"' in proj and "result_mproject.png" in proj
    assert 'class="introduced"' in (SITE / "glossary.html").read_text(encoding="utf-8")


def test_lab_links_resolve():
    # every lab button opens a notebook that the jupyterlite build actually contains
    for i in range(11):
        html = (SITE / "modules" / f"{i:02d}" / "index.html").read_text(encoding="utf-8")
        paths = re.findall(r'lite/notebooks/index\.html\?path=([^"&]+)', html)
        assert len(paths) == 2, i
        for p in paths:
            assert (SITE / "lite" / "files" / p).exists(), p
    paths = re.findall(r'lite/notebooks/index\.html\?path=([^"&]+)', (SITE / "project" / "brief.html").read_text(encoding="utf-8"))
    assert len(paths) == 3 and all((SITE / "lite" / "files" / p).exists() for p in paths), paths


def test_course_tools():
    # every module says what's required and ends in a 3-box hand-in checklist; the project has its own
    for i in range(11):
        html = (SITE / "modules" / f"{i:02d}" / "index.html").read_text(encoding="utf-8")
        assert html.count("data-item=") == 3 and "I finished this module" not in html, i
        assert f'placeholder="BP-{i:02d}-XXXX-XX"' in html, i
        # header: the goal and the facts, no list, then a rail of every step (wrap up included), each linked to a section that exists
        assert 'class="objectives"' not in html and "At a glance" not in html, i
        rail = html.split('class="step-rail"', 1)[1].split("</nav>", 1)[0]
        steps = re.findall(r'href="#([^"]+)"', rail)
        assert len(steps) == 7 and "wrap-up" in steps and all(f'id="{s}"' in html for s in steps), (i, steps)
        # the lab leads (it says how many checks), colab is a quiet line, the hand-in code and teacher notes are there
        assert re.search(r"Required · about \d+ minutes · \d+ checks", html) and 'class="colab-alt"' in html and "or open in Colab" not in html, i
        assert 'class="handin-code" hidden' in html and html.count('id="for-teachers"') == 1 and "Ask the class" in html, i
    proj = (SITE / "project" / "brief.html").read_text(encoding="utf-8")
    assert proj.count("data-item=") == 2 and 'placeholder="BP-PR-XXXX-XX"' in proj and 'class="prereq"' in proj
    assert 'class="verify-input"' in (SITE / "verify.html").read_text(encoding="utf-8")
    assert (SITE / "404.html").exists()
    assert 'class="cert-status"' in (SITE / "certificate.html").read_text(encoding="utf-8")
    assert 'class="portfolio-files"' in (SITE / "portfolio.html").read_text(encoding="utf-8")
    syl = (SITE / "syllabus.html").read_text(encoding="utf-8")
    assert 'class="start-date"' in syl and 'id="finishing-the-course"' in syl


def test_program_layout():
    # home course map shows each module's parts; lessons set out the lab as an assignment and name what's next; footer on every page
    home = (SITE / "index.html").read_text(encoding="utf-8")
    assert home.count('<td class="st" data-module=') == 12 and 'class="course-progress"' in home
    for i in range(11):
        html = (SITE / "modules" / f"{i:02d}" / "index.html").read_text(encoding="utf-8")
        assert 'class="assignment lab"' in html and 'class="assignment experiment"' in html and 'class="code-status"' in html, i
        assert 'class="up-next"' in html and "Allow about" not in html and "Hand in this module" in html and "Finished?" not in html, i
        assert 'class="bp-footer"' in html and "accessibility.html" in html, i
    side = (SITE / "modules" / "00" / "index.html").read_text(encoding="utf-8").split('class="bd-sidebar-primary', 1)[1].split("</nav>", 1)[0]
    assert "credits.html" not in side and "privacy.html" not in side  # utility pages live in the footer, not the course nav


def test_calmer_lessons():
    # one vocabulary with the step rail, up next is the lesson's last word, course-map nodes carry the module number
    for i in range(11):
        html = (SITE / "modules" / f"{i:02d}" / "index.html").read_text(encoding="utf-8")
        assert "<h3>Lab: " in html and "<h3>Experiment: " in html, i
        handin = html.split('<section id="hand-in-this-module">', 1)[1].split("</section>", 1)[0]
        assert handin.rstrip().endswith("</a>") and 'class="up-next"' in handin, i
    home = (SITE / "index.html").read_text(encoding="utf-8")
    assert '<td class="wk" aria-hidden="true">00</td>' in home and "Week 1 · 2½ h" in home and '<td class="wk final"' in home


def test_home_title():
    # bluePRNT("...") masthead: the name as text for screen readers, eight letter stops to type, the phrases, a pause button
    home = (SITE / "index.html").read_text(encoding="utf-8")
    title = home.split('<div class="wordmark-row">', 1)[1].split("</div>", 1)[0]
    assert '<span class="visually-hidden">bluePRNT</span>' in title and "data-phrases=" in title
    assert len(re.search(r'class="wm"[^>]*data-stops="([^"]+)"', title)[1].split()) == 8
    assert 'class="type-pause" type="button" aria-pressed="false" hidden' in title and "Machine Learning" in title


def test_launch_basics():
    # shared links show a description and image; phones get an icon; search engines get robots.txt and a sitemap
    for page in ("index.html", "modules/03/index.html", "privacy.html"):
        html = (SITE / page).read_text(encoding="utf-8")
        desc = re.search(r'<meta name="description" content="([^"]+)"', html)
        assert desc and len(desc[1]) > 40, page
        assert 'property="og:image" content="https://mlblueprnt.org/_static/share.png"' in html and "apple-touch-icon.png" in html, page
    assert "<title>A free machine-learning course &#8212; bluePRNT</title>" in (SITE / "index.html").read_text(encoding="utf-8")
    assert (SITE / "_static" / "share.png").exists() and (SITE / "_static" / "apple-touch-icon.png").exists()
    assert "Sitemap: https://mlblueprnt.org/sitemap.xml" in (SITE / "robots.txt").read_text(encoding="utf-8")
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    assert "<loc>https://mlblueprnt.org/</loc>" in sitemap and "modules/03/index.html" in sitemap and "project/brief.html" in sitemap


def test_fun_and_moving():
    # stickers on every stage of the course map, bluePRNT("name") and all six on the certificate, the move page, write-your-own
    home = (SITE / "index.html").read_text(encoding="utf-8")
    assert home.count('class="sticker-slot" data-mods=') == 6 and 'data-mods="project"' in home
    assert 'class="own-arg visually-hidden"' in home
    cert = (SITE / "certificate.html").read_text(encoding="utf-8")
    assert 'class="cert-mark"' in cert and cert.count("<figure><svg class=\"sticker\"") == 6
    move = (SITE / "move.html").read_text(encoding="utf-8")
    assert 'class="move-code"' in move and 'class="move-in"' in move and 'class="move-load start-button"' in move
    assert "move.md" in (SITE.parent.parent / "privacy.md").read_text(encoding="utf-8")


def test_console_opens_full_size():
    # the try-it console collapses only before it's started: jupyterlite_sphinx keeps the button's "unclicked" class after
    # a click, so a rule keyed on it squeezed the running console to 70px. and rail labels must not widen the page on phones
    css = (SITE / "_static" / "blueprnt.css").read_text(encoding="utf-8")
    assert ".jupyterlite_sphinx_iframe_container:not(:has(iframe))" in css and ":has(.jupyterlite_sphinx_try_it_button_unclicked)" not in css
    assert re.search(r"\.step-rail li \{[^}]*position: relative", css)
