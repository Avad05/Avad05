"""Project diagrams drawn as railway signal-cabin panels.

Yellow lamps show the route that is set, red lamps show where the train is.
Each panel follows the real flow of the project it describes.
"""
from kit import frames, num, svg, text, width

W, TILE = 880, 22
DAY = dict(tile="#CBD5C8", line="#B9C5B6", frame="#5B665F", track="#27302B", off="#56625B",
           ink="#121C17", soft="#3B4A42", post="#27302B")
NIGHT = dict(tile="#2C3833", line="#242F2A", frame="#111815", track="#0C110F", off="#2F3B35",
             ink="#EAF2EA", soft="#B4C4B8", post="#AEBCB2")
ROUTE, OCCUPIED, CLEAR = "#FFD84A", "#FF3B2F", "#2FD673"


class Panel:
    def __init__(self, theme, height, loop):
        self.c = NIGHT if theme == "night" else DAY
        self.h, self.loop, self.css, self.body, self.n = height, loop, [], [], 0

    def pct(self, t):
        return round(t / self.loop * 100, 3)

    def add(self, *markup):
        self.body += markup

    def label(self, s, x, y, size=24, anchor="start", soft=False, wght=600):
        self.add(text(s, x, y, size, self.c["soft" if soft else "ink"], wght, 95, anchor))

    def track(self, *paths, pitch=TILE):
        d = "".join(paths)
        self.add(f'<path d="{d}" fill="none" stroke="{self.c["track"]}" stroke-width="16" stroke-linejoin="round"/>')
        for p in paths:
            self.add(f'<path d="{p}" fill="none" stroke="{self.c["off"]}" stroke-width="6" stroke-dasharray="10 {num(pitch - 10)}"/>')

    def animate(self, prop, stops, ease="step-end"):
        """Keyframes from (seconds, value) pairs. Returns the class name to use."""
        name = f"a{self.n}"
        self.n += 1
        rows = [(self.pct(t), f"{prop}:{v}") for t, v in stops]
        self.css.append(f".{name}{{animation:{name} {self.loop}s {ease} infinite}}" + frames(name, rows))
        return name

    def shown(self, *spans, rest=1):
        """A class that is visible only during the given (start, end) seconds.

        rest is its opacity for people who have motion turned off.
        """
        stops = [(0, 0)] if spans[0][0] > 0 else []
        for a, b in spans:
            stops += [(a, 1), (b, 0)]
        name = self.animate("opacity", stops)
        if not rest:
            self.css.append(f".{name}{{opacity:0}}")
        return name

    def lit(self, d, *spans, pitch=TILE, rest=1):
        self.add(f'<path class="{self.shown(*spans, rest=rest)}" d="{d}" fill="none" stroke="{ROUTE}" '
                 f'stroke-width="6" stroke-dasharray="10 {num(pitch - 10)}"/>')

    def run(self, d, moves, rest, pitch=TILE):
        """A three-lamp train. moves: (seconds, lamp index of its tail)."""
        gap = num(pitch - 10)
        name = f"a{self.n}"
        self.n += 1
        rows = []
        for i, (t, pos) in enumerate(moves):
            steps = abs(moves[i + 1][1] - pos) if i + 1 < len(moves) else 0
            timing = f"steps({steps})" if steps else "step-end"
            rows.append((self.pct(t), f"stroke-dashoffset:{num(-pos * pitch)}px;animation-timing-function:{timing}"))
        self.css.append(f".{name}{{animation:{name} {self.loop}s infinite}}" + frames(name, rows))
        self.add(f'<path class="{name}" d="{d}" fill="none" stroke="{OCCUPIED}" stroke-width="8" '
                 f'stroke-dasharray="10 {gap} 10 {gap} 10 9999" stroke-dashoffset="{num(-rest * pitch)}"/>')

    def lamp(self, x, y, colour, *spans, r=7, rest=1):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r + 2}" fill="{self.c["track"]}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{self.c["off"]}"/>'
                 f'<circle class="{self.shown(*spans, rest=rest)}" cx="{x}" cy="{y}" r="{r}" fill="{colour}"/>')

    def signal(self, x, track_y, *green):
        """A two-aspect signal: red unless one of the green spans is running."""
        top = track_y - 52
        self.add(f'<path d="M{x} {track_y - 8}V{top + 30}" stroke="{self.c["post"]}" stroke-width="4"/>'
                 f'<rect x="{x - 10}" y="{top}" width="20" height="36" rx="10" fill="#0B0E0D"/>'
                 f'<circle cx="{x}" cy="{top + 10}" r="6" fill="#17402A"/><circle cx="{x}" cy="{top + 26}" r="6" fill="{OCCUPIED}"/>'
                 f'<g class="{self.shown(*green)}"><circle cx="{x}" cy="{top + 10}" r="6" fill="{CLEAR}"/>'
                 f'<circle cx="{x}" cy="{top + 26}" r="6" fill="#4A1512"/></g>')

    def render(self, title):
        c, h = self.c, self.h
        defs = (f'<pattern id="t" width="{TILE}" height="{TILE}" patternUnits="userSpaceOnUse">'
                f'<path d="M{TILE} 0H0V{TILE}" fill="none" stroke="{c["line"]}" stroke-width="1.6"/></pattern>')
        back = (f'<rect width="{W}" height="{h}" rx="6" fill="{c["frame"]}"/>'
                f'<rect x="5" y="5" width="{W - 10}" height="{h - 10}" rx="2" fill="{c["tile"]}"/>'
                f'<rect x="5" y="5" width="{W - 10}" height="{h - 10}" rx="2" fill="url(#t)"/>')
        return svg(W, h, title, "".join(self.css), back + "".join(self.body), defs)


