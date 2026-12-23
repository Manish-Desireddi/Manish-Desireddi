#!/usr/bin/env python3
"""Renders the committed SVG assets. Requires fontTools (pip install fonttools)."""
import math
import pathlib
import random
import string

import content as C
from kit import (CARD, CORAL, DUSK, EDGE, GOLD, INK, MAGENTA, MINT, MUTED, PEACH, PLUM, ROOT, SLANT, TEXT, W, at, data_uri, image,
                 measure, palm, subset_font, svg, t, wrap)

OUT = ROOT.parent / "assets"


def write(rel, markup):
    path = OUT / f"{rel}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(markup, encoding="utf-8", newline="\n")


def slant(x0, y):
    return x0 - SLANT * y


def poly(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


# --- Hero --------------------------------------------------------------------
def sky_defs(top, horizon):
    return (f'<linearGradient id="sky" gradientUnits="userSpaceOnUse" x1="0" y1="{top}" x2="0" y2="{horizon}">'
            f'<stop offset="0" stop-color="{DUSK}"/><stop offset=".3" stop-color="{PLUM}"/><stop offset=".58" stop-color="{MAGENTA}"/>'
            f'<stop offset=".82" stop-color="{CORAL}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>'
            f'<radialGradient id="halo"><stop offset="0" stop-color="{GOLD}" stop-opacity=".85"/><stop offset=".4" stop-color="{PEACH}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient>'
            '<filter id="soft" x="-20%" y="-120%" width="140%" height="340%"><feGaussianBlur stdDeviation="9 3"/></filter>')


def clouds(rng, x0, x1, y0, y1, count, color):
    out = ""
    for _ in range(count):
        x, y, w = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(70, 170)
        out += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{rng.uniform(4, 9):.1f}" fill="{color}"/>'
        out += f'<ellipse cx="{x + w * .3:.0f}" cy="{y - 7:.0f}" rx="{w * .5:.0f}" ry="{rng.uniform(4, 8):.1f}" fill="{color}"/>'
    return out


def banner():
    """Cover-art page: five panels cut in along the slant, then each camera keeps moving inside its panel."""
    h, gut, l1, l2 = 500, 3, 306, 632
    rng = random.Random(4)
    ls, rs = 250, 238  # where the side columns split

    def panel(pid, pts, inner, cls, delay):
        return (f'<clipPath id="{pid}"><polygon points="{poly(pts)}"/></clipPath>'
                f'<g {at(delay, cls)}><g clip-path="url(#{pid})">{inner}</g></g>')

    a = [(0, 0), (l1 - gut, 0), (slant(l1, ls - 22) - gut, ls - 22), (0, ls)]
    b = [(0, ls + 6), (slant(l1, ls - 16) - gut, ls - 16), (slant(l1, h) - gut, h), (0, h)]
    c = [(l1 + gut, 0), (l2 - gut, 0), (slant(l2, h) - gut, h), (slant(l1, h) + gut, h)]
    d = [(l2 + gut, 0), (W, 0), (W, rs + 20), (slant(l2, rs) + gut, rs)]
    e = [(slant(l2, rs + 6) + gut, rs + 6), (W, rs + 26), (W, h), (slant(l2, h) + gut, h)]

    fw, fh, frames = 372, 258, 22
    desk = image("desk.webp", -170, -4, 490, 292, 'class="camA"')
    monitor = image("monitor.webp", -20, 236, 340, 362, 'class="camB"')
    drift = (f'<g class="film"><image x="560" y="0" width="{fw}" height="{fh * frames}" preserveAspectRatio="none" '
             f'href="{data_uri("drift.webp")}"/></g>'
             '<rect x="560" width="320" height="262" fill="url(#dusk)" style="mix-blend-mode:lighten"/>')
    stage = image("stage.webp", 560, 238, 440, 275, 'class="camC"')

    horizon = 356
    centre = (
        f'<rect x="250" width="400" height="{horizon}" fill="url(#sky)"/>'
        f'<g class="deep"><circle cx="545" cy="250" r="190" fill="url(#halo)"/><circle cx="545" cy="262" r="46" fill="{GOLD}"/></g>'
        f'<g class="cloudA" filter="url(#soft)">{clouds(rng, 230, 760, 60, 170, 6, "#F58A8F")}</g>'
        f'<g class="cloudB" filter="url(#soft)">{clouds(rng, 230, 760, 190, 300, 6, "#FFD0A0")}</g>'
        f'<rect x="250" y="{horizon}" width="400" height="150" fill="{PLUM}"/>'
        f'<g class="mid">{palm(306, 420, 262, 22, 84, "#2A1038", 7)}{palm(610, 420, 214, -10, 66, "#3A1545", 6)}{palm(566, 420, 160, 8, 46, "#4A1B4E", 5.2)}</g>'
        f'<g class="near">{image("portrait.webp", 182, 92, 594, 409)}</g>'
    )
    name = "MANISH DESIREDDI"
    size = 74
    while measure(name, "D", size) > W - 60:
        size -= .5
    body = (
        f'<rect width="{W}" height="{h}" fill="{INK}"/>'
        + panel("pa", a, desk, "cutl", .1)
        + panel("pd", d, drift, "cutr", .25)
        + panel("pb", b, monitor, "cutl", .4)
        + panel("pe", e, stage, "cutr", .55)
        + f'<g {at(0, "in")}><clipPath id="pc"><polygon points="{poly(c)}"/></clipPath><g clip-path="url(#pc)">{centre}</g></g>'
        + f'<rect y="270" width="{W}" height="230" fill="url(#scrim)"/>'
        + f'<g {at(.95)}>{t(W / 2, 438, name, "D", size, "url(#lettersky)", "middle", 0)}</g>'
        + f'<g {at(1.2)}>{t(W / 2, 474, "AI & FULL-STACK ENGINEER", "O", 21, TEXT, "middle", 5)}</g>'
    )
    defs = (
        sky_defs(0, horizon)
        + f'<linearGradient id="scrim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity="0"/><stop offset=".62" stop-color="{INK}" stop-opacity=".86"/><stop offset="1" stop-color="{INK}"/></linearGradient>'
        f'<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#20104A"/><stop offset=".55" stop-color="#6A2560"/><stop offset="1" stop-color="#2A1230"/></linearGradient>'
        f'<linearGradient id="lettersky" gradientUnits="userSpaceOnUse" x1="0" y1="384" x2="0" y2="440"><stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="{CORAL}"/><stop offset="1" stop-color="#E0457F"/></linearGradient>'
    )
    css = (
        f".film{{animation:film 2.4s steps({frames}) infinite}}@keyframes film{{to{{transform:translateY(-{fh * frames}px)}}}}"
        ".camA{animation:camA 18s ease-in-out infinite alternate}@keyframes camA{to{transform:translate(34px,-6px)}}"
        ".camB{animation:camB 20s ease-in-out infinite alternate}@keyframes camB{to{transform:translate(-14px,-40px)}}"
        ".camC{animation:camC 16s ease-in-out infinite alternate}@keyframes camC{to{transform:translateX(-92px)}}"
        # nearer planes travel further: that difference is what makes the panel read as deep
        ".deep{animation:deep 14s ease-in-out infinite alternate}@keyframes deep{to{transform:translateX(3px)}}"
        ".mid{animation:mid 14s ease-in-out infinite alternate}@keyframes mid{to{transform:translateX(-9px)}}"
        ".near{animation:near 14s ease-in-out infinite alternate}@keyframes near{to{transform:translateX(-20px)}}"
        ".cloudA{animation:cloud 60s linear infinite alternate}.cloudB{animation:cloud 38s linear infinite alternate}@keyframes cloud{to{transform:translateX(-120px)}}"
    )
    return svg(W, h, body, defs, css, "Manish Desireddi, AI and Full-Stack Engineer")


# --- Chapter headers ----------------------------------------------------------
def header(key, num, title, sub):
    h, x0 = 124, 588
    pts = [(slant(x0, 0) + 26, 0), (W, 0), (W, h), (slant(x0, h) - 26, h)]
    size = 34
    while measure(title, "D", size) > 520:
        size -= .5
    body = (
        f'<rect width="{W}" height="{h}" fill="{INK}"/>'
        f'<clipPath id="art"><polygon points="{poly(pts)}"/></clipPath>'
        f'<g {at(.1, "cutr")}><g clip-path="url(#art)">{image(f"h-{key}.webp", 550, -10, 340, 152)}</g></g>'
        f'<g {at(.25)}>{t(24, 36, f"CHAPTER {num}", "O", 15, PEACH, "", 3)}</g>'
        f'<g {at(.35)}>{t(23, 74, title, "D", size, "#fff")}</g>'
        f'<rect class="growx" style="animation-delay:.5s" x="24" y="85" width="64" height="4" fill="url(#sun)"/>'
        f'<g {at(.6)}>{t(24, 110, sub, "I", 15, MUTED)}</g>'
    )
    return svg(W, h, body, "", "", f"Chapter {num}: {title}. {sub}")


# --- Identity -----------------------------------------------------------------
def ramp(stops, u):
    """Interpolate a list of hex colours at u in 0..1."""
    k = min(int(u * (len(stops) - 1)), len(stops) - 2)
    f = u * (len(stops) - 1) - k
    a, b = (tuple(int(s[i:i + 2], 16) for i in (1, 3, 5)) for s in stops[k:k + 2])
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * f) for p, q in zip(a, b))


