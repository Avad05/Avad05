"""The header: a Mumbai local pulling in behind a station name board.

Day is used on GitHub's light theme, a rainy night on the dark theme.
"""
from kit import dots, frames, led, num, svg, text, width

W, H = 880, 520
LOOP = 19  # seconds from one arrival to the next
FLOOR = 442  # platform edge, where the train floor meets it

NAME_MR, NAME_EN = "अवधूत कासकर", "AVADHUT KASKAR"
ROLE = "Software developer, Mumbai"
NOW, NEXT = "NOW   CRM AT GOFLOAT", "NEXT  FULL-TIME ROLE"
HALTS = (
    "HALTS AT TYPESCRIPT, NEXT.JS, REACT, NODE.JS, PYTHON, FASTAPI, "
    "POSTGRES, REDIS, DOCKER, LANGGRAPH, PGVECTOR, PINECONE"
)

DAY = dict(
    sky=("#7FC4E6", "#CDE6EA", "#FCE6BC"), far="#B4CBD6", mid="#93AEBD", near="#6F8EA1",
    roof_tile="#C4694A", pane="#C9DCE2", pane_lit="#C9DCE2", palm="#4C7F68", wall="#D9E4DD",
    wall_ink="#3A6EA5", steel="#5E6B78", wire="#46515C", valance="#1F7A68", valance_dk="#155A4D",
    beam="#0F4339", body="#F4F1FA", body_dk="#D8D1E8", violet="#5A2D91", lilac="#A58BD0",
    train_roof="#8C93A3", glass="#2A2F45", inside="#3B3557", inside_lo="#2B2742",
    floor="#C3C6C4", floor_dk="#A9ADAB", edge="#EFEFEA", tactile="#F5B90F", tactile_dk="#CC9500",
    board="#FFCA0A", board_ink="#000", post="#4A5560", dog="#B9824F", dog_dk="#8A5C34",
)
NIGHT = dict(
    sky=("#0D1436", "#2B2A5E", "#8A4A62"), far="#252A58", mid="#1C2149", near="#131738",
    roof_tile="#2A1F3D", pane="#2A3060", pane_lit="#FFC861", palm="#0E1A33", wall="#2C3357",
    wall_ink="#8C9BD6", steel="#3C4468", wire="#0A0E26", valance="#0F4A44", valance_dk="#0A3531",
    beam="#062522", body="#C9C3DD", body_dk="#A79FC4", violet="#46217A", lilac="#7F66B0",
    train_roof="#4A4F6B", glass="#141833", inside="#FFD98C", inside_lo="#E9A94F",
    floor="#3A3F5C", floor_dk="#2D3150", edge="#8F93AE", tactile="#D69C12", tactile_dk="#9C6F06",
    board="#FFCA0A", board_ink="#000", post="#22284A", dog="#8F6440", dog_dk="#5F4029",
)


def rect(x, y, w, h, fill, rx=0, extra=""):
    r = f' rx="{num(rx)}"' if rx else ""
    return f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}"{r} fill="{fill}" {extra}/>'


def path(d, fill="none", stroke=None, sw=1, extra=""):
    s = f'stroke="{stroke}" stroke-width="{num(sw)}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}" {s} {extra}/>'


# ---------------------------------------------------------------- background

def sea_link(c):
    """The Bandra-Worli Sea Link pylon, its deck hidden behind the name board."""
    x, top, base = 196, 58, 190
    stays = "".join(
        f"M{x} {top + 8 + i * 5}L{x - 34 - i * 24} {base}M{x} {top + 8 + i * 5}L{x + 34 + i * 24} {base}"
        for i in range(8)
    )
    legs = f"M{x - 3} {top}h6l3 44l15 90h-9l-12 -78l-12 78h-9l15 -90z"
    return path(stays, stroke=c["far"], sw=1.3) + path(legs, c["far"])


def tower(x, top, w, fill, pane, lit, cols, seed, blink=False):
    out = [rect(x, top, w, FLOOR - top, fill)]
    gap = w / cols
    for r in range(int((400 - top) / 15)):
        for k in range(cols):
            on = (r * 7 + k * 5 + seed) % 11 < 4
            cls = 'class="tw"' if blink and on and (r + k + seed) % 5 == 0 else ""
            out.append(rect(x + gap * k + gap * 0.25, top + 9 + r * 15, gap * 0.5, 7, lit if on else pane, extra=cls))
    return "".join(out)


