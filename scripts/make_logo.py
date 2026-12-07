# draws the bluePRNT() wordmark and the () favicon as svg, by construction (no font):
# one stroke weight W, circular bowls, cap height 10..80, x-height 30..80; the parentheses run past both.
# run: python scripts/make_logo.py  -> book/_static/logo.svg, favicon.svg
from pathlib import Path

W = 9.0
CT, XT, BASE = 10.0, 30.0, 80.0
R = (BASE - XT) / 2 - W / 2          # lowercase bowl centreline radius
MID = (XT + BASE) / 2
OV = 0.8                             # round letters overshoot the lines a little, or they look small
OUT = Path(__file__).resolve().parents[1] / "book" / "_static"


def line(x0, y0, x1, y1):
    return f"M{x0:g},{y0:g} L{x1:g},{y1:g}"


def letters():
    # ret (stroke path d, filled polygons, right edge of each letter) for b l u e P R N T, x positions set by eye
    d, poly, x, stops = [], [], 0.0, []
    s = x + W / 2                                    # b
    q = R + OV
    d += [line(s, CT, s, BASE), f"M{s + R:g},{MID - q:g} A{q:g},{q:g} 0 1 1 {s + R:g},{MID + q:g} A{q:g},{q:g} 0 1 1 {s + R:g},{MID - q:g}"]
    stops.append(s + 2 * R + W / 2 + OV)
    x = s + 2 * R + W / 2 + 10.5
    s = x + W / 2                                    # l
    d += [line(s, CT, s, BASE)]
    stops.append(s + W / 2)
    x = s + W / 2 + 10.5
    s = x + W / 2                                    # u
    d += [f"M{s:g},{XT} V{MID:g} A{R:g},{R + OV:g} 0 0 0 {s + 2 * R:g},{MID:g}", line(s + 2 * R, XT, s + 2 * R, BASE)]
    stops.append(s + 2 * R + W / 2)
    x = s + 2 * R + W / 2 + 9.5
    c = x + R + W / 2                                # e: a bar, then the bowl, open at the lower right
    import math
    a = math.radians(38)
    q = R + OV
    d += [f"M{c - q - W / 2:g},{MID:g} H{c + q:g} A{q:g},{q:g} 0 1 0 {c + q * math.cos(a):.2f},{MID + q * math.sin(a):.2f}"]
    stops.append(c + q + W / 2)
    x = c + R + W / 2 + 12
    pr = (50 - (CT + W / 2)) / 2                     # P and R share one bowl, 10..54.5
    for k in "PR":
        s = x + W / 2
        bx = s + 11
        d += [f"M{s:g},{BASE} V{CT + W / 2:g} H{bx:g} A{pr:g},{pr:g} 0 0 1 {bx:g},{CT + W / 2 + 2 * pr:g} H{s:g}"]
        right = bx + pr + W / 2
        if k == "R":
            poly += [f"{bx - 2.5:g},{CT + W / 2 + 2 * pr:g} {bx + 7.5:g},{CT + W / 2 + 2 * pr:g} {right + 2:g},{BASE} {right - 8.5:g},{BASE}"]  # the leg
            right += 1.5
        stops.append(right + 2)
        x = right + 10
    n0 = x                                           # N: two stems and one diagonal, as polygons
    poly += [f"{n0:g},{CT} {n0 + W:g},{CT} {n0 + W:g},{BASE} {n0:g},{BASE}",
             f"{n0 + 32:g},{CT} {n0 + 32 + W:g},{CT} {n0 + 32 + W:g},{BASE} {n0 + 32:g},{BASE}",
             f"{n0:g},{CT} {n0 + 10.5:g},{CT} {n0 + 32 + W:g},{BASE} {n0 + 32 + W - 10.5:g},{BASE}"]
    stops.append(n0 + 32 + W)
    x = n0 + 32 + W + 8
    poly += [f"{x:g},{CT} {x + 40:g},{CT} {x + 40:g},{CT + W:g} {x:g},{CT + W:g}",                    # T
             f"{x + 20 - W / 2:g},{CT} {x + 20 + W / 2:g},{CT} {x + 20 + W / 2:g},{BASE} {x + 20 - W / 2:g},{BASE}"]
    stops.append(x + 40)
    return d, poly, stops


def paren(x, depth, y0=3.0, y1=87.0):
    hh = (y1 - y0) / 2
    r = (hh * hh + depth * depth) / (2 * abs(depth))
    return f'<path d="M{x:g},{y0:g} A{r:.2f},{r:.2f} 0 0 {1 if depth > 0 else 0} {x:g},{y1:g}" fill="none" stroke="var(--p)" stroke-width="{W:g}"/>'


def wordmark(ink, accent):
    d, poly, stops = letters()
    end = stops[-1]
    o = end + 9 + W / 2 + 11                         # "(" : its leftmost edge sits 9 past the T
    c = o + 10 + 7 + 11                              # ")" a little apart: an empty call, waiting
    width = c + 11 + W / 2 + 2
    body = (f'<clipPath id="cap"><rect x="-1" y="{CT - OV:g}" width="{width:g}" height="{BASE - CT + 2 * OV:g}"/></clipPath>'
            f'<g clip-path="url(#cap)" fill="{ink}"><path d="{" ".join(d)}" fill="none" stroke="{ink}" stroke-width="{W:g}" stroke-linejoin="miter"/>'
            + "".join(f'<polygon points="{p}"/>' for p in poly) + "</g>"
            + f'<g class="parens" style="--p:{accent}">{paren(o, -11)}{paren(c, 11)}</g>')
    # data-stops: each letter's right edge, so the home page can type the letters in (book/_ext/course.py)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 0 {width:g} 90" role="img" aria-label="bluePRNT" '
            f'data-stops="{" ".join(f"{v:.1f}" for v in stops)}">'
            f"<title>bluePRNT</title>{body}</svg>\n")


def favicon(ink, accent):
    # the empty call on its own, with air between the two halves so it doesn't close into an eye at 16px
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="{ink}"/>'
            f'<g fill="none" stroke="{accent}" stroke-width="7.5">'
            f'<path d="M25,10 A34,34 0 0 0 25,54"/><path d="M39,10 A34,34 0 0 1 39,54"/></g></svg>\n')


if __name__ == "__main__":
    INK, PAPER, COBALT = "#17223b", "#f3f0e8", "#2c4c9c"  # the site's --bp-ink, --bp-paper, --bp-cobalt
    (OUT / "logo.svg").write_text(wordmark(INK, COBALT), encoding="utf-8")
    (OUT / "favicon.svg").write_text(favicon(COBALT, PAPER), encoding="utf-8")
    print("wrote logo.svg, favicon.svg")