def profile_card():
    rows = (ROOT / "portrait.txt").read_text(encoding="utf-8").splitlines()
    h, pw = 470, 372
    lh, cw = 3.42, 2.06
    dense, mid = set("@%#"), set("*+=-:")
    px, py = (pw - len(rows[0]) * cw) / 2, 17
    art = ""
    for i, row in enumerate(rows):
        u = i / (len(rows) - 1)
        shades = {"d": ramp([GOLD, PEACH, CORAL, "#F0508A"], u), "m": ramp(["#E0604F", MAGENTA, "#A8347A", "#8C3488"], u), "l": ramp(["#3A2266", "#4A1F58", "#33153F"], u)}
        runs, cur, kind = [], "", None
        for ch in row:
            k = "d" if ch in dense else "m" if ch in mid else "l"
            if cur and k != kind:
                runs.append((kind, cur))
                cur = ""
            kind, cur = k, cur + ch
        runs.append((kind, cur))
        spans = "".join(f'<tspan fill="{shades[k]}">{s}</tspan>' for k, s in runs)
        art += f'<text x="{px:.1f}" y="{py + (i + 1) * lh:.1f}" textLength="{len(row) * cw:.1f}">{spans}</text>'
    x = pw + 40
    slope = SLANT * h
    body = (
        f'<rect width="{W}" height="{h}" fill="{CARD}"/>'
        f'<clipPath id="ap"><polygon points="0,0 {pw + 14},0 {pw + 14 - slope:.0f},{h} 0,{h}"/></clipPath>'
        f'<g clip-path="url(#ap)"><rect width="{pw + 14}" height="{h}" fill="{DUSK}"/>'
        f'<g class="develop" font-family="Consolas,Menlo,\'DejaVu Sans Mono\',monospace" font-size="{lh}" font-weight="700" xml:space="preserve">{art}</g></g>'
        f'<g {at(.3)}>{t(x, 62, "OPERATOR FILE", "O", 15, PEACH, "", 3)}</g>'
        f'<g {at(.4)}>{t(x - 2, 104, "Manish Desireddi", "D", 34, "#fff")}</g>'
        f'<rect class="growx" style="animation-delay:.55s" x="{x}" y="120" width="64" height="4" fill="url(#sun)"/>'
    )
    y = 164
    for i, (k, v) in enumerate(C.FILE_ROWS):
        body += (f'<g {at(.65 + i * .09)}>{t(x, y, k, "O", 13, MUTED, "", 1.5)}{t(x + 92, y, v, "J", 15.5, TEXT)}'
                 f'<rect x="{x}" y="{y + 13}" width="{W - x - 32}" height="1" fill="{EDGE}"/></g>')
        y += 40
    body += (f'<g {at(1.3)}><rect x="{x}" y="{y - 6}" width="190" height="34" fill="{MINT}"/>'
             f'{t(x + 95, y + 17, "AVAILABLE FOR HIRE", "O", 15, INK, "middle", 1.6)}</g>')
    css = ".develop{animation:develop 2.6s cubic-bezier(.4,0,.3,1) .2s both}@keyframes develop{from{clip-path:inset(0 0 100% 0)}}"
    return svg(W, h, body, "", css, "Operator file for Manish Desireddi with an ASCII portrait")


