"""The Stack section: two double-stacked container trains being loaded.

Each container is one technology and its colour is its group. What sits on top
of what is deliberate: FastAPI on Python, pgvector on PostgreSQL, and so on.
"""
from kit import frames, num, svg, text, width

W, H, LOOP = 880, 396, 20
OPEN_AT = 13.5  # start here in the loop, with both trains loaded, so every name shows at once
BOX_W, BOX_H, PITCH = 164, 48, 172

GROUPS = {  # container colour, lettering colour
    "Web": ("#FFC61A", "#1B1400"),
    "Data": ("#2E7FE8", "#FFFFFF"),
    "AI": ("#E8472F", "#FFFFFF"),
    "Shipping": ("#F3F1EC", "#14283A"),
}
# Each wagon: (name painted on the wagon, lower container, upper container)
TRAIN_1 = [("Web", ("Web", "TypeScript"), ("Web", "Next.js")), ("Web", ("Web", "Node.js"), ("Web", "React")),
           ("Data", ("Data", "PostgreSQL"), ("Data", "pgvector")), ("Data", ("Data", "Redis"), ("Data", "Pinecone"))]
TRAIN_2 = [("AI", ("AI", "Python"), ("AI", "FastAPI")), ("AI", ("AI", "LangGraph"), ("AI", "RAG")),
           ("Shipping", ("Shipping", "Docker"), ("AI", "Gemini API"))]

DAY = dict(sky="#BFE3EC", sea="#8CC4D2", crane="#7FA9B8", ground="#CDBFA6", bed="#A8977C", rail="#5A5348",
           sleeper="#7D6E57", wagon="#3A3F4A", wheel="#23262E", cable="#2B2F38", lamp=None)
NIGHT = dict(sky="#141C44", sea="#1B2B5C", crane="#2F3B72", ground="#2B2F4A", bed="#20243C", rail="#8A8FAE",
             sleeper="#171A2E", wagon="#4A5070", wheel="#0D0F1C", cable="#C9CEE6", lamp="#FFC861")


def box(x, y, w, h, fill, rx=0):
    return f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}" rx="{rx}" fill="{fill}"/>'


def quay_crane(x, c, s=1.0):
    """A ship-to-shore crane, as seen across the harbour."""
    lamp = f'<circle cx="-62" cy="-92" r="3" fill="{c["lamp"]}"/><circle cx="12" cy="-134" r="3" fill="{c["lamp"]}"/>' if c["lamp"] else ""
    return (f'<g transform="translate({x} 152) scale({s})"><path d="M-14 0V-92M34 0V-92M-14 -40H34M-96 -92H70M12 -92V-132'
            f'M12 -132L-84 -92M12 -132L60 -92" fill="none" stroke="{c["crane"]}" stroke-width="6"/>{lamp}</g>')


def container(x, y, group, name):
    fill, ink = GROUPS[group]
    ribs = "".join(f"M{x + 10 + i * 9} {y + 5}v{BOX_H - 10}" for i in range(17))
    size = min(28, 28 * (BOX_W - 20) / width(name, 28, 750, 92))
    return (box(x, y, BOX_W, BOX_H - 1, fill, 2)
            + f'<path d="{ribs}" stroke="#000" stroke-opacity=".1" stroke-width="3"/>'
            + f'<path d="M{x} {y + 2}h{BOX_W}M{x} {y + BOX_H - 3}h{BOX_W}" stroke="#000" stroke-opacity=".22" stroke-width="3"/>'
            + text(name, x + BOX_W / 2, y + 33, size, ink, 750, 92, "middle"))


def wheels(x, w, rail, c):
    return "".join(f'<circle cx="{num(x + o)}" cy="{rail - 7}" r="7" fill="{c["wheel"]}"/>' for o in (20, 38, w - 38, w - 20))


def wagon(x, rail, label, c):
    return (box(x - 4, rail - 26, PITCH, 4, c["wheel"]) + box(x, rail - 30, BOX_W, 18, c["wagon"], 2) + wheels(x, BOX_W, rail, c)
            + text(label, x + BOX_W / 2, rail - 15, 17, "#fff", 650, 100, "middle"))


def loco(x, rail, c, flip):
    """An Indian Railways electric freight locomotive in green and yellow."""
    w, top = 160, rail - 88
    glow = f'<path d="M{w - 3} 52l150 -26v70l-150 -34z" fill="url(#beam)"/>' if c["lamp"] else ""
    body = (glow + f'<path d="M0 74V16q0 -6 6 -6H{w - 26}q8 0 11 7L{w} 44V74z" fill="#1E7B4C"/>'
            + f'<path d="M0 46H{w}V57H0z" fill="#FFCB2B"/><path d="M0 74H{w}V79H0z" fill="{c["wheel"]}"/>'
            + f'<path d="M{w - 34} 19h9q4 0 6 4l7 18h-22z" fill="#1D2433"/><path d="M8 19h18v20H8z" fill="#1D2433"/>'
            + "".join(f'<path d="M{40 + i * 21} 20h15v18h-15z" fill="#155C38"/>' for i in range(4))
            + f'<path d="M30 10l14 -9l14 9M22 0h44" fill="none" stroke="{c["cable"]}" stroke-width="2.500"/>'
            + f'<rect x="{w - 11}" y="60" width="9" height="8" rx="2" fill="#FFF3C4"/>')
    place = f"translate({x + w} {top}) scale(-1 1)" if flip else f"translate({x} {top})"
    return f'<g transform="{place}">{body}</g>' + wheels(x, w, rail, c)