def chawl(c):
    """A three-storey chawl: tiled roof, shared balconies, black water tanks."""
    x, top, w = 640, 292, 172
    out = [
        rect(x + 22, top - 40, 24, 22, "#20242E", 3), rect(x + 50, top - 36, 20, 18, "#20242E", 3),
        path(f"M{x - 10} {top}l22 -20h{w - 24}l22 20z", c["roof_tile"]),
        rect(x, top, w, FLOOR - top, c["near"]),
    ]
    for floor in range(3):
        y = top + 10 + floor * 36
        for k in range(6):
            lit = (floor * 3 + k * 2) % 5 < 2
            out.append(rect(x + 9 + k * 27, y, 15, 19, c["pane_lit"] if lit else c["pane"]))
        out.append(rect(x - 5, y + 19, w + 10, 3, c["steel"]))
        out.append(path("".join(f"M{x - 3 + i * 6} {y + 9}v10" for i in range(31)), stroke=c["steel"], sw=1.1))
        out.append(path(f"M{x - 5} {y + 9}h{w + 10}", stroke=c["steel"], sw=1.6))
    return "".join(out)


def palm(x, top, c, s=1.0):
    fronds = "".join(
        f"M0 0q{num(dx * .5)} {num(dy - 13)} {dx} {dy}q{num(-dx * .45)} {num(-dy * .35 - 4)} {-dx} {-dy}z"
        for dx, dy in ((-36, 8), (-30, 24), (-14, 34), (36, 8), (30, 24), (14, 34), (-22, -10), (22, -10))
    )
    return (
        f'<g transform="translate({x} {top}) scale({s})">'
        + path(f"M-2 0q7 90 -2 {num((FLOOR - top) / s)}h7q8 -100 1 {num(-(FLOOR - top) / s)}z", c["palm"])
        + path(fronds, c["palm"]) + "</g>"
    )


def background(c, night):
    out = [rect(0, 0, W, H, "url(#sky)")]
    if not night:
        out.append(f'<circle cx="372" cy="104" r="30" fill="#FFF4D2"/>')
    out.append(sea_link(c))
    for x, top, w, cols, seed in ((6, 118, 34, 3, 1), (392, 92, 30, 3, 4), (426, 124, 44, 4, 7),
                                  (596, 176, 36, 3, 2), (826, 168, 44, 4, 5)):
        out.append(tower(x, top, w, c["mid"], c["far"], c["pane_lit"], cols, seed, night))
    out += [palm(618, 246, c, .8), chawl(c), palm(850, 236, c, .95)]
    # Track-side wall: "Do not cross the tracks"
    out.append(rect(0, 392, W, 50, c["wall"]))
    out.append(rect(0, 392, W, 4, c["steel"]))
    out.append(text("रूळ ओलांडू नका", 738, 427, 25, c["wall_ink"], 700, 100, "middle"))
    out.append(text("रूळ ओलांडू नका", 318, 427, 25, c["wall_ink"], 700, 100, "middle"))
    # Overhead line
    for x in (598, 20):
        out.append(rect(x, 178, 7, FLOOR - 178, c["steel"]))
        out.append(path(f"M{x + 3} 190h44M{x + 3} 214l40 -22", stroke=c["steel"], sw=3))
    out.append(path("M-10 196Q300 212 640 200Q760 204 890 197M-10 222H890"
                    + "".join(f"M{x} 203V222" for x in range(640, 890, 44)), stroke=c["wire"], sw=1.6))
    return "".join(out)


def crows():
    out = []
    for i, (x, y, flip) in enumerate(((668, 201, 1), (706, 202, -1), (729, 202, 1))):
        perched = path("M-9 3q3 -9 11 -9q2 -6 7 -5q3 1 3 3l5 2l-5 1q0 7 -8 10l-3 0l-13 6z", "#1B1D26")
        flying = path("M-16 -9q9 0 14 7q4 2 7 0q6 -7 15 -7q-6 4 -9 10q-4 5 -11 5q-7 0 -9 -5q-2 -6 -7 -10z", "#1B1D26")
        out.append(
            f'<g transform="translate({x} {y - 5})"><g class="crow c{i}"><g transform="scale({flip} 1)">'
            f'<g class="perch">{perched}</g><g class="fly" opacity="0"><g class="flap">{flying}</g></g></g></g></g>'
        )
    return "".join(out)


# --------------------------------------------------------------------- train