def stat_tiles():
    h, gap = 112, 10
    tw = (W - gap * 3) / 4
    body = ""
    for i, (value, label, sub) in enumerate(C.STATS):
        x = i * (tw + gap)
        body += (f'<g transform="translate({x:.1f},0)"><g {at(.1 + i * .1)}><polygon points="{poly([(8, 0), (tw, 0), (tw - 8, h), (0, h)])}" fill="{CARD}"/>'
                 f'{t(24, 54, value, "D", 34, ["#FF7DB0", PEACH, MINT, GOLD][i])}{t(24, 79, label, "O", 15, TEXT, "", 1.5)}{t(24, 98, sub, "I", 13, MUTED)}</g></g>')
    return svg(W, h, body, "", "", "11 months at Nokia, 6 projects, 2 merged upstream pull requests, 10 certifications")


# --- Experience ---------------------------------------------------------------
def experience():
    """The line draws downward and each entry lands as the line reaches it."""
    x0, size, lh, draw = 72, 15, 22, 2.0
    y, rows = 156, []
    for p in C.EXPERIENCE_POINTS:
        lines = wrap(p, "I", size, W - x0 - 44)
        rows.append((y, lines))
        y += len(lines) * lh + 16
    h = y + 4
    top = 40
    span = rows[-1][0] - top
    body = (
        f'<rect width="{W}" height="{h}" fill="{CARD}"/>'
        f'<rect class="growy" style="animation-duration:{draw}s;animation-delay:.3s" x="37" y="{top}" width="3" height="{span}" fill="url(#sunv)"/>'
        f'<g {at(.1)}>{t(x0, 50, "Nokia Solutions and Networks", "D", 24, "#fff")}</g>'
        f'<g {at(.2)}>{t(x0, 80, "Student Intern", "J", 17, PEACH)}{t(W - 32, 80, "AUG 2025 – JUN 2026  ·  BENGALURU", "O", 15, MUTED, "end", 1)}</g>'
        f'<g {at(.3)}>{t(x0, 106, "AI Automation for Performance, Verification and Validation", "I", 15, MUTED)}</g>'
        f'<circle cx="38.5" cy="42" r="8" fill="{GOLD}"/>'
    )
    for ry, lines in rows:
        body += f'<g {at(.3 + draw * (ry - top) / span)}><circle cx="38.5" cy="{ry - 5}" r="5" fill="{CARD}" stroke="{CORAL}" stroke-width="3"/>'
        body += "".join(t(x0, ry + j * lh, line, "I", size, TEXT) for j, line in enumerate(lines)) + "</g>"
    return svg(W, h, body, "", "", "Student Intern, Nokia Solutions and Networks, August 2025 to June 2026")


