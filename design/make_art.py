"""Draw the profile page's pictures: banner (4 versions), badges and the nine project cards.

    python design/make_art.py --fonts FOLDER     # writes assets/*.svg and design/build/*.svg
    node design/render.mjs                       # turns design/build/*.svg into assets/*.png

FOLDER needs Fraunces.ttf (the variable font), Inter-Medium.otf, Inter-SemiBold.otf, Inter-Bold.otf.
Text is drawn as outlines, so the pictures look the same on every device.
The idea: a climbing route that is also a line chart. Nine holds, one per project, and each
project's card uses the colour of its hold.
"""
from __future__ import annotations

import argparse
import base64
import math
import random
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parent.parent
ASSETS, BUILD, SHOTS = ROOT / "assets", ROOT / "design/build", ROOT / "design/shots"
LIME, INK, PAPER = "#C6FF00", "#111210", "#F5F5EF"
# One colour per project, in the order of the page.
HOLDS = [("lng", "#F0592A"), ("sentiment", "#12A594"), ("film", "#7B5CFA"), ("la-crime", "#2F6FED"),
         ("send", "#B5482A"), ("glance", "#F5B301"), ("autopilot", "#E5376B"), ("tripmate", "#1F8A5B"),
         ("gre", "#1597C9")]
COLOUR = dict(HOLDS)
FONTS: dict[str, hb.Font] = {}


def load_fonts(folder: Path) -> None:
    def font(name: str, **axes) -> hb.Font:
        f = hb.Font(hb.Face(hb.Blob.from_file_path(str(folder / name))))
        if axes:
            f.set_variations(axes)
        return f
    FONTS["display"] = font("Fraunces.ttf", wght=800, opsz=144, SOFT=0, WONK=0)
    FONTS["text"] = font("Inter-Medium.otf")
    FONTS["semi"] = font("Inter-SemiBold.otf")
    FONTS["bold"] = font("Inter-Bold.otf")


def text(s: str, x: float, y: float, size: float, fill: str, font="text", track=0.0, anchor="start") -> tuple[str, float]:
    """Outlined text. Returns the SVG and its width."""
    f = FONTS[font]
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": True})
    k, pen_x, out = size / f.face.upem, 0.0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.0f}")
        f.draw_glyph_with_pen(info.codepoint, pen)
        d = pen.getCommands()
        if d:
            out.append(f'<path transform="translate({pen_x + pos.x_offset:.0f} 0)" d="{d}"/>')
        pen_x += pos.x_advance + track / k
    w = pen_x * k - track
    x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    return f'<g fill="{fill}" transform="translate({x0:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>', w