def person(x, shirt, trousers, skin, bag=None, arm=None, h=1.0):
    """A commuter standing on the door sill. arm: 'pole' or 'wave'."""
    y = FLOOR
    out = [f'<g transform="translate({num(x)} {y}) scale({h})">']
    if arm == "wave":
        out.append(
            '<g class="wave">' + path("M12 -88L27 -104", stroke=shirt, sw=9, extra='stroke-linecap="round"')
            + path("M27 -104L31 -124", stroke=skin, sw=6, extra='stroke-linecap="round"')
            + f'<circle cx="31.500" cy="-128" r="4.800" fill="{skin}"/></g>'
        )
    out.append(path("M-12 -52h11v50h-9zM1 -52h11l-2 50h-9z", trousers))
    out.append(path("M-14 -3h14v3h-14zM1 -3h13v3h-13z", "#22202B"))
    out.append(path("M-15 -86q0 -12 11 -12h8q11 0 11 12v38h-30z", shirt))
    if bag:  # worn on the chest, as you do on a crowded local
        out.append(path("M-9 -98v14M9 -98v14", stroke="#22202B", sw=3))
        out.append(rect(-11, -86, 22, 30, bag, 5) + rect(-7, -71, 14, 10, "#0003", 2))
    if arm == "pole":
        out.append(path("M-12 -88L-20 -104", stroke=shirt, sw=9, extra='stroke-linecap="round"'))
        out.append(path("M-20 -104L-24 -120", stroke=skin, sw=6, extra='stroke-linecap="round"'))
    out.append(rect(-4, -104, 8, 9, skin))
    out.append(f'<circle cx="0" cy="-111" r="10" fill="{skin}"/>')
    out.append(path("M-10.500 -110q-1 -12 10.500 -12.500q11.500 .5 10.500 12.500q-3 -6 -10.500 -6t-10.500 6z", "#1C1820"))
    return "".join(out) + "</g>"


CROWD = (
    ("#E4572E", "#2F3E5C", "#8D5A3B", "#1F6F78", None), ("#F2E9DC", "#4B3B47", "#A9714B", None, None),
    ("#3D7DCA", "#2B2B38", "#7A4A30", "#2D2A3A", None), ("#D94F70", "#3A2E52", "#9C6644", None, None),
    ("#5BA66B", "#33384F", "#8D5A3B", "#7B3F61", None), ("#F0B429", "#2F3E5C", "#7A4A30", None, None),
)


def door(cx, c, riders):
    x, top, w = cx - 34, 292, 68
    out = [
        rect(x, top, w, FLOOR - top, c["inside"]), rect(x, top + 92, w, FLOOR - top - 92, c["inside_lo"]),
        path(f"M{x + 6} {top + 14}h{w - 12}", stroke=c["steel"], sw=2.5),
        path("".join(f"M{x + 12 + i * 14} {top + 14}v7" for i in range(4)), stroke=c["steel"], sw=3),
    ]
    out += riders
    out.append(path(f"M{cx} {top}V{FLOOR}", stroke="#C7CBD6", sw=3) if not riders else "")
    out.append(path(f"M{x} {top}V{FLOOR}M{x + w} {top}V{FLOOR}", stroke=c["body_dk"], sw=4))
    return "".join(out)


def window(x, c):
    bars = "".join(f"M{x} {306 + i * 9}h40" for i in range(5))
    return rect(x - 3, 295, 46, 56, c["body_dk"], 4) + rect(x, 298, 40, 50, c["inside"], 2) + path(bars, stroke=c["glass"], sw=1.7)


def stripes(x, colour):
    """Diagonal panels beside the door mark first-class and ladies' coaches."""
    d = "".join(f"M{x} {322 + i * 24}l22 -22v12l-22 22z" for i in range(6))
    return f'<g clip-path="inset(0)">{rect(x, 300, 22, 142, "#F6C51B")}{path(d, colour)}</g>'