# --- Project cards ------------------------------------------------------------
CW = 412
LIGHT = {  # each card is the same sky at a different hour, dawn to night
    "subq": ("#F7A072", "#D9486E"), "eta": ("#FFB067", "#E0524F"), "3d": ("#E8628A", "#7A2A78"),
    "commerce": ("#F07B5F", "#A02F6B"), "healing": ("#A03A78", "#40205F"), "aura": ("#5B3A8C", "#1D1140"),
}


def motif(pid):
    """One small moving diagram per project, showing what the system does."""
    ink = '#fff'
    if pid == "subq":  # a stream passing through a fixed-size window
        rng = random.Random(3)
        bars = "".join(f'<rect class="bar" style="animation-delay:-{rng.uniform(0, 1.6):.2f}s" x="{24 + i * 9}" y="{58 - bh / 2:.0f}" width="4" height="{bh}" rx="2" fill="{ink}" opacity="{1 if 14 <= i < 26 else .4}"/>'
                       for i, bh in enumerate(rng.randint(14, 58) for _ in range(41)))
        return bars + f'<rect x="146" y="20" width="110" height="76" fill="none" stroke="{ink}" stroke-width="2.5"/>', \
            ".bar{transform-box:fill-box;transform-origin:center;animation:bar 1.6s ease-in-out infinite alternate}@keyframes bar{to{transform:scaleY(.35)}}"
    if pid == "eta":  # a shipment crossing stages, the delay band widening behind it
        stops = [(40, 78), (146, 44), (262, 70), (372, 34)]
        path = "M" + "L".join(f"{x},{y}" for x, y in stops)
        band = "M40,78L146,38L262,56L372,10L372,58L262,84L146,50Z"
        return (f'<path d="{band}" fill="{ink}" opacity=".22"/><path d="{path}" fill="none" stroke="{ink}" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{LIGHT["eta"][1]}" stroke="{ink}" stroke-width="2.5"/>' for x, y in stops)
                + f'<circle class="ship" r="9" fill="{ink}"/>'), \
            f".ship{{offset-path:path('{path}');animation:ship 6s ease-in-out infinite}}@keyframes ship{{0%{{offset-distance:0%}}85%,100%{{offset-distance:100%}}}}"
    if pid == "3d":  # a prompt line becoming a mesh
        top, right, left, mid, bot = (262, 14), (322, 40), (202, 40), (262, 60), (262, 106)
        lr, ll = (322, 80), (202, 80)
        edges = [(top, right), (right, mid), (mid, left), (left, top), (left, ll), (ll, bot), (bot, lr), (lr, right), (mid, bot), (left, right), (ll, mid), (mid, lr)]
        lines = "".join(f'<path class="edge" style="animation-delay:{.5 + i * .16:.2f}s" pathLength="1" d="M{a[0]},{a[1]}L{b[0]},{b[1]}" stroke="{ink}" stroke-width="{2.5 if i < 9 else 1.2}" stroke-linecap="round"/>' for i, (a, b) in enumerate(edges))
        words = "".join(f'<rect class="growx" style="animation-delay:{.1 + i * .12:.2f}s" x="60" y="{36 + i * 17}" width="{w}" height="7" fill="{ink}" opacity=".85"/>' for i, w in enumerate((92, 70, 50)))
        return words + lines, ".edge{stroke-dasharray:1;animation:edge .5s ease-out both}@keyframes edge{from{stroke-dashoffset:1}}"
    if pid == "commerce":  # offers passed between three agents until they agree
        n = [(86, 78), (206, 30), (326, 78)]
        wires = f'<path d="M86,78L206,30L326,78Z" fill="none" stroke="{ink}" stroke-width="2" opacity=".5"/>'
        nodes = "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{LIGHT["commerce"][1]}" stroke="{ink}" stroke-width="2.5"/>' for x, y in n)
        marks = f'<path d="M79,78h14M199,30h14M206,23v14M319,78l5,5 9,-10" fill="none" stroke="{ink}" stroke-width="2.5"/>'
        return wires + f'<rect class="offer" x="-6" y="-6" width="12" height="12" fill="{GOLD}"/>' + nodes + marks, \
            ".offer{offset-path:path('M86,78L206,30L326,78L86,78');offset-rotate:0deg;animation:offer 5s ease-in-out infinite}@keyframes offer{to{offset-distance:100%}}"
    if pid == "healing":  # a broken locator is re-pointed at the element that moved
        node = lambda x, y, on=True: f'<rect x="{x - 21}" y="{y - 9}" width="42" height="18" fill="{ink if on else "none"}" stroke="{ink}" stroke-width="2"/>'
        return (f'<path d="M206,24V44M96,58V44H316V58M206,44V58" fill="none" stroke="{ink}" stroke-width="2"/>'
                + node(206, 18) + node(96, 66) + f'<rect x="185" y="57" width="42" height="18" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="4 4"/>'
                + f'<rect class="moved" x="295" y="57" width="42" height="18" fill="{MINT}"/>'
                + f'<path class="aim" d="M0,0l16,7-7,3-3,7z" fill="{ink}" stroke="{LIGHT["healing"][1]}" stroke-width="1"/>'), \
            (".aim{transform:translate(318px,72px);animation:aim 5s cubic-bezier(.5,0,.2,1) infinite}@keyframes aim{0%,30%{transform:translate(204px,72px)}55%,100%{transform:translate(318px,72px)}}"
             ".moved{animation:moved 5s infinite}@keyframes moved{0%,52%{opacity:.35}58%,100%{opacity:1}}")
    # aura: a globe that answers a voice
    rings = "".join(f'<circle class="ring" style="animation-delay:-{i * 1.2:.1f}s" cx="206" cy="56" r="34" fill="none" stroke="{PEACH}" stroke-width="2"/>' for i in range(3))
    globe = (f'<circle cx="206" cy="56" r="34" fill="{LIGHT["aura"][1]}" stroke="{ink}" stroke-width="2.5"/>'
             f'<path d="M172,56H240M178,38H234M178,74H234" stroke="{ink}" stroke-width="1.3" opacity=".8"/>'
             + "".join(f'<ellipse class="mer" style="animation-delay:-{i * 2}s" cx="206" cy="56" rx="34" ry="34" fill="none" stroke="{ink}" stroke-width="1.3" opacity=".8"/>' for i in range(3)))
    return rings + globe, (".ring{transform-box:fill-box;transform-origin:center;opacity:0;animation:ring 3.6s ease-out infinite}@keyframes ring{0%{opacity:.9;transform:none}100%{opacity:0;transform:scale(2.6)}}"
                           ".mer{transform-box:fill-box;transform-origin:center;animation:mer 6s linear infinite}@keyframes mer{0%{transform:scaleX(1)}50%{transform:scaleX(-1)}100%{transform:scaleX(1)}}")