def guards_van(x, rail, c):
    lit = c["lamp"] or "#CFE4EA"
    return (box(x, rail - 30, 150, 18, c["wagon"], 2) + box(x + 26, rail - 82, 98, 53, "#8C3B2A", 2) + box(x + 14, rail - 87, 122, 7, "#5E2519", 3)
            + box(x + 40, rail - 70, 22, 20, lit, 2) + box(x + 88, rail - 70, 22, 20, lit, 2)
            + f'<path d="M{x + 4} {rail - 30}v-26h22M{x + 146} {rail - 30}v-26h-22M{x + 15} {rail - 30}v-26M{x + 135} {rail - 30}v-26" fill="none" stroke="{c["wagon"]}" stroke-width="3"/>'
            + f'<circle cx="{x + 146}" cy="{rail - 62}" r="4" fill="#FF3B2F"/>' + wheels(x, 150, rail, c))


def track(rail, c):
    return (box(0, rail - 1, W, 17, c["bed"]) + f'<path d="M4 {rail + 6}H{W}" stroke="{c["sleeper"]}" stroke-width="7" stroke-dasharray="12 12"/>'
            + box(0, rail, W, 3.5, c["rail"]))


def build(theme):
    c = NIGHT if theme == "night" else DAY
    pct = lambda t: round(t / LOOP * 100, 3)
    css, loads = [], []
    # Lower containers go on first, then the upper ones, working along both trains.
    plan = [(x0 + i * PITCH, rail, w[1 + level], level, tr)
            for level in (0, 1) for x0, rail, wagons, tr in ((12, 190, TRAIN_1, 0), (188, 374, TRAIN_2, 1))
            for i, w in enumerate(wagons)]
    placed = ["", ""]
    for n, (x, rail, (group, name), level, tr) in enumerate(plan):
        y = rail - 30 - BOX_H * (level + 1)
        t, up = 1.3 + n * .2, y + BOX_H + 6
        css.append(f".b{n}{{animation:b{n} {LOOP}s -{OPEN_AT}s infinite}}" + frames(f"b{n}", [
            (0, f"opacity:0;transform:translateY(-{up}px);animation-timing-function:step-end"),
            (pct(t), f"opacity:1;transform:translateY(-{up}px);animation-timing-function:cubic-bezier(.4,0,.75,.75)"),
            (pct(t + .55), "opacity:1;transform:none"), (pct(t + .63), "opacity:1;transform:translateY(-4px)"),
            (pct(t + .72), "opacity:1;transform:none"), (100, "opacity:1;transform:none")]))
        css.append(f".k{n}{{opacity:0;animation:k{n} {LOOP}s -{OPEN_AT}s step-end infinite}}" + frames(f"k{n}", [
            (0, "opacity:1"), (pct(t + .75), "opacity:0"), (100, "opacity:0")]))
        cable = f'<path class="k{n}" d="M{x + 22} {y}V-400M{x + BOX_W - 22} {y}V-400" stroke="{c["cable"]}" stroke-width="2"/>'
        placed[tr] += f'<g class="b{n}">{cable}{container(x, y, group, name)}</g>'
    for k, side in ((1, 1), (2, -1)):
        css.append(f".t{k}{{animation:t{k} {LOOP}s -{OPEN_AT}s infinite}}" + frames(f"t{k}", [
            (0, f"transform:translateX({-side * 900}px);animation-timing-function:cubic-bezier(.15,.65,.3,1)"),
            (pct(1.3), "transform:none"), (pct(17.6), "transform:none;animation-timing-function:cubic-bezier(.6,0,.9,.6)"),
            (pct(19.7), f"transform:translateX({side * 1060}px)"), (100, f"transform:translateX({side * 1060}px)")]))
    one = "".join(wagon(12 + i * PITCH, 190, w[0], c) for i, w in enumerate(TRAIN_1)) + loco(706, 190, c, False)
    two = "".join(wagon(188 + i * PITCH, 374, w[0], c) for i, w in enumerate(TRAIN_2)) + loco(14, 374, c, True) + guards_van(708, 374, c)
    body = "".join([
        '<g clip-path="url(#f)">', box(0, 0, W, H, c["sky"]), quay_crane(180, c), quay_crane(420, c, .8), quay_crane(690, c, 1.05),
        box(0, 134, W, 22, c["sea"]), box(0, 156, W, H - 156, c["ground"]), track(190, c), track(374, c),
        f'<g class="t1">{one}{placed[0]}</g><g class="t2">{two}{placed[1]}</g></g>',
    ])
    title = ("Two container trains being loaded, one technology per container. Web: TypeScript, Next.js, React, Node.js. "
             "Data: PostgreSQL, pgvector, Redis, Pinecone. AI: Python, FastAPI, LangGraph, RAG, Gemini API. Shipping: Docker.")
    return svg(W, H, title, "".join(css), body, f'<clipPath id="f"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
               '<linearGradient id="beam"><stop stop-color="#FFF1B8" stop-opacity=".5"/><stop offset="1" stop-color="#FFF1B8" stop-opacity="0"/></linearGradient>')
