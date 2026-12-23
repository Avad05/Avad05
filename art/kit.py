"""Shared drawing helpers: outlined text, dot-matrix text, keyframes, SVG shell.

GitHub shows SVGs through <img>, which blocks web fonts and scripts. So text is
converted to outlines here, and all motion is plain CSS inside each file.
"""
import math
import urllib.request
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

# Anek, by the Mumbai foundry Ek Type (SIL Open Font License). One file covers
# both Devanagari and Latin.
FONT_URL = (
    "https://raw.githubusercontent.com/google/fonts/main/ofl/anekdevanagari/"
    "AnekDevanagari%5Bwdth%2Cwght%5D.ttf"
)
CACHE = Path(__file__).parent / ".cache"


def _load_face():
    path = CACHE / "AnekDevanagari.ttf"
    if not path.exists():
        CACHE.mkdir(exist_ok=True)
        path.write_bytes(urllib.request.urlopen(FONT_URL, timeout=60).read())
    return hb.Face(hb.Blob.from_file_path(str(path)))


FACE = _load_face()


def num(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _shape(s, wght, wdth):
    font = hb.Font(FACE)
    font.set_variations({"wght": wght, "wdth": wdth})
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    return font, buf


def width(s, size, wght=600, wdth=100, track=0):
    _, buf = _shape(s, wght, wdth)
    k = size / FACE.upem
    return sum(p.x_advance * k + track for p in buf.glyph_positions) - track


def text(s, x, y, size, fill, wght=600, wdth=100, anchor="start", track=0, extra=""):
    """One line of text as a single outlined path, baseline at y."""
    font, buf = _shape(s, wght, wdth)
    k = size / FACE.upem
    total = width(s, size, wght, wdth, track)
    x -= {"start": 0, "middle": total / 2, "end": total}[anchor]
    pen = SVGPathPen(None, ntos=num)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        t = TransformPen(pen, (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k))
        font.draw_glyph_with_pen(info.codepoint, t)
        x += pos.x_advance * k + track
    return f'<path fill="{fill}" {extra} d="{pen.getCommands()}"/>'


def arc_text(s, cx, cy, r, size, fill, centre_deg, wght=700, wdth=100, track=0, inside=False):
    """Latin text around a circle, centred on an angle measured clockwise from the top."""
    span = math.degrees(sum(width(ch, size, wght, wdth) + track for ch in s) / r)
    out, angle = [], centre_deg + (span / 2 if inside else -span / 2)
    for ch in s:
        w = width(ch, size, wght, wdth) + track
        step = math.degrees(w / r) * (-1 if inside else 1)
        mid = angle + step / 2
        rot = mid + (180 if inside else 0)
        px, py = cx + r * math.sin(math.radians(mid)), cy - r * math.cos(math.radians(mid))
        if ch != " ":
            glyph = text(ch, 0, 0, size, fill, wght, wdth, "middle")
            out.append(f'<g transform="translate({num(px)} {num(py)}) rotate({num(rot)})">{glyph}</g>')
        angle += step
    return "".join(out)


# 5x7 dot-matrix capitals, one byte per column, lowest bit at the top.
LED = {
    " ": "0000000000", "-": "0808080808", ".": "0060600000", ",": "0050300000",
    "/": "2010080402", "'": "0005030000", "+": "08083E0808",
    "0": "3E5149453E", "1": "00427F4000", "2": "4261514946", "3": "2141454B31",
    "4": "1814127F10", "5": "2745454539", "6": "3C4A494930", "7": "0171090503",
    "8": "3649494936", "9": "064949291E",
    "A": "7E1111117E", "B": "7F49494936", "C": "3E41414122", "D": "7F4141221C",
    "E": "7F49494941", "F": "7F09090901", "G": "3E4149497A", "H": "7F0808087F",
    "I": "00417F4100", "J": "2040413F01", "K": "7F08142241", "L": "7F40404040",
    "M": "7F020C027F", "N": "7F0408107F", "O": "3E4141413E", "P": "7F09090906",
    "Q": "3E4151215E", "R": "7F09192946", "S": "4649494931", "T": "01017F0101",
    "U": "3F4040403F", "V": "1F2040201F", "W": "3F4038403F", "X": "6314081463",
    "Y": "0708700807", "Z": "6151494543",
}


def dots(points, r, fill, extra=""):
    """Filled circles in one path. (Zero-length round strokes vanish when scaled down.)"""
    a, b = num(r), num(r * 2)
    d = "".join(f"M{num(x - r)} {num(y)}a{a} {a} 0 1 0 {b} 0a{a} {a} 0 1 0-{b} 0" for x, y in points)
    return f'<path {extra} d="{d}" fill="{fill}"/>'


def led(s, x, y, pitch, colour, extra=""):
    """Dot-matrix text."""
    lit = []
    for i, ch in enumerate(s.upper()):
        cols = bytes.fromhex(LED[ch])
        for c, bits in enumerate(cols):
            for row in range(7):
                if bits >> row & 1:
                    lit.append((x + (i * 6 + c) * pitch, y + row * pitch))
    return dots(lit, pitch * 0.43, colour, extra)


def frames(name, stops):
    """stops: list of (percent, 'css declarations')."""
    body = "".join(f"{num(p)}%{{{css}}}" for p, css in stops)
    return f"@keyframes {name}{{{body}}}"


def svg(w, h, title, css, body, defs=""):
    # Without motion, every drawing rests in its finished state.
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="{title}"><title>{title}</title><style>{css}{still}</style>'
        f"<defs>{defs}</defs>{body}</svg>\n"
    )