def project(p, i):
    h, band, size, lh = 316, 114, 14.5, 21
    c1, c2 = LIGHT[p["id"]]
    art, css = motif(p["id"])
    lines = wrap(p["desc"], "I", size, CW - 44)
    assert len(lines) <= 3, p["id"]
    sw = measure(p["status"], "O", 13, 1) + 20
    d = (i % 2) * .12
    body = (
        f'<rect width="{CW}" height="{h}" fill="{CARD}"/>'
        f'<clipPath id="b"><polygon points="0,0 {CW},0 {CW},{band - 14} 0,{band}"/></clipPath>'
        f'<g {at(d, "in")}><g clip-path="url(#b)"><rect width="{CW}" height="{band}" fill="url(#hour)"/><g transform="translate(0,-4)">{art}</g></g></g>'
        f'<g {at(d + .2)}><rect x="{CW - sw - 14:.1f}" y="{band - 22}" width="{sw:.1f}" height="24" fill="{INK}"/>{t(CW - 14 - sw / 2 + .5, band - 5, p["status"], "O", 13, "#fff", "middle", 1)}</g>'
        f'<g {at(d + .25)}>{t(22, band + 36, p["title"], "D", 17.5, "#fff")}</g>'
        f'<g {at(d + .35)}>' + "".join(t(22, band + 64 + j * lh, line, "I", size, TEXT) for j, line in enumerate(lines)) + "</g>"
    )
    y = h - 58
    col = (CW - 44) / 3
    sizes = min(18, *(18 * (col - 8) / measure(v, "D", 18) for v, _ in p["metrics"]))
    body += f'<g {at(d + .5)}>' + "".join(
        t(22 + k * col, y, v, "D", round(sizes if measure(v, "D", 15) > col - 8 else min(sizes * 1.15, 16), 1), PEACH) + t(22 + k * col, y + 17, label, "I", 12.5, MUTED)
        for k, (v, label) in enumerate(p["metrics"])) + "</g>"
    body += f'<g {at(d + .6)}>{t(22, h - 15, p["tags"], "O", 13, MUTED, "", .4)}</g>'
    defs = f'<linearGradient id="hour" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    return svg(CW, h, body, defs, css, f'{p["title"]}: {p["desc"]}')