def safarsaathi(theme):
    p = Panel(theme, 266, 13)
    c = p.c
    ask = ["How", "long", "from", "Andheri", "to", "Churchgate", "?"]
    places, gap = ("Andheri", "Churchgate"), 8
    reply = "Direct local, about 35 minutes"
    size, y = 25, 136

    # The Western line from Andheri to Churchgate: 16 stations, a lamp at and between each.
    x0, x1 = 66, 814
    pitch = (x1 - x0) / 30
    line = f"M{x0 - 5} {y}H{x1 + 5}"
    p.track(line, pitch=pitch)
    p.lit(line, (3.0, 12.4), pitch=pitch)
    named = {0: "Andheri", 4: "Bandra", 7: "Dadar", 11: "Mumbai Central", 15: "Churchgate"}
    for i in range(16):
        x = x0 + i * pitch * 2
        end = i in (0, 15)
        p.add(f'<circle cx="{num(x)}" cy="{y}" r="{9 if end else 6}" fill="#fff" stroke="{c["track"]}" stroke-width="{4 if end else 3}"/>')
        if end:
            p.add(f'<circle class="{p.shown((2.4, 12.4))}" cx="{num(x)}" cy="{y}" r="9" fill="{ROUTE}" stroke="{c["track"]}" stroke-width="4"/>')
        if i in named:
            p.label(named[i], x, y + 36, 21, "middle")

    p.run(line, [(0, -3), (3.4, -3), (7.0, 27), (12.4, 27), (12.5, 31)], 27, pitch)

    # The question, typed out, with the two places picked out once it is understood
    bw = sum(width(w, size, 600, 100) for w in ask) + gap * (len(ask) - 1) + 36
    p.add(f'<path d="M24 34q0 -10 10 -10H{num(24 + bw - 10)}q10 0 10 10V64q0 10 -10 10H46l-14 12v-12q-8 -1 -8 -10z" fill="#fff"/>')
    at, marks = 42, []
    for i, word in enumerate(ask):
        ww = width(word, size, 600, 100)
        at -= 3 if word == "?" else 0
        if word in places:
            p.add(f'<rect class="{p.shown((2.2, 12.4))}" x="{num(at - 3)}" y="32" width="{num(ww + 6)}" height="34" rx="5" fill="{ROUTE}"/>')
        marks.append(f'<g class="{p.shown((.25 + i * .25, 12.6))}">{text(word, at, 57, size, "#111", 600, 100)}</g>')
        at += ww + gap
    p.add(*marks)
    p.label("Gemini reads the question", 856, 57, 23, "end", soft=True)

    rw = width(reply, size, 600, 100) + 36
    rx = 856 - rw
    p.add(f'<g class="{p.shown((7.3, 12.6))}"><path d="M{num(rx)} 204q0 -10 10 -10H846q10 0 10 10v30q0 9 -8 10v10l-13 -10H{num(rx + 10)}q-10 0 -10 -10z" fill="#CFF5BE"/>'
          + text(reply, rx + 18, 227, size, "#111", 600, 100) + "</g>")
    p.label("OpenTripPlanner supplies every route and time", 24, 227, 23, soft=True)
    return p.render("SafarSaathi: a commuter asks how long Andheri to Churchgate takes. Gemini reads the question, "
                    "OpenTripPlanner works out the route, and the reply says a direct local takes about 35 minutes.")


