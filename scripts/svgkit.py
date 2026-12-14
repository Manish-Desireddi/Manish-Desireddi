"""Shared SVG primitives for the profile README assets.

Motion rules used across every asset (so sections read as one system):
  1. Base styles are the FINAL state. Animations only describe the way in, so a viewer
     that blocks CSS animation (or prefers reduced motion) still sees complete content.
  2. Entrances are one-shot and ordered the way the eye reads: frame, heading, body, details.
  3. Anything that loops must represent something real: a live status dot, a ticker,
     a scene that is moving, a cursor. No decorative shine or glow cycling.
  4. One easing curve and one duration scale for all reveals.

Fonts are system stacks because SVGs loaded through <img> cannot fetch web fonts.
"""
import itertools
import random
from xml.sax.saxutils import escape

W = 880
PINK, ORANGE, EMERALD = "#ec4899", "#fb923c", "#10b981"
BG, SURFACE, MUTED, TEXT = "#0B0914", "#120a22", "#a1a1aa", "#e4e4e7"
DISPLAY = "'Arial Black','Segoe UI Black',Impact,Helvetica,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'DejaVu Sans Mono',Menlo,monospace"
CHAR_W = 0.62  # monospace advance as a fraction of font size
_ids = itertools.count(1)


def uid(prefix):
    return f"{prefix}{next(_ids)}"


def esc(text):
    return escape(str(text), {'"': "&quot;"})


def svg(width, height, body, defs="", css="", title=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{esc(title)}">'
        f"<title>{esc(title)}</title><defs>{BASE_DEFS}{defs}<style>{BASE_CSS}{css}</style></defs>"
        f"{body}</svg>\n"
    )


BASE_DEFS = f"""
<linearGradient id="gBrand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
<linearGradient id="gBrandV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
"""