# --- Open source --------------------------------------------------------------
def pull_request(p, i):
    h, size, lh = 320, 14.5, 21
    d = (i % 2) * .12
    title = wrap(p["title"], "D", 17, CW - 44)
    desc = wrap(p["desc"], "I", size, CW - 44)
    assert len(title) <= 2 and len(desc) <= 4, p["id"]
    ty = 72
    dy = ty + 2 * 23 + 6
    body = (
        f'<rect width="{CW}" height="{h}" fill="{CARD}"/><rect width="{CW}" height="4" fill="url(#sun)"/>'
        f'<g {at(d + .1)}>{t(22, 38, p["repo"], "J", 15, PEACH)}{t(CW - 22, 38, p["num"], "O", 16, MUTED, "end", .5)}</g>'
        f'<g {at(d + .2)}>' + "".join(t(22, ty + j * 23, s, "D", 17, "#fff") for j, s in enumerate(title)) + "</g>"
        f'<g {at(d + .3)}>' + "".join(t(22, dy + j * lh, s, "I", size, TEXT) for j, s in enumerate(desc)) + "</g>"
    )
    y = 234
    facts = [(f'+{p["add"]}', "added", MINT), (f'-{p["rem"]}', "removed", "#FF8A8A"), (str(p["files"]), "files", TEXT), (str(p["days"]), "days to merge", TEXT)]
    x = 22
    for k, (v, label, color) in enumerate(facts):
        body += f'<g {at(d + .4 + k * .06)}>{t(x, y, v, "D", 18, color)}{t(x, y + 17, label, "I", 12.5, MUTED)}</g>'
        x += 92
    # the pull request travels its real lifecycle: opened, reviewed, merged
    ly, x1, x2, x3 = 280, 30, CW / 2, CW - 30
    body += (f'<rect x="{x1}" y="{ly - 1.5}" width="{x3 - x1}" height="3" fill="{EDGE}"/>'
             f'<rect class="growx" style="animation-duration:1.6s;animation-delay:{d + .6:.2f}s" x="{x1}" y="{ly - 1.5}" width="{x3 - x1}" height="3" fill="url(#sun)"/>')
    for k, (cx, label, anchor, tx) in enumerate(((x1, f'Opened {p["opened"]}', "", 22), (x2, "Reviewed", "middle", x2), (x3, f'Merged {p["merged"]}', "end", CW - 22))):
        body += f'<g {at(d + .6 + k * .75, "in")}><circle cx="{cx}" cy="{ly}" r="7" fill="{MINT if k == 2 else CORAL}" stroke="{CARD}" stroke-width="3"/>{t(tx, ly + 26, label, "J", 12.5, MINT if k == 2 else TEXT, anchor)}</g>'
    return svg(CW, h, body, "", "", f'{p["repo"]} {p["num"]}, merged {p["merged"]}: {p["title"]}')


# --- Capabilities -------------------------------------------------------------
def capability(c, i):
    h, size, lh = 232, 14.5, 21
    d = (i % 2) * .12
    desc = wrap(c["desc"], "I", size, CW - 46)
    proof = wrap(c["proof"], "J", 14, CW - 46)
    assert len(desc) <= 3 and len(proof) <= 3, c["id"]
    body = (
        f'<rect width="{CW}" height="{h}" fill="{CARD}"/><rect class="growy" style="animation-duration:.8s;animation-delay:{d:.2f}s" width="5" height="{h}" fill="url(#sunv)"/>'
        f'<g {at(d + .1)}>{t(24, 32, c["cat"], "O", 13, PEACH, "", 1.6)}</g>'
        f'<g {at(d + .2)}>{t(23, 60, c["title"], "D", 18.5, "#fff")}</g>'
        f'<g {at(d + .3)}>' + "".join(t(24, 88 + j * lh, s, "I", size, TEXT) for j, s in enumerate(desc)) + "</g>"
        f'<g {at(d + .5)}><rect x="24" y="152" width="{CW - 46}" height="1" fill="{EDGE}"/>{t(24, 174, "IN PRACTICE", "O", 12.5, MUTED, "", 1.6)}'
        + "".join(t(24, 196 + j * 19, s, "J", 14, GOLD) for j, s in enumerate(proof)) + "</g>"
    )
    return svg(CW, h, body, "", "", f'{c["title"]}: {c["desc"]} In practice: {c["proof"]}')


