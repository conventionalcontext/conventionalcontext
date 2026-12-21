"""Generate the README's tutorial buttons as SVG images.

GitHub strips CSS from README files, so the README's "go on" and "learn more"
buttons are images. The website draws the same buttons with CSS
(docs/website/src/stylesheets/extra.css). Colours match the site's --cc-blue.

Run from the repository root after changing a label:
    uv run --no-project python docs/assets/buttons/generate.py
"""

from html import escape
from pathlib import Path

BLUE = "#0277c9"  # --cc-blue in extra.css
HEIGHT = 44
PAD_X = 24
FONT_SIZE = 15
FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# (file stem, label). "go" buttons move to the next step; "more" buttons open
# outside documentation and carry an arrow to say so.
BUTTONS = [
    ("1-go", "I understand SDD with OpenSpec"),
    ("1-more", "I need to learn more about SDD with OpenSpec"),
    ("2-go", "I understand why it matters"),
    ("2-more", "Show me a real docs/context/"),
    ("3-go", "I have OpenSpec installed"),
    ("3-more", "I need help installing OpenSpec"),
    ("4-go", "I have added the schema"),
    ("4-more", "I need to learn more about schemas"),
    ("5-go", "I have reviewed docs/context/"),
    ("5-more", "I need to learn more about the first change"),
    ("6-go", "I understand how changes are checked"),
    ("6-more", "I need to learn more about OpenSpec workflows"),
    ("7-go", "My main branch is protected"),
    ("7-more", "I need help with GitHub rulesets"),
    ("8-go", "Read the Reference"),
    ("8-more", "Ask a question on GitHub"),
]

# Rough advance widths, in em, for a semibold sans-serif. textLength pins the
# drawn width to this estimate, so the label always fits whatever font renders.
NARROW = set("ijlrtfI.,:;'!|/ ()")
WIDE = set("mwMW")


def text_width(label: str) -> float:
    em = 0.0
    for ch in label:
        if ch in NARROW:
            em += 0.31
        elif ch in WIDE:
            em += 0.86
        elif ch.isupper():
            em += 0.68
        else:
            em += 0.56
    return round(em * FONT_SIZE, 1)


def svg(label: str, primary: bool) -> str:
    shown = label if primary else f"{label} \u2197"
    tw = text_width(shown)
    width = round(tw + 2 * PAD_X)
    fill, stroke, colour = (BLUE, BLUE, "#ffffff") if primary else ("#ffffff", BLUE, BLUE)
    r = HEIGHT / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{HEIGHT}" viewBox="0 0 {width} {HEIGHT}" role="img" aria-label="{escape(label)}">
  <title>{escape(label)}</title>
  <rect x="1" y="1" width="{width - 2}" height="{HEIGHT - 2}" rx="{r - 1}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
  <text x="{width / 2}" y="{HEIGHT / 2}" dominant-baseline="central" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="{FONT}" font-size="{FONT_SIZE}" font-weight="600" fill="{colour}">{escape(shown)}</text>
</svg>
"""


def main() -> None:
    out = Path(__file__).parent
    for stem, label in BUTTONS:
        (out / f"{stem}.svg").write_text(svg(label, stem.endswith("-go")), encoding="utf-8")
    print(f"Wrote {len(BUTTONS)} buttons to {out}")


if __name__ == "__main__":
    main()
