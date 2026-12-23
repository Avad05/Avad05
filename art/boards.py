"""Pictures for the Now and Before sections."""
from kit import frames, led, num, svg, text

W = 880

# ---------------------------------------------------------------------- now

NOW_TITLE = "NOW  A CRM FOR THE GOFLOAT TEAM"
OPTIONS = ("BOTTLECRM", "TWENTY", "KRAYIN")
CHECKS = ("CHECKING FEATURES", "CHECKING ARCHITECTURE", "CHECKING LICENSING")


def now():
    """A platform indicator: each option takes its turn at each check."""
    p, cols, rows, x, y = 3.5, 240, 47, 21.75, 25.75
    h = round(rows * p + 38)
    amber, green, white = "#FFA21F", "#5BE07A", "#F1F3FA"
    css, body = [], []
    # Three phases of four seconds, with a short blank between them as the board redraws.
    for k in range(3):
        a, b = k * 100 / 3, (k + 1) * 100 / 3
        stops = ([(0, "opacity:0")] if k else []) + [(a + (2.5 if k else 0), "opacity:1"), (b, "opacity:0")]
        css.append(f".p{k}{{opacity:{0 if k else 1};animation:p{k} 12s step-end infinite}}" + frames(f"p{k}", stops))
    css.append(".on{animation:on 2s step-end infinite}" + frames("on", [(0, "opacity:1"), (50, "opacity:.25"), (100, "opacity:1")]))

    def line(s, col, row, colour, extra=""):
        return led(s, x + (col + 3) * p, y + row * p, p, colour, extra)

    body.append(line(NOW_TITLE, 0, 1, white))
    for r, option in enumerate(OPTIONS):
        row = 14 + r * 11
        body.append(line(str(r + 1), 0, row, green, 'class="on"') + line(option, 18, row, amber))
        for k in range(3):
            body.append(line(CHECKS[(k + r) % 3], 108, row, green, f'class="p{k}"'))
    defs = (f'<pattern id="d" x="{num(x - p / 2)}" y="{num(y - p / 2)}" width="{p}" height="{p}" patternUnits="userSpaceOnUse">'
            f'<circle cx="{p / 2}" cy="{p / 2}" r="1.200" fill="#22252D"/></pattern>')
    back = (f'<rect width="{W}" height="{h}" rx="10" fill="#4A515D"/><rect x="4" y="4" width="{W - 8}" height="{h - 8}" rx="7" fill="#2B3038"/>'
            f'<rect x="12" y="12" width="{W - 24}" height="{h - 24}" rx="3" fill="#0A0B0E"/>'
            f'<rect x="{num(x - p / 2)}" y="{num(y - p / 2)}" width="{num(cols * p - p)}" height="{num((rows - 3) * p)}" fill="url(#d)"/>')
    title = ("A platform indicator board. Now: a CRM for the GoFloat team. BottleCRM, Twenty and Krayin are each "
             "being checked on features, architecture and licensing.")
    return svg(W, h, title, "".join(css), back + "".join(body), defs)


# ------------------------------------------------------------------- before

LOOP, START, FINISH = 12, 170, 748
# (seconds, share of the course covered). The lead changes at 2.8 s and 5.33 s.
RACE = {
    "a": [(0, 0), (2, .30), (4, .50), (6, .86), (7, 1)],
    "b": [(0, 0), (2, .22), (4, .62), (6, .80), (7.6, 1)],
}


def local(y, stripe):
    """A three-coach local in profile, its nose at x=0."""
    out = []
    for i in range(3):
        right = -i * 74
        left = right - 71
        nose = f"H{right - 13}q8 0 10 9L{right} {y - 13}V{y}" if i == 0 else f"H{right}V{y}"
        out.append(f'<path d="M{left} {y}V{y - 36}{nose}z" fill="#F4F1FA"/><path d="M{left} {y - 11}H{right}V{y - 4}H{left}z" fill="{stripe}"/>')
        out += [f'<rect x="{left + 7 + k * 15}" y="{y - 29}" width="10" height="11" rx="1.500" fill="#2A2F45"/>' for k in range(3)]
        out.append(f'<path d="M{right - 17} {y - 29}h{6 if i == 0 else 10}l{4 if i == 0 else 0} 11h-10z" fill="#2A2F45"/>')
        out += [f'<circle cx="{left + c}" cy="{y + 1}" r="5" fill="#1B1230"/>' for c in (14, 26, 47, 59)]
    return "".join(out)