def tape():
    """Two strips of printed tape pulled in opposite directions."""
    h, size = 128, 19
    body, css = "", ""
    for r, items in enumerate(C.TAPE):
        strip, x = "", 0.0
        for name in items:
            strip += t(x, 27, name.upper(), "D", size, INK) + f'<circle cx="{x + measure(name.upper(), "D", size) + 17:.1f}" cy="20" r="4" fill="{INK}"/>'
            x += measure(name.upper(), "D", size) + 34
        a, b = (0, -x) if r == 0 else (-x, 0)
        css += f".s{r}{{animation:s{r} {x / 34:.0f}s linear infinite}}@keyframes s{r}{{from{{transform:translateX({a:.1f}px)}}to{{transform:translateX({b:.1f}px)}}}}"
        body += (f'<g transform="translate(0,{(18, 68)[r]}) rotate({(-1.4, 1.2)[r]} 440 20)"><rect x="-20" width="920" height="40" fill="{("url(#sun)", GOLD)[r]}"/>'
                 f'<g class="s{r}">{strip}<g transform="translate({x:.1f},0)">{strip}</g></g></g>')
    body = f'<rect width="{W}" height="{h}" fill="{INK}"/>{body}'
    return svg(W, h, body, "", css, "Technology stack: " + ", ".join(sum(C.TAPE, [])))


def button(label):
    h, w = 44, round(measure(label, "D", 14, .6) + 44)
    body = (f'<g {at(.1)}><polygon points="{poly([(6, 0), (w, 0), (w - 6, h), (0, h)])}" fill="url(#sun)"/>'
            f'{t(w / 2 + .3, 27, label, "D", 14, INK, "middle", .6)}</g>')
    return svg(w, h, body, "", "", label.title())