BASE_CSS = """
.r{animation:r .7s cubic-bezier(.22,.8,.3,1) both}
@keyframes r{from{opacity:0;transform:translateY(10px)}}
.f{animation:f .6s ease-out both}
@keyframes f{from{opacity:0}}
.grow{transform-box:fill-box;transform-origin:left;animation:grow .9s cubic-bezier(.22,.8,.3,1) both}
@keyframes grow{from{transform:scaleX(0)}}
.growr{transform-box:fill-box;transform-origin:right;animation:grow .9s cubic-bezier(.22,.8,.3,1) both}
.sway{transform-origin:0 0;animation:sway ease-in-out infinite}
@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
.growy{transform-box:fill-box;transform-origin:top;animation:growy var(--d,1.8s) linear both}
@keyframes growy{from{transform:scaleY(0)}}
.live{animation:live 2.6s ease-in-out infinite}
@keyframes live{50%{opacity:.25}}
.caret{animation:caret 1.1s steps(1) infinite}
@keyframes caret{50%{opacity:0}}
.roll{animation:roll 1.5s cubic-bezier(.16,.8,.24,1) both}
@keyframes roll{from{transform:translateY(0)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def at(delay, cls="r"):
    """class + delay attribute pair for the shared reveal animations."""
    return f'class="{cls}" style="animation-delay:{delay:.2f}s"'


def palm(cx, base_y, height, lean, scale=1.0, sway_dur=7.0, sway=True, color="#06030d"):
    top_x, top_y = cx + lean, base_y - height
    bend = cx + lean * 0.15
    trunk = (
        f'<path d="M{cx - 6 * scale:.2f},{base_y} Q{bend:.2f},{base_y - height * .55:.2f} {top_x - 2 * scale:.2f},{top_y} '
        f'L{top_x + 2 * scale:.2f},{top_y} Q{bend + 9 * scale:.2f},{base_y - height * .55:.2f} {cx + 6 * scale:.2f},{base_y} Z" fill="{color}"/>'
    )
    length = 92 * scale
    leaf = (
        f"M0,0 C{length * .3:.2f},{-length * .3:.2f} {length * .75:.2f},{-length * .24:.2f} {length:.2f},{length * .32:.2f} "
        f"C{length * .72:.2f},{-length * .02:.2f} {length * .3:.2f},{-length * .07:.2f} 0,0Z"
    )
    fronds = ""
    for angle in (-78, -42, -8, 26):
        fronds += f'<path d="{leaf}" transform="rotate({angle})" fill="{color}"/>'
        fronds += f'<path d="{leaf}" transform="scale(-1,1) rotate({angle})" fill="{color}"/>'
    # CSS (not SMIL) so prefers-reduced-motion can switch it off
    inner = f'<g class="sway" style="animation-duration:{sway_dur}s">' if sway else "<g>"
    return f'{trunk}<g transform="translate({top_x:.2f},{top_y:.2f})">{inner}{fronds}</g></g>'


def skyline(rng, base_y, span, fill, h_min, h_max, windows=0):
    out, x, placed = "", -10, 0
    while x < span:
        bw, bh = rng.randint(20, 44), rng.randint(h_min, h_max)
        out += f'<rect x="{x}" y="{base_y - bh}" width="{bw}" height="{bh + 2}" fill="{fill}"/>'
        if placed < windows and bh > 36 and rng.random() < 0.55:
            wx, wy = x + rng.randint(4, bw - 8), base_y - rng.randint(10, bh - 6)
            color = rng.choice([ORANGE, PINK, "#fde68a"])
            out += (f'<rect class="win" style="animation-delay:{rng.uniform(0, 9):.1f}s;animation-duration:{rng.uniform(7, 14):.1f}s" '
                    f'x="{wx}" y="{wy}" width="3" height="4" fill="{color}"/>')
            placed += 1
        x += bw + rng.randint(1, 5)
    return out


def sky_defs(horizon, night=False):
    top = "#080315" if night else "#0d0522"
    return (
        f'<linearGradient id="gSky" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{horizon}">'
        f'<stop offset="0" stop-color="{top}"/><stop offset=".45" stop-color="#341058"/>'
        f'<stop offset=".78" stop-color="#b3237a"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
        '<linearGradient id="gSun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde68a"/>'
        f'<stop offset=".55" stop-color="{ORANGE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
        f'<radialGradient id="gHalo"><stop offset="0" stop-color="{PINK}" stop-opacity=".55"/>'
        f'<stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>'
    )


def section_header(index, title, subtitle):
    """Order: rule draws, label, title, subtitle. Nothing loops. The rule alternates direction by section."""
    rule_cls = "grow" if int(index) % 2 else "growr"
    h = 100
    body = (
        f'<rect width="{W}" height="{h}" fill="{BG}"/>'
        f'<text {at(.35, "f")} x="{W - 4}" y="84" text-anchor="end" font-family="{DISPLAY}" font-size="76" fill="{PINK}" fill-opacity=".12">{esc(index)}</text>'
        f'<g {at(.15, "f")}><rect x="0" y="9" width="8" height="8" fill="{PINK}"/>'
        f'<text x="18" y="17" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="3" fill="{ORANGE}">MISSION {esc(index)}</text></g>'
        f'<text {at(.3)} x="0" y="64" font-family="{DISPLAY}" font-size="31" letter-spacing="1" fill="#fff">{esc(title)}</text>'
        f'<text {at(.55, "f")} x="2" y="86" font-family="{MONO}" font-size="12" fill="{MUTED}">{esc(subtitle)}</text>'
        f'<rect class="{rule_cls}" x="0" y="96" width="{W}" height="2" fill="url(#gBrand)"/>'
    )
    return svg(W, h, body, title=f"{index} {title}")


_DIGIT_W, _NARROW_W, _WIDE_W = 0.72, 0.36, 0.8


def odometer(value, cx, baseline, size, delay, fill="#fff"):
    """Digits roll up like a counter; other characters stay put. Final state is the resting state."""
    widths = [(_DIGIT_W if c.isdigit() else _NARROW_W if c in ". " else _WIDE_W) * size for c in value]
    x = cx - sum(widths) / 2
    line = size * 1.2
    out = ""
    for ch, w in zip(value, widths):
        mid = x + w / 2
        if ch.isdigit():
            cid = uid("od")
            stack = "".join(
                f'<text x="{mid:.1f}" y="{baseline + k * line:.1f}" text-anchor="middle" font-family="{DISPLAY}" font-size="{size}" fill="{fill}">{k % 10}</text>'
                for k in range(20)
            )
            rest = -(10 + int(ch)) * line
            out += (
                f'<clipPath id="{cid}"><rect x="{x - 1:.1f}" y="{baseline - size * .9:.1f}" width="{w + 2:.1f}" height="{size * 1.15:.1f}"/></clipPath>'
                f'<g clip-path="url(#{cid})"><g class="roll" style="animation-delay:{delay:.2f}s;transform:translateY({rest:.1f}px)">{stack}</g></g>'
            )
        elif ch != " ":
            out += f'<text x="{mid:.1f}" y="{baseline}" text-anchor="middle" font-family="{DISPLAY}" font-size="{size}" fill="{fill}">{esc(ch)}</text>'
        x += w
    return out