def before():
    """A Fiz Quest duel: the lead changes until the market closes and ranks lock."""
    h, ya, yb = 300, 158, 220
    pct = lambda t: round(t / LOOP * 100, 3)
    run = FINISH - START
    css = []
    for k, legs in RACE.items():
        stops = [(pct(t), f"transform:translateX({num(START + 76 + share * (run - 76))}px)") for t, share in legs]
        css.append(f".{k}{{transform:translateX({FINISH}px);animation:{k} {LOOP}s linear infinite}}"
                   + frames(k, stops + [(100, f"transform:translateX({FINISH}px)")]))
    first = [(0, 1), (pct(2.8), 0), (pct(5.33), 1), (100, 1)]
    for name, on, rest in (("lead", lambda v: v, 1), ("trail", lambda v: 1 - v, 0)):
        css.append(f".{name}{{opacity:{rest};animation:{name} {LOOP}s step-end infinite}}" + frames(name, [(t, f"opacity:{on(v)}") for t, v in first]))
    css.append(f".lock{{animation:lock {LOOP}s step-end infinite}}" + frames("lock", [(0, "opacity:0"), (pct(7.8), "opacity:1"), (100, "opacity:0")]))

    yellow, lilac = "#FFCA0A", "#C9B4EC"
    body = [f'<rect width="{W}" height="{h}" rx="6" fill="#43207A"/>',
            text("Equifiz", 30, 60, 50, "#fff", 800, 104),
            text("Fiz Quest: paper-trading duels", 208, 58, 27, lilac, 600)]
    for y in (ya, yb):
        body.append(f'<path d="M{START} {y + 9}H{W}" stroke="#2A1250" stroke-width="7" stroke-dasharray="7 8"/>'
                    f'<path d="M{START} {y + 6}H{W}" stroke="{lilac}" stroke-width="2.500"/>')
    body.append(f'<path d="M{FINISH + 4} 104V{yb + 14}" stroke="{yellow}" stroke-width="4" stroke-dasharray="9 7"/>')
    body.append(text("Market closes", 850, 92, 24, yellow, 700, 100, "end"))
    body.append(f'<g clip-path="url(#course)"><g class="a">{local(ya, "#FF7A1A")}</g><g class="b">{local(yb, "#1FA873")}</g></g>')
    for y, up, down, name in ((ya, "lead", "trail", "Player A"), (yb, "trail", "lead", "Player B")):
        cy = y - 13
        body.append(f'<g class="{up}"><circle cx="43" cy="{cy}" r="14" fill="{yellow}"/>{text("1", 43, cy + 8, 24, "#000", 800, 100, "middle")}</g>'
                    f'<g class="{down}"><circle cx="43" cy="{cy}" r="14" fill="{lilac}"/>{text("2", 43, cy + 8, 24, "#000", 800, 100, "middle")}</g>')
        body.append(text(name, 66, cy + 8, 24, "#fff", 600, 95))
    body.append(text("Load-tested with 5,000 players and 13k contests", 30, 276, 26, "#fff", 600))
    body.append(f'<g class="lock">{text("Ranks locked", 850, 276, 26, yellow, 700, 100, "end")}</g>')
    title = ("Equifiz. Fiz Quest, paper-trading duels: two trains swap the lead until the market closes and ranks lock. "
             "Load-tested with 5,000 players and 13k contests.")
    return svg(W, h, title, "".join(css), "".join(body), f'<clipPath id="course"><rect x="{START}" y="90" width="{W - START}" height="150"/></clipPath>')