# --- End credits ----------------------------------------------------------------
def footer():
    """Closing shot: the sun goes down over the water while the credits roll."""
    h, bar, hor = 430, 26, 262
    rng = random.Random(9)
    sx = 452
    glitter = ""
    for k in range(34):
        u = (k + .5) / 34
        y = hor + 4 + u * u * (h - bar - hor - 4)
        spread = 12 + 92 * u
        w = 8 + 40 * u * rng.uniform(.6, 1.3)
        glitter += (f'<ellipse class="glint" style="animation-delay:-{rng.uniform(0, 3):.2f}s;animation-duration:{rng.uniform(1.8, 3.4):.2f}s" '
                    f'cx="{sx + rng.uniform(-spread, spread):.1f}" cy="{y:.1f}" rx="{w:.1f}" ry="{.9 + 1.9 * u:.1f}" fill="{GOLD if k % 3 else PEACH}"/>')
    swell = ""
    for k, (y, amp, dur, color) in enumerate(((hor + 26, 3, 15, "#8A2F66"), (hor + 58, 5, 11, "#5F2358"), (hor + 98, 7, 8, "#3A1748"))):
        lam = 110
        d = f"M-{lam},{y}" + "".join(f"q{lam / 4},{-amp} {lam / 2},0t{lam / 2},0" for _ in range(W // lam + 3)) + f"V{h}H-{lam}Z"
        swell += f'<path class="swell" style="animation-duration:{dur}s" d="{d}" fill="{color}" opacity=".55"/>'
    birds = "".join(
        f'<g transform="translate({dx},{dy}) scale({s})"><path class="wing" style="animation-delay:-{k * .17:.2f}s" d="M0,0C-6,-9 -16,-10 -25,-4C-16,-6 -8,-3 0,3C8,-3 16,-6 25,-4C16,-10 6,-9 0,0Z" fill="#2A1038"/></g>'
        for k, (dx, dy, s) in enumerate(((0, 0, .62), (-32, 11, .56), (30, 13, .56), (-62, 23, .5), (60, 27, .5))))
    pitch, roll = 66, ""
    for k, (role, name) in enumerate(C.CREDITS):
        y = 18 + k * pitch
        roll += t(222, y, role, "O", 13, PEACH, "middle", 2) + t(222, y + 25, name, "D", 18, "#fff", "middle")
    period = len(C.CREDITS) * pitch + 40
    body = (
        f'<rect width="{W}" height="{h}" fill="{INK}"/><clipPath id="shot"><rect y="{bar}" width="{W}" height="{h - 2 * bar}"/></clipPath>'
        f'<g clip-path="url(#shot)"><rect width="{W}" height="{hor}" fill="url(#sky)"/>'
        f'<clipPath id="above"><rect width="{W}" height="{hor}"/></clipPath>'
        f'<g clip-path="url(#above)"><g class="set"><circle cx="{sx}" cy="{hor - 30}" r="230" fill="url(#halo)"/><circle cx="{sx}" cy="{hor - 26}" r="54" fill="{GOLD}"/></g></g>'
        f'<g class="cloudA" filter="url(#soft)">{clouds(rng, 200, 1000, 60, 130, 7, "#E8718C")}</g><g class="cloudB" filter="url(#soft)">{clouds(rng, 200, 1000, 150, 225, 7, "#FFC79A")}</g>'
        f'<g class="flock">{birds}</g>'
        f'<rect y="{hor}" width="{W}" height="{h - hor}" fill="url(#sea)"/>{swell}<g>{glitter}</g>'
        f'<rect width="470" height="{h}" fill="url(#side)"/>'
        f'{palm(18, h, 318, 34, 108, INK, 7.5)}{palm(74, h, 196, 22, 74, "#1C0D2B", 6)}'
        f'<g class="near">{image("host.webp", 404, 104, 512, 300)}</g>'
        f'<g mask="url(#rollmask)"><g transform="translate(0,96)"><g class="roll">{roll}<g transform="translate(0,{period})">{roll}</g></g></g></g></g>'
        f'<g {at(.2, "in")}>{t(222, 74, "END CREDITS", "D", 26, "#fff", "middle")}</g>'
    )
    defs = (
        sky_defs(0, hor)
        + f'<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D4586A"/><stop offset=".35" stop-color="#7A2C62"/><stop offset="1" stop-color="{DUSK}"/></linearGradient>'
        f'<linearGradient id="side" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{DUSK}" stop-opacity=".9"/><stop offset=".65" stop-color="{DUSK}" stop-opacity=".66"/><stop offset="1" stop-color="{DUSK}" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".12" stop-color="#fff"/><stop offset=".84" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
        f'<mask id="rollmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{h}"><rect y="88" width="450" height="{h - bar - 90}" fill="url(#fade)"/></mask>'
    )
    css = (
        ".set{animation:set 40s ease-in-out infinite alternate}@keyframes set{to{transform:translateY(34px)}}"
        ".glint{transform-box:fill-box;transform-origin:center;animation:glint 2.4s ease-in-out infinite alternate}@keyframes glint{from{transform:scaleX(1);opacity:.95}to{transform:scaleX(.25);opacity:.35}}"
        ".swell{animation:swell linear infinite}@keyframes swell{to{transform:translateX(110px)}}"
        ".flock{transform:translate(620px,96px);animation:flock 34s linear infinite}@keyframes flock{from{transform:translate(960px,120px)}to{transform:translate(-120px,70px)}}"
        ".wing{transform-box:fill-box;transform-origin:center 40%;animation:wing .8s ease-in-out infinite alternate}@keyframes wing{to{transform:scaleY(-.55)}}"
        ".cloudA{animation:cloud 70s linear infinite alternate}.cloudB{animation:cloud 44s linear infinite alternate}@keyframes cloud{to{transform:translateX(-130px)}}"
        ".near{animation:near 12s ease-in-out infinite alternate}@keyframes near{to{transform:translateX(-8px)}}"
        f".roll{{animation:roll {period / 17:.0f}s linear infinite}}@keyframes roll{{to{{transform:translateY(-{period}px)}}}}"
    )
    return svg(W, h, body, defs, css, "End credits. Directed and engineered by Manish Desireddi")


def main():
    for old in OUT.rglob("*.svg"):
        old.unlink()
    for key, num, title, sub in C.CHAPTERS:
        write(f"headers/{num}-{key}", header(key, num, title, sub))
    write("banner", banner())
    write("footer", footer())
    write("profile-card", profile_card())
    write("stat-tiles", stat_tiles())
    write("experience", experience())
    write("tape", tape())
    for i, p in enumerate(C.PROJECTS):
        write(f"projects/{p['id']}", project(p, i))
    for i, p in enumerate(C.PULL_REQUESTS):
        write(f"open-source/{p['id']}", pull_request(p, i))
    for i, c in enumerate(C.CAPABILITIES):
        write(f"capabilities/{c['id']}", capability(c, i))
    for key, label in C.BUTTONS:
        write(f"buttons/{key}", button(label))
    # printable ASCII plus the separators used in the live images
    for font in "DOIJ":
        (ROOT / "fonts" / f"live-{font}.woff").write_bytes(subset_font(font, string.printable.strip() + " ·–"))
    files = list(OUT.rglob("*.svg"))
    print(f"{len(files)} assets, {sum(f.stat().st_size for f in files) // 1024} KB")


if __name__ == "__main__":
    main()