def blob(cx, cy, rx, ry, seed, turn=0.0) -> str:
    """A smooth, slightly uneven closed shape: a climbing hold."""
    r = random.Random(seed)
    n = 7
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        j = r.uniform(0.84, 1.12)
        px, py = rx * j * math.cos(a), ry * j * math.sin(a)
        pts.append((cx + px * math.cos(turn) - py * math.sin(turn), cy + px * math.sin(turn) + py * math.cos(turn)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + "Z"


SHAPE = [(1.25, .8, -.2), (1, 1, 0), (1.35, .68, .15), (.8, 1.15, .3), (1.2, .85, -.35), (1, .95, .5), (1.4, .65, -.1), (.85, 1.1, -.3), (1.2, 1, .1)]


def hold(i: int, cx: float, cy: float, r: float, colour: str) -> str:
    a, b, t = SHAPE[i]
    return (f'<path d="{blob(cx, cy, r * a, r * b, 40 + i, t)}" fill="{colour}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .2:.1f}" fill="{INK}" opacity=".55"/>')


def dots(x0, y0, x1, y1, step, fill, opacity, r=2.6) -> str:
    out = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            out.append(f"M{x - r:.1f} {y:.1f}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0")
            x += step
        y += step
    return f'<path d="{"".join(out)}" fill="{fill}" opacity="{opacity}"/>'


def climber(pts, colour) -> str:
    """A stick climber holding the last two holds of the route, drawn inside the filled area."""
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    d = bx - ax                                    # everything scales with the gap between holds
    sx, sy = ax + .5 * d, ay + .42 * d             # shoulders
    hx, hy = sx - .02 * d, sy + .62 * d            # hips
    p = lambda *q: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q)
    limbs = [p((sx, sy), (hx, hy)),
             p((sx, sy), (ax + .16 * d, sy + .05 * d), (ax + .05 * d, ay + .14 * d)),
             p((sx, sy), (bx - .16 * d, sy - .2 * d), (bx - .05 * d, by + .22 * d)),
             p((hx, hy), (hx - .32 * d, hy + .1 * d), (hx - .26 * d, hy + .5 * d)),
             p((hx, hy), (hx + .32 * d, hy + .02 * d), (hx + .28 * d, hy + .42 * d))]
    return (f'<path d="{"".join(limbs)}" fill="none" stroke="{colour}" stroke-width="{.095 * d:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{sx + .03 * d:.1f}" cy="{sy - .25 * d:.1f}" r="{.14 * d:.1f}" fill="{colour}"/>')


STYLE = """<style>
.line{stroke-dasharray:1;animation:draw 2.2s cubic-bezier(.5,0,.2,1) backwards}
.area{animation:fade 1.2s 1.5s ease-out backwards}
.h{transform-box:fill-box;transform-origin:center;animation:pop .45s ease-out backwards}
.man{animation:fade .6s 2.2s ease-out backwards}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes fade{from{opacity:0}}
@keyframes pop{from{opacity:0;transform:scale(.2)}}
@media (prefers-reduced-motion:reduce){.line,.area,.h,.man{animation:none}}
</style>"""


def route(x0, x1, top, base, r, s, fg) -> str:
    """Line chart whose points are the nine holds."""
    ys = [.02, .27, .16, .45, .36, .62, .55, .74, 1]
    pts = [(x0 + (x1 - x0) * i / 8, base - 44 * s - (base - 44 * s - top) * y) for i, y in enumerate(ys)]
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    o = [f'<path class="area" d="{d}L{x1:.1f} {base}L{x0:.1f} {base}Z" fill="{LIME}"/>',
         f'<path class="line" pathLength="1" d="{d}" fill="none" stroke="{fg}" stroke-width="{5 * s:.1f}" stroke-linejoin="round" stroke-linecap="round"/>',
         f'<path d="M{x0 - 34 * s:.1f} {base}H{x1 + 34 * s:.1f}" stroke="{fg}" stroke-width="{4 * s:.1f}" stroke-linecap="round"/>']
    for x, _ in pts:
        o.append(f'<path d="M{x:.1f} {base}v{11 * s:.1f}" stroke="{fg}" stroke-width="{3 * s:.1f}" stroke-linecap="round"/>')
    for i, ((x, y), (_, c)) in enumerate(zip(pts, HOLDS)):
        o.append(f'<g class="h" style="animation-delay:{.15 + i * .24:.2f}s">{hold(i, x, y, r, c)}</g>')
    o.append(f'<g class="man">{climber(pts, INK)}</g>')
    return "".join(o)


TITLE = "Prangon Sarwar. I ask a question, then build the thing that answers it."


def svg(w, h, body, title="", radius=0) -> str:
    clip = f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>' if radius else ""
    body = f'<g clip-path="url(#c)">{body}</g>' if radius else body
    t = f"<title>{title}</title>" if title else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{t}{clip}{body}</svg>\n'


def marked(line: str, mark: str, x, y, size, fg, font) -> str:
    """A line of text whose last words sit on a lime marker stroke."""
    a, w = text(line, x, y, size, fg, font)
    space = text("n", 0, 0, size, fg, font)[1] * .5
    mx = x + w + space
    b, mw = text(mark, mx, y, size, INK, font)
    pad = size * .16
    return a + f'<rect x="{mx - pad:.1f}" y="{y - size * .88:.1f}" width="{mw + 2 * pad:.1f}" height="{size * 1.2:.1f}" rx="{size * .1:.1f}" fill="{LIME}"/>' + b


def banner(dark: bool, phone: bool) -> str:
    bg, fg, soft = ("#0E0F0D", PAPER, "#B9BBB2") if dark else (PAPER, INK, "#4A4C46")
    if phone:
        w, h = 900, 860
        body = f'<rect width="{w}" height="{h}" fill="{bg}"/>' + dots(40, 440, w - 30, h - 60, 46, fg, .13, 3)
        body += text("Prangon", 48, 158, 148, fg, "display")[0] + text("Sarwar", 48, 296, 148, fg, "display")[0]
        body += text("I ask a question, then build", 52, 372, 42, soft)[0] + marked("the thing that", "answers it.", 52, 428, 42, soft, "text")
        body += route(82, 806, 520, 800, 29, 1.35, fg)
    else:
        w, h = 1760, 440
        body = f'<rect width="{w}" height="{h}" fill="{bg}"/>' + dots(790, 34, w - 30, h - 50, 46, fg, .13)
        body += text("Prangon", 66, 160, 146, fg, "display")[0] + text("Sarwar", 66, 288, 146, fg, "display")[0]
        body += text("I ask a question, then build", 72, 344, 33, soft)[0] + marked("the thing that", "answers it.", 72, 390, 33, soft, "text")
        body += route(820, 1674, 66, 388, 25, 1.05, fg)
    return svg(w, h, (STYLE + body), TITLE, 18 if not phone else 28)


def badge(name: str, label: str) -> str:
    """Contact badge: ink pill, lime hold."""
    t, w = text(label, 40, 24.5, 16, PAPER, "semi")
    W = math.ceil(w + 58)
    return svg(W, 38, f'<rect x=".75" y=".75" width="{W - 1.5}" height="36.5" rx="18.2" fill="{INK}" stroke="{LIME}" stroke-width="1.5"/>'
               f'<path d="{blob(23, 19, 8.5, 7, 3)}" fill="{LIME}"/>' + t, label)


SHADOW = '<filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#000" flood-opacity=".32"/></filter>'


def shot(name, x, y, w, r, idx=0) -> str:
    from PIL import Image
    p = SHOTS / f"{name}.png"
    iw, ih = Image.open(p).size
    h = w * ih / iw
    data = base64.b64encode(p.read_bytes()).decode()
    return (f'<clipPath id="k{idx}"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="#000" filter="url(#s)"/>'
            f'<image x="{x}" y="{y}" width="{w}" height="{h:.1f}" clip-path="url(#k{idx})" xlink:href="data:image/png;base64,{data}"/>')


def panel(key: str, inner: str, w=1200, h=600) -> str:
    i = [k for k, _ in HOLDS].index(key)
    c = COLOUR[key]
    a, b, t = SHAPE[i]
    big = f'<path d="{blob(w - 70, 90, 250 * a, 250 * b, 40 + i, t)}" fill="#fff" opacity=".16"/>'
    return svg(w, h, SHADOW + f'<rect width="{w}" height="{h}" fill="{c}"/>' + big + dots(30, 30, w, h, 60, "#fff", .28, 3.4) + inner, radius=26)


def card(x, y, w, h, r=16, fill="#fff") -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" filter="url(#s)"/>'


def pill(x, y, label, on=False, size=25) -> tuple[str, float]:
    t, w = text(label, x + 22, y + 35, size, INK if on else "#D9DAD3", "semi")
    return f'<rect x="{x}" y="{y}" width="{w + 44:.0f}" height="52" rx="26" fill="{LIME if on else "#2B2D29"}"/>' + t, w + 44


def glance() -> str:
    """Drawing of the strip (example figures), not a screenshot."""
    o = card(90, 120, 1020, 640, 22, "#191A17")
    o += text("Session", 140, 200, 28, "#9EA096")[0] + '<rect x="264" y="182" width="330" height="20" rx="10" fill="#34362F"/>' + f'<rect x="264" y="182" width="140" height="20" rx="10" fill="{LIME}"/>'
    o += text("42% used, resets at 3 PM", 622, 200, 28, PAPER, "semi")[0]
    x = 140
    for label, on in (("Auto", True), ("Small", False), ("Medium", False), ("Large", False), ("Off", False)):
        p, w = pill(x, 240, label, on)
        o += p
        x += w + 14
    o += text("Quick wording fix, so the small model is enough.", 140, 350, 28, "#9EA096")[0]
    o += f'<rect x="140" y="396" width="920" height="110" rx="16" fill="none" stroke="#4A4C46" stroke-width="3"/>'
    o += text("Fix the typo in the second heading", 172, 462, 31, PAPER)[0] + f'<rect x="700" y="434" width="4" height="36" fill="{LIME}"/>'
    return panel("glance", o)


def autopilot() -> str:
    """Drawing of the steps from idea to approved video, not a screenshot. Wide card."""
    W, H = 1200, 340
    steps = ["Idea", "Script", "Voices", "Pictures", "Video", "Your OK"]
    icon = {
        "Idea": '<circle r="19" cy="-5"/><path d="M-9 22h18M-6 31h12"/>',
        "Script": '<path d="M-21 -27h42v56h-42zM-11 -12h22M-11 1h22M-11 14h13"/>',
        "Voices": '<path d="M-25 -7v14M-12 -19v38M1 -29v58M14 -15v30M27 -6v12"/>',
        "Pictures": '<path d="M-28 -23h56v46h-56zM-28 13l18 -18l14 13l9 -8l15 14"/><circle cx="12" cy="-10" r="4"/>',
        "Video": '<path d="M-29 -22h58v44h-58zM-7 -11v22l18 -11z"/>',
        "Your OK": '<path d="M-20 1l13 14l28 -30"/>'}
    o, cw, gap = "", 160, 22
    x0 = (W - (cw * 6 + gap * 5)) / 2
    for i, s in enumerate(steps):
        x, last = x0 + i * (cw + gap), i == 5
        if i:
            o += f'<path d="M{x - gap - 2} 170h{gap + 4}" stroke="#fff" stroke-width="6"/>'
        o += card(x, 80, cw, 180, 20, LIME if last else "#fff")
        o += f'<g transform="translate({x + cw / 2} 150) scale(1.1)" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{icon[s]}</g>'
        o += text(s, x + cw / 2, 232, 25, INK, "bold", anchor="middle")[0]
    return panel("autopilot", o, W, H)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", type=Path, required=True)
    load_fonts(ap.parse_args().fonts)
    BUILD.mkdir(exist_ok=True)
    for dark in (False, True):
        for phone in (False, True):
            name = f"banner{'-phone' if phone else ''}-{'dark' if dark else 'light'}.svg"
            (ASSETS / name).write_text(banner(dark, phone), encoding="utf-8", newline="\n")
    for name, label in (("linkedin", "LinkedIn"), ("email", "Email")):
        (ASSETS / f"badge-{name}.svg").write_text(badge(name, label), encoding="utf-8", newline="\n")
    for key in ("lng", "sentiment", "film", "la-crime", "tripmate", "gre"):
        (BUILD / f"{key}.svg").write_text(panel(key, shot(key, 90, 70, 1020, 18)), encoding="utf-8")
    phones = shot("send-home", 150, 60, 270, 30, 1) + shot("send-week", 465, 60, 270, 30, 2) + shot("send-fingers", 780, 60, 270, 30, 3)
    (BUILD / "send.svg").write_text(panel("send", phones), encoding="utf-8")
    (BUILD / "glance.svg").write_text(glance(), encoding="utf-8")
    (BUILD / "autopilot.svg").write_text(autopilot(), encoding="utf-8")


if __name__ == "__main__":
    main()
