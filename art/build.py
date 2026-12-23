"""Draws every picture in the README.

    pip install -r art/requirements.txt
    python art/build.py

Words on the station board and indicator are at the top of station.py.
"""
from pathlib import Path

import panels
import stack
import station
import ticket

OUT = Path(__file__).parent.parent / "assets"

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    pictures = {"ticket": ticket.build()}
    for theme in ("day", "night"):
        pictures[f"station-{theme}"] = station.build(theme)
        pictures[f"stack-{theme}"] = stack.build(theme)
        for name, draw in panels.PANELS.items():
            pictures[f"{name}-{theme}"] = draw(theme)
    for name, markup in pictures.items():
        (OUT / f"{name}.svg").write_text(markup, encoding="utf-8", newline="\n")
        print(f"{name}.svg  {len(markup) / 1024:.0f} KB")