def pr_synthesizer(theme):
    p = Panel(theme, 232, 11)
    y, d, a, b = 121, 53.1, 330, 603  # d keeps the three tracks' lamps in step where they rejoin
    mid = f"M0 {y}H{W}"
    up, down = (f"M0 {y}H{a}l{d} {s * d}H{b}l{d} {-s * d}H{W}" for s in (-1, 1))
    p.track(up, down, mid)
    for route in (up, down, mid):
        p.lit(route, (0, 8.0))
    done = {"Security": (y - d, 3.9), "Database": (y, 4.7), "Performance": (y + d, 5.5)}
    for name, (ty, t) in done.items():
        p.label(name, 396, ty - 15, 23)
        p.lamp(590, num(ty - 23), CLEAR, (t, 10.4), r=6)
    for route, extra in ((up, 1), (down, 1), (mid, 0)):
        go = 6.0 - extra * .07
        p.run(route, [(0, -3), (1.0, 9), (1.9, 9), (2.8 + extra * .07, 21 + extra), (go, 21 + extra), (go + 1.33 + extra * .07, 40 + extra * 2)], 21 + extra)
    p.label("Pull request opens", 24, y - 24)
    p.lamp(256, y + 34, ROUTE, (1.0, 10.4), r=6)
    p.label("Looks up related code", 24, y + 42, 23, soft=True)
    p.label("One review", 680, y - 24)
    p.lamp(846, y - 32, CLEAR, (7.2, 10.4), r=6)
    p.label("posted on the PR", 680, y + 42, 23, soft=True)
    return p.render("PR Synthesizer: a pull request comes in, related code is looked up, then security, database and "
                    "performance agents work in parallel and rejoin as one review on the pull request.")


def legal_rag(theme):
    p = Panel(theme, 232, 14)
    y, low, s1, s2 = 104, 170, 396, 594
    drop = low - y
    answer = f"M0 {y}H{W}"
    refuse = f"M0 {y}H{s2 + 44}l{drop} {drop}H{W}"
    early = f"M0 {y}H{s1 + 44}l{drop} {drop}H{W}"
    p.track(early, refuse, answer)
    # The route is only ever lit as far as the next red signal. s1, s2 sit on whole tiles.
    p.lit(f"M0 {y}H{s1}", (0, 5.3), (7.0, 12.9))
    p.lit(f"M{s1} {y}H{s2}", (2.3, 5.3), (9.3, 12.9))
    p.lit(f"M{s2} {y}H{W}", (3.7, 5.3))
    p.lit(f"M{s2} {y}h44l{drop} {drop}H{W}", (11.0, 12.9), rest=0)
    p.run(answer, [(0, -3), (.7, 6), (1.2, 6), (1.7, 14), (2.4, 14), (3.0, 23), (3.8, 23), (5.0, 40)], 23)
    p.run(refuse, [(0, -3), (7.0, -3), (7.7, 6), (8.2, 6), (8.7, 14), (9.4, 14), (10.0, 23), (11.4, 23), (12.7, 43)], -3)
    p.signal(s1, y, (2.3, 5.3), (9.3, 12.9))
    p.signal(s2, y, (3.7, 5.3))
    p.label("Question", 24, y - 22)
    p.label("Finds passages", 150, y - 22, soft=True)
    p.label("Score check", s1, y - 62, 23, "middle")
    p.label("Relevance check", s2, y - 62, 23, "middle")
    p.label("Answer + sources", 632, y - 22)
    p.lamp(846, y - 30, CLEAR, (4.7, 6.6), r=6)
    p.label("Says it doesn’t know, rather than guess", 418, low + 40)
    p.lamp(846, low + 32, OCCUPIED, (12.3, 13.7), r=6, rest=0)
    return p.render("Legal RAG API: a question finds passages, then must pass a score check and a relevance check. "
                    "Good evidence runs through to an answer with sources. Weak evidence is diverted to a no-answer siding.")


PANELS = {"safarsaathi": safarsaathi, "pr-synthesizer": pr_synthesizer, "legal-rag": legal_rag}
