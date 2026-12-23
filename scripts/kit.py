"""Shared SVG primitives for the profile README.

Motion rules:
  1. Base styles are the final state; animations only describe the way in, so blocked or reduced
     motion still shows complete content.
  2. Entrances behave like panels being cut into a page: they travel along the slant, once.
  3. Only things that move in the real world keep moving: water, clouds, palms, footage, credits.
"""
import base64
import functools
import io
import math
import pathlib
import re
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent
W = 880
SLANT = 0.072  # horizontal shift per pixel of height, shared by every slanted edge

INK, CARD, EDGE = "#0B0710", "#171020", "#33243F"
TEXT, MUTED = "#F5EDF2", "#B3A3B5"
DUSK, PLUM, MAGENTA, CORAL, PEACH, GOLD = "#1D1140", "#5A1F63", "#C2377E", "#FF6B5E", "#FFA873", "#FFDFA6"
MINT = "#6FE0B0"

FONT_FILES = {"D": "ArchivoBlack.woff", "O": "Oswald-600.woff", "I": "Inter-400.woff", "J": "Inter-600.woff"}
FALLBACK = {"D": "'Arial Black',Impact,sans-serif", "O": "'Arial Narrow',Impact,sans-serif",
            "I": "'Segoe UI',Helvetica,Arial,sans-serif", "J": "'Segoe UI Semibold',Helvetica,Arial,sans-serif"}


def esc(text):
    return escape(str(text), {'"': "&quot;"})


@functools.lru_cache(maxsize=None)
def _metrics(font):
    from fontTools.ttLib import TTFont
    f = TTFont(ROOT / "fonts" / FONT_FILES[font])
    return f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm


def measure(text, font, size, spacing=0.0):
    cmap, hmtx, upm = _metrics(font)
    missing = {c for c in text if ord(c) not in cmap}
    if missing:
        raise ValueError(f"{FONT_FILES[font]} has no glyph for {missing!r} in {text!r}")
    return sum(hmtx[cmap[ord(c)]][0] for c in text) * size / upm + spacing * len(text)


def wrap(text, font, size, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and measure(trial, font, size) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


@functools.lru_cache(maxsize=None)
def subset_font(font, chars):
    """Subset to the glyphs one image uses. Images loaded through <img> cannot fetch web fonts."""
    from fontTools import subset
    options = subset.Options()
    options.flavor = "woff"
    options.layout_features = ["kern"]
    f = subset.load_font(str(ROOT / "fonts" / FONT_FILES[font]), options)
    s = subset.Subsetter(options)
    s.populate(text=chars)
    s.subset(f)
    out = io.BytesIO()
    subset.save_font(f, out, options)
    return out.getvalue()


def font_css(body, prebuilt=False):
    chars = "".join(sorted(set("".join(re.findall(r">([^<]+)<", body)).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))))
    css = ""
    for font in FONT_FILES:
        if f'font-family="{font},' not in body:
            continue
        # the hourly workflow has no fontTools, so live images use subsets built with the static assets
        data = (ROOT / "fonts" / f"live-{font}.woff").read_bytes() if prebuilt else subset_font(font, chars)
        css += f"@font-face{{font-family:{font};src:url(data:font/woff;base64,{base64.b64encode(data).decode()})}}"
    return css


BASE_CSS = """
.up{animation:up .7s cubic-bezier(.2,.8,.2,1) both}
@keyframes up{from{opacity:0;transform:translateY(12px)}}
.in{animation:in .6s ease-out both}
@keyframes in{from{opacity:0}}
.cutr{animation:cutr .8s cubic-bezier(.2,.85,.2,1) both}
@keyframes cutr{from{transform:translateX(420px)}}
.cutl{animation:cutl .8s cubic-bezier(.2,.85,.2,1) both}
@keyframes cutl{from{transform:translateX(-420px)}}
.growx{transform-box:fill-box;transform-origin:left;animation:growx .9s cubic-bezier(.2,.8,.2,1) both}
@keyframes growx{from{transform:scaleX(0)}}
.growy{transform-box:fill-box;transform-origin:top;animation:growy 2s linear both}
@keyframes growy{from{transform:scaleY(0)}}
.sway{animation:sway 7s ease-in-out infinite}
@keyframes sway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}
"""