def coach(right, c, cab=False, stripe=None, first=0):
    left = right - 1000
    r = right - (18 if cab else 0)
    if cab:
        shell = f"M{left} {FLOOR}V260q0 -10 10 -10H{r - 28}q18 0 24 17L{right} 352V{FLOOR}z"
    else:
        shell = f"M{left} {FLOOR}V260q0 -10 10 -10H{right - 10}q10 0 10 10V{FLOOR}z"
    out = [rect(left + 30 + i * 118, 243, 62, 9, c["train_roof"], 3) for i in range(8)]
    out.append(path(shell, c["body"]))
    nose = right
    out.append(path(f"M{left} 260q0 -10 10 -10H{(r - 28) if cab else right - 10}q{'18 0 24 17' if cab else '10 0 10 10'}V268H{left}z", c["violet"]))
    out.append(path(f"M{left} 384H{nose}V{FLOOR}H{left}z", c["violet"]) + rect(left, 376, nose - left, 5, c["lilac"]))
    doors = [right - o for o in ((165, 420, 680, 920) if cab else (110, 370, 630, 890))]
    edges = [right - 128 if cab else right] + doors + [left]
    for a, b in zip(doors, doors[1:] + [left + 6]):
        room = (a - 34) - (b + 34 if b != left + 6 else b)
        n = int(room // 52)
        pad = (room - n * 52 + 12) / 2
        out += [window((a - 34) - pad - 40 - k * 52, c) for k in range(n)]
    if not cab:
        out.append(window(right - 62, c))
    for i, cx in enumerate(doors):
        a, b = CROWD[(first + i * 2) % 6], CROWD[(first + i * 2 + 1) % 6]
        if cab and i == 0:
            riders = [person(cx - 15, *a[:4], "pole", .95), person(cx + 16, "#F2E9DC", "#3B4766", "#A9714B", "#C8412F", "wave")]
        else:
            riders = [person(cx + 15, *a[:4], None, .95), person(cx - 14, *b[:4], "pole")] if (i + first) % 3 else [person(cx + 4, *a[:4], "pole")]
        if stripe:
            out.append(stripes(cx + 38, stripe))
        out.append(door(cx, c, riders))
    if cab:
        out += [
            rect(right - 98, 292, 30, 150, c["body_dk"], 3), rect(right - 93, 300, 20, 40, c["glass"], 2),
            path(f"M{right - 60} 276H{right - 21}L{right - 5} 344H{right - 60}z", c["glass"]),
            path(f"M{right - 50} 276h12l-22 40v-22z", "#fff", extra='opacity=".16"'),
            rect(right - 18, 356, 16, 13, "#FFF3C4", 3),
        ]
    return "".join(out)


def pantograph(x, c):
    return path(f"M{x - 20} 246L{x + 8} 234L{x - 8} 224M{x - 22} 223h30", stroke=c["wire"], sw=2.6, extra='stroke-linejoin="round"')


def train(c, night):
    out = [pantograph(706, c), pantograph(-540, c), pantograph(-1730, c)]
    if night:
        out.append(path("M848 358L1240 300V470L848 370z", "url(#beam)"))
    for x in (-158, -1166):
        out.append(rect(x - 2, 270, 14, 160, "#1B1D2B"))
    out += [
        coach(850, c, cab=True, stripe="#D3202F", first=0),
        coach(-158, c, stripe="#1E8E4E", first=1),
        coach(-1166, c, first=2),
    ]
    return "".join(out)


# ---------------------------------------------------------------- foreground

def platform(c):
    studs = [p for x in range(4, W, 14) for p in ((x, 467.5), (x + 7, 473.5))]
    joints = "".join(f"M{x} 480L{x + (x - 440) * .22:.0f} 520" for x in range(40, W, 100))
    return (
        rect(0, FLOOR, W, H - FLOOR, c["floor"]) + rect(0, FLOOR, W, 11, c["edge"])
        + rect(0, FLOOR + 11, W, 3, c["floor_dk"]) + rect(0, 462, W, 17, c["tactile"])
        + dots(studs, 2, c["tactile_dk"])
        + path(joints, stroke=c["floor_dk"], sw=1.6)
    )


def dog(c):
    """Every platform has one, and it has seen more trains than you have."""
    return (
        '<g transform="translate(748 505)">'
        + '<ellipse cx="4" cy="1" rx="52" ry="5" fill="#0003"/>'
        + '<g class="tail">' + path("M-38 -9q-17 -2 -19 -15", stroke=c["dog"], sw=6, extra='stroke-linecap="round"') + "</g>"
        + '<g class="breath">' + path("M-44 0q-3 -28 27 -29q30 -2 41 10q9 9 5 19z", c["dog"]) + "</g>"
        + path("M-34 0q-2 -15 13 -15q14 1 13 15z", c["dog_dk"], extra='opacity=".45"')
        + path("M20 0q-3 -21 13 -22q12 -1 16 8l9 6q4 7 -4 8z", c["dog"])
        + path("M26 -21q-9 3 -7 15q8 0 13 -13z", c["dog_dk"])
        + path("M40 -10q3 2 6 0", stroke="#2A1B12", sw=1.6, extra='stroke-linecap="round"')
        + '<circle cx="57" cy="-6" r="2.500" fill="#2A1B12"/>'
        + path("M22 0q12 -5 26 -1v1z", c["dog_dk"]) + "</g>"
    )


def name_board(c):
    x, y, w, h = 48, 154, 540, 174
    size = 56 * 470 / width(NAME_EN, 56, 800, 100, 1)
    out = []
    for px in (x + 56, x + w - 68):
        out += [rect(px, y + h - 4, 12, 170, c["post"]), rect(px - 8, 494, 28, 6, c["post"], 2)]
    out += [
        rect(x, y, w, h, "#000", 5), rect(x + 3, y + 3, w - 6, h - 6, c["board"], 3),
        path(f"M{x + 10} {y + 10}h{w - 20}v{h - 20}h{-(w - 20)}z", stroke="#000", sw=2.5),
        text(NAME_MR, x + w / 2, y + 57, 54, "#000", 700, 100, "middle"),
        text(NAME_EN, x + w / 2, y + 123, size, "#000", 800, 100, "middle", 1),
        text(ROLE, x + w / 2, y + 152, 24, "#000", 600, 100, "middle"),
    ]
    return "".join(out)


PITCH, LED_X, LED_Y, LED_COLS = 2.6, 465, 67.4, 142


def indicator():
    x, y, w, h = 452, 56, 394, 92
    lx, ly = LED_X, LED_Y
    return "".join([
        rect(500, 26, 5, 32, "#3A414C"), rect(793, 26, 5, 32, "#3A414C"),
        rect(x, y, w, h, "#2B3038", 5), rect(x + 4, y + 4, w - 8, h - 8, "#0A0B0E", 2),
        f'<rect x="{num(lx - PITCH / 2)}" y="{num(ly - PITCH / 2)}" width="{num(LED_COLS * PITCH)}" '
        f'height="{num(27 * PITCH)}" fill="url(#dots)"/>',
        led(NOW, lx, ly, PITCH, "#FFA21F", 'class="due"'),
        led(NEXT, lx, ly + 10 * PITCH, PITCH, "#FFA21F"),
        '<g clip-path="url(#ledclip)">' + led(HALTS, lx, ly + 20 * PITCH, PITCH, "#5BE07A", 'class="scroll"') + "</g>",
    ])


def valance(c):
    """Pointed timber edging, as on the city's older station roofs."""
    d = "".join(f"M{x} 14h14v16l-7 9l-7 -9z" for x in range(-4, W, 16))
    holes = [(x + 7, 25) for x in range(-4, W, 16)]
    return (rect(0, 0, W, 30, c["valance_dk"]) + path(d, c["valance"])
            + dots(holes, 2.5, c["beam"]) + rect(0, 0, W, 15, c["beam"]))


def rain():
    return f'<g clip-path="url(#open)"><rect class="rain" x="-80" y="-160" width="1040" height="760" fill="url(#drops)"/></g>'


def build(theme):
    night = theme == "night"
    c = NIGHT if night else DAY
    cols = len(HALTS) * 6
    steps = LED_COLS + cols
    beat = f"{LOOP}s infinite"
    css = "".join([
        ".train{animation:run " + beat + "}",
        frames("run", [
            (0, "transform:translateX(-900px);animation-timing-function:cubic-bezier(.16,.62,.32,1)"),
            (23, "transform:none"), (62, "transform:none;animation-timing-function:cubic-bezier(.55,.02,.86,.62)"),
            (90, "transform:translateX(3180px)"), (100, "transform:translateX(3180px)"),
        ]),
        f".scroll{{animation:scroll {num(steps / 26)}s steps({steps}) infinite}}",
        frames("scroll", [(0, f"transform:translateX({num(LED_COLS * PITCH)}px)"), (100, f"transform:translateX({num(-cols * PITCH)}px)")]),
        ".due{animation:due " + beat + "}",
        frames("due", [(p, f"opacity:{o};animation-timing-function:step-end")
                       for p, o in ((0, 1), (3, 0), (5, 1), (8, 0), (10, 1), (13, 0), (15, 1), (18, 0), (20, 1), (100, 1))]),
        ".wave{transform-origin:12px -88px;animation:wave " + beat + "}",
        frames("wave", [(0, "transform:none"), (25, "transform:none"), (28, "transform:rotate(16deg)"), (31, "transform:rotate(-14deg)"),
                        (34, "transform:rotate(16deg)"), (37, "transform:rotate(-14deg)"), (40, "transform:rotate(12deg)"),
                        (43, "transform:none"), (100, "transform:none")]),
        ".tail{transform-origin:-38px -9px;animation:wag " + beat + "}",
        frames("wag", [(0, "transform:none"), (20, "transform:none")]
               + [(22 + i * 2, f"transform:rotate({-24 if i % 2 else 14}deg)") for i in range(9)]
               + [(41, "transform:none"), (100, "transform:none")]),
        ".breath{transform-origin:0 0;animation:breath 3.800s ease-in-out infinite alternate}",
        "@keyframes breath{to{transform:scaleY(1.045)}}",
    ])
    if night:
        css += ".rain{animation:rain .9s linear infinite}@keyframes rain{to{transform:translate(-40px,160px)}}"
        css += ".tw{animation:tw 11s step-end infinite}" + frames("tw", [(0, "opacity:1"), (46, "opacity:.12"), (71, "opacity:1")])
    else:
        css += ".flap{animation:flap .26s ease-in-out infinite alternate}@keyframes flap{to{transform:scaleY(-.55)}}"
        css += ".perch{animation:perch " + beat + "}" + frames("perch", [
            (0, "opacity:1;animation-timing-function:step-end"), (4, "opacity:0;animation-timing-function:step-end"), (97, "opacity:1"), (100, "opacity:1")])
        css += ".fly{animation:fly " + beat + "}" + frames("fly", [
            (0, "opacity:0;animation-timing-function:step-end"), (4, "opacity:1;animation-timing-function:step-end"), (97, "opacity:0"), (100, "opacity:0")])
        for i, (dx, dy) in enumerate(((-150, -90), (190, -70), (240, -130))):
            css += f".c{i}{{animation:away{i} {beat}}}" + frames(f"away{i}", [
                (0, "transform:none"), (4, "transform:none;animation-timing-function:ease-in"),
                (12 + i, f"transform:translate({dx}px,{dy}px)"), (90, f"transform:translate({dx}px,{dy}px);animation-timing-function:ease-out"),
                (97, "transform:none"), (100, "transform:none")])
    a, b, d = c["sky"]
    defs = (
        f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset=".85" stop-color="{d}"/></linearGradient>'
        f'<linearGradient id="beam"><stop stop-color="#FFF1B8" stop-opacity=".7"/><stop offset="1" stop-color="#FFF1B8" stop-opacity="0"/></linearGradient>'
        f'<pattern id="dots" x="{num(LED_X - PITCH / 2)}" y="{num(LED_Y - PITCH / 2)}" width="{PITCH}" height="{PITCH}" patternUnits="userSpaceOnUse">'
        f'<circle cx="{PITCH / 2}" cy="{PITCH / 2}" r=".9" fill="#23262D"/></pattern>'
        f'<clipPath id="ledclip"><rect x="{num(LED_X - PITCH / 2)}" y="100" width="{num(LED_COLS * PITCH)}" height="46"/></clipPath>'
        f'<clipPath id="open"><rect y="30" width="{W}" height="{FLOOR - 24}"/></clipPath>'
        f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
    )
    if night:
        drops = "".join(f"M{x} {y}l-5 20" for x, y in ((12, 8), (34, 96), (22, 60), (39, 30), (8, 130)))
        defs += (f'<pattern id="drops" width="40" height="160" patternUnits="userSpaceOnUse">'
                 f'<path d="{drops}" stroke="#BFD0FF" stroke-opacity=".38" stroke-width="1.2"/></pattern>')
    glow = "".join(
        f'<path d="M{x - 34} {FLOOR + 11}h68l14 {H - FLOOR - 11}h-96z" fill="#FFC861" opacity=".16"/>'
        for x in (685, 430, 170, -70, -268, -528, -788, -1048, -1276, -1536, -1796, -2056)
    ) if night else ""
    body = "".join([
        '<g clip-path="url(#frame)">', background(c, night), "" if night else crows(),
        f'<g class="train">{train(c, night)}</g>', rain() if night else "", platform(c),
        f'<g class="train">{glow}</g>' if glow else "", name_board(c), dog(c), valance(c), indicator(), "</g>",
    ])
    title = "Avadhut Kaskar, software developer, Mumbai. A Mumbai local train arrives behind a yellow station name board."
    return svg(W, H, title, css, body, defs)
