# renders the link-preview image (1200x630) and the phone home-screen icon (180x180) to png with a headless browser,
# from the same drawing and fonts the site uses. run after scripts/make_logo.py and a site build:
#   python scripts/make_share_image.py  -> book/_static/share.png, apple-touch-icon.png
import re, shutil, subprocess, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "book" / "_static"
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "google-chrome", "chromium", "microsoft-edge"]
INK, INK2, PAPER, COBALT, RULE = "#17223b", "#4a5470", "#f3f0e8", "#2c4c9c", "#c9cfdb"


def fonts():
    f = (STATIC / "fonts").as_uri()
    return (f'@font-face {{ font-family: Jost; font-weight: 500; src: url("{f}/jost-500-latin.woff2"); }}'
            f'@font-face {{ font-family: "IBM Plex Sans"; font-weight: 100 700; src: url("{f}/ibm-plex-sans-latin.woff2"); }}')


def share():
    # the home title as the build writes it (static: bluePRNT("Zero-to-ML")), then one honest line about the course
    home = (ROOT / "book" / "_build" / "html" / "index.html").read_text(encoding="utf-8")
    title = re.search(r'<h1 class="wordmark".*?</h1>', home, re.S)[0]
    # the call keeps room for the longest phrase while it types; still, it only needs room for its own words
    rp = float(re.search(r'class="rp"[^>]*translate\(([\d.]+)\)', title)[1])
    title = re.sub(r'(<svg class="call" viewBox="0 0 )[\d.]+', lambda x: f"{x[1]}{rp + 20:g}", title, count=1)
    return f'''<!doctype html><meta charset="utf-8"><style>{fonts()}
html, body {{ margin: 0; width: 1200px; height: 630px; overflow: hidden; background: {PAPER}; }}
body {{ box-sizing: border-box; padding: 96px 96px 80px; display: flex; flex-direction: column; font-family: "IBM Plex Sans", sans-serif; color: {INK}; }}
h1 {{ display: flex; margin: 0; line-height: 0; }}
h1 svg {{ height: 86px; width: auto; overflow: visible; }}
h1 svg.call {{ height: calc(86px * 104 / 90); }}  /* (name + call) at 86px tall fits the 1008px between the margins */
.visually-hidden, .caret {{ display: none; }}
.call .parens {{ stroke: {COBALT}; }}
.call text {{ font-family: Jost; font-weight: 500; fill: {COBALT}; }}
hr {{ border: 0; border-top: 2px solid {INK}; margin: 18px 0 40px; }}
p {{ margin: 0; font-size: 40px; line-height: 1.25; font-weight: 500; max-width: 30ch; letter-spacing: -0.01em; }}
small {{ margin-top: auto; font-size: 26px; color: {INK2}; }}
</style>{title}<hr><p>A free machine-learning course, from your first line of Python to models you can trust.</p>
<small>11 modules and a final project · runs in your browser · mlblueprnt.org</small>'''


def icon():
    # the favicon's parentheses, full bleed: the phone rounds the corners itself
    svg = (STATIC / "favicon.svg").read_text(encoding="utf-8").replace(' rx="12"', "")
    return f'<!doctype html><style>html, body {{ margin: 0; }} svg {{ display: block; width: 180px; height: 180px; }}</style>{svg}'


def shoot(page, out, w, h):
    exe = next((b for b in BROWSERS if Path(b).exists() or shutil.which(b)), None)
    assert exe, "needs edge or chrome to render the png"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        src = Path(d) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([exe, "--headless", "--no-sandbox",  # the page is one this script just wrote, nothing from the web
                        "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", f"--user-data-dir={d}",  # own profile: a running browser would take the job and drop it
                        f"--window-size={w},{h}", f"--screenshot={out}", "--virtual-time-budget=3000", src.as_uri()],
                       check=True, capture_output=True, timeout=60)
        for _ in range(60):  # edge's launcher returns before the render has written the file
            if out.exists() and out.stat().st_size > 1000:
                break
            time.sleep(0.5)
        time.sleep(1)  # let it finish writing and let go of the profile before the folder is removed
    assert out.exists() and out.stat().st_size > 1000, out


if __name__ == "__main__":
    shoot(share(), STATIC / "share.png", 1200, 630)
    shoot(icon(), STATIC / "apple-touch-icon.png", 180, 180)
    print("wrote share.png, apple-touch-icon.png")