BASE_DEFS = f"""
<linearGradient id="sun" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{MAGENTA}"/><stop offset=".5" stop-color="{CORAL}"/><stop offset="1" stop-color="{PEACH}"/></linearGradient>
<linearGradient id="sunv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset=".45" stop-color="{CORAL}"/><stop offset="1" stop-color="{MAGENTA}"/></linearGradient>
"""


def svg(width, height, body, defs="", css="", title="", prebuilt=False):
    reduced = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title><defs>{BASE_DEFS}{defs}'
        f"<style>{font_css(body, prebuilt)}{BASE_CSS}{css}{reduced}</style></defs>{body}</svg>\n"
    )


def t(x, y, text, font, size, fill=TEXT, anchor="", spacing=0, attrs=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    s = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font},{FALLBACK[font]}" font-size="{size}" fill="{fill}"{a}{s} {attrs}>'
            f"{esc(text)}</text>")


def at(delay, cls="up"):
    return f'class="{cls}" style="animation-delay:{delay:.2f}s"'


def data_uri(name):
    return "data:image/webp;base64," + base64.b64encode((ROOT / "art" / name).read_bytes()).decode()


def image(name, x, y, w, h, attrs=""):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="{data_uri(name)}" {attrs}/>'


def palm_crown(length, angles=(-178, -157, -134, -108, -80, -54, -30, -6, 160, 24)):
    """Feathered fronds: an arched spine with dense leaflets that hang and close up toward the tip."""
    d = ""
    for i, deg in enumerate(angles):
        a = math.radians(deg)
        reach = length * (.84, 1, .92, .8, .86, .96, 1, .88, .7, .72)[i]
        x1, y1 = math.cos(a) * reach * .6, math.sin(a) * reach * .62 - reach * .16
        x2, y2 = math.cos(a) * reach, math.sin(a) * reach * .55 + reach * .5
        d += f"M0,0Q{x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}"
        steps = 22
        for k in range(3, steps + 1):
            u = k / steps
            px = 2 * (1 - u) * u * x1 + u * u * x2
            py = 2 * (1 - u) * u * y1 + u * u * y2
            th = math.atan2(2 * (1 - u) * y1 + 2 * u * (y2 - y1), 2 * (1 - u) * x1 + 2 * u * (x2 - x1))
            leaf = length * .27 * math.sin(math.pi * (.2 + .72 * u)) ** .8
            for side in (-1, 1):
                ang = th + side * math.radians(44 - 24 * u)
                ex, ey = math.cos(ang) * leaf, math.sin(ang) * leaf
                # each leaflet bends under its own weight
                d += f"M{px:.1f},{py:.1f}q{ex * .55:.1f},{ey * .55:.1f} {ex * .92:.1f},{ey + leaf * .42:.1f}"
    return d


def palm(x, base, height, lean, length, color, dur=7.0):
    width = round(max(1.1, length * .024), 2)
    tx, ty = x + lean, base - height
    w = length * .05
    trunk = (f"M{x - w:.1f},{base}Q{x + lean * .1 - w * .5:.1f},{base - height * .5:.1f} {tx - w * .35:.1f},{ty}"
             f"L{tx + w * .35:.1f},{ty}Q{x + lean * .1 + w * .9:.1f},{base - height * .5:.1f} {x + w:.1f},{base}Z")
    return (f'<path d="{trunk}" fill="{color}"/><g transform="translate({tx:.1f},{ty:.1f})">'
            f'<g class="sway" style="animation-duration:{dur}s"><path d="{palm_crown(length)}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round"/></g></g>')
