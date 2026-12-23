"""The contact card: a card train ticket, stamped on arrival."""
from kit import arc_text, frames, svg, text

W, H = 880, 244


def build():
    ink, violet = "#1A1014", "#4B2391"
    css = "".join([
        ".stamp{transform-origin:728px 122px;animation:stamp 10s infinite}",
        frames("stamp", [
            (0, "opacity:0;transform:scale(1.9) rotate(9deg)"), (9, "opacity:0;transform:scale(1.9) rotate(9deg);animation-timing-function:cubic-bezier(.6,0,.9,.4)"),
            (12, "opacity:1;transform:none"), (95, "opacity:1;transform:none"), (100, "opacity:0;transform:none")]),
        ".card{animation:thud 10s infinite}",
        frames("thud", [(0, "transform:none"), (12, "transform:none"), (12.8, "transform:translateY(3px)"), (14.5, "transform:none"), (100, "transform:none")]),
    ])
    # Small punched notch on the lower edge, and rounded card corners
    card = f"M8 4H{W - 8}q4 0 4 4V{H - 12}q0 4 -4 4H452v-13q0 -9 -9 -9h-6q-9 0 -9 9v13H8q-4 0 -4 -4V8q0 -4 4 -4z"
    waves = "".join(f"M0 {y}" + "q11 -7 22 0t22 0" * 20 for y in range(6, H, 11))
    words = "".join([
        text("पुढील स्टेशन", 40, 52, 27, ink, 600), text("अगला स्टेशन", 204, 52, 27, ink, 600), text("Next station", 372, 52, 27, ink, 600),
        text("Your team", 36, 138, 98, ink, 800, 112),
        text("Full-time backend, full-stack or AI", 40, 184, 28, ink, 600),
        text("Write to me", 40, 219, 24, violet, 700),
    ])
    cx, cy = 728, 122
    stamp = "".join([
        f'<circle cx="{cx}" cy="{cy}" r="93" fill="none" stroke="{violet}" stroke-width="5"/>',
        f'<circle cx="{cx}" cy="{cy}" r="60" fill="none" stroke="{violet}" stroke-width="2.500"/>',
        arc_text("AVADHUT KASKAR", cx, cy, 69, 23, violet, -77, 800, 100, 1.4),
        arc_text("OPEN TO WORK", cx, cy, 84, 23, violet, 242, 800, 100, 1.4, inside=True),
        text("मुंबई", cx, cy - 2, 38, violet, 800, 100, "middle"),
        text("MUMBAI", cx, cy + 36, 22, violet, 800, 100, "middle", 1),
    ])
    body = (
        f'<g class="card"><path d="{card}" fill="#F5B5AE"/><g clip-path="url(#card)">'
        f'<path d="{waves}" fill="none" stroke="#EE9F98" stroke-width="1.3"/>'
        f'<path d="M560 {H}L660 0h34L594 {H}zM612 {H}L712 0h12L624 {H}z" fill="#D8343F" opacity=".85"/></g>{words}'
        f'<g class="stamp"><circle cx="{cx}" cy="{cy}" r="95" fill="#F5B5AE" opacity=".82"/><g transform="rotate(-11 {cx} {cy})">{stamp}</g></g></g>'
    )
    title = "A train ticket. Next station: your team. Full-time backend, full-stack or AI. Stamped: Avadhut Kaskar, Mumbai, open to work."
    return svg(W, H, title, css, body, f'<clipPath id="card"><path d="{card}"/></clipPath>')
