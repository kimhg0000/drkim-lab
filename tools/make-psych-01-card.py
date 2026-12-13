#!/usr/bin/env python3
"""Renders the cover and the social card for the career-psychology note 01.

    python3 tools/make-psych-01-card.py

Same typographic card as the statistics series (head line, serif title, dark
panel of four points, fact strip), drawn with the site's own fonts.
Writes assets/img/cover-psych-01.jpg (1200x750) and
assets/img/og-psych-01.png (1200x630 at 2x for the social card).
"""
import importlib.util
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("covers", ROOT / "tools" / "make-covers.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

OUT = ROOT / "assets" / "img"
INK = K.INK
PAPER = (250, 247, 240)
CREAM = (246, 241, 228)
AMBER = K.AMBER
DARK = (22, 21, 26)
DARK_LINE = (52, 50, 58)
BODY = (62, 58, 51)

DATE_LABEL = "13 DEC 2026"
TITLE_LINES = ["Half the questions,", "almost all the reliability"]
DECK = ("The 25-item CDMSE-SF took a fifty-item scale down to twenty-five, kept the alphas, "
        "and became the default measure of career decision self-efficacy.")
PANEL_TITLE = "WHAT THE SHORT FORM DID"
ROWS = [
    ("01", "Item pool: 50 to 25, five per task"),
    ("02", "Total alpha: .97 down to .94"),
    ("03", "Five subscales: .73 to .83"),
    ("04", "Indecision down, identity up"),
]
FACTS = ["alpha .94, 25 items", "N = 180 students", "alpha .90, 77 Korean studies"]


def card(tall=True):
    """Draw the card. Coordinates are in the 1200x750 design space."""
    h_design = 750 if tall else 630
    scale = 1.5
    canvas = Image.new("RGBA", (int(1200 * scale), int(h_design * scale)), PAPER + (255,))
    K.S = scale
    K.W, K.H = canvas.size
    c = K.Canvas.__new__(K.Canvas)
    c.img = canvas
    c.shapes = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    from PIL import ImageDraw
    c.sd = ImageDraw.Draw(c.shapes)

    c.glow(K.W * 0.98, K.H * -0.06, K.W * 0.55, K.H * 0.8, AMBER, 0.16)

    left, right = 56, 1144
    top = 42 if tall else 34

    # ---- head line
    K.kicker(c.d, (left, top), f"CAREER PSYCHOLOGY  ·  PAPER 01  ·  {DATE_LABEL}", (120, 100, 30), 10)
    K.kicker(c.d, (right, top), "DESK IN KOREA", (140, 134, 120), 10, anchor="ra")
    c.d.line([K.px(left, top + 30), K.px(right, top + 30)], fill=(206, 198, 180),
             width=max(1, int(K.S)))

    # ---- title
    ty = 118 if tall else 96
    K.text(c.d, (left, ty), TITLE_LINES[0], K.font("serif", 50, weight=600, opsz=72), INK)
    K.text(c.d, (left, ty + 60), TITLE_LINES[1], K.font("serif", 50, weight=400, opsz=72), (92, 87, 76))
    c.d.rectangle(K.px(left, ty + 142, left + 44, ty + 146), fill=AMBER)

    deck_f = K.font("serif-i", 17, opsz=72)
    dy = ty + 168
    for line in K.wrap(DECK, deck_f, 590):
        K.text(c.d, (left, dy), line, deck_f, BODY)
        dy += 26

    # ---- before / after (tall card only)
    if tall:
        by = 366
        c.d.line([K.px(left, by - 22), K.px(left + 600, by - 22)], fill=(217, 210, 194),
                 width=max(1, int(K.S)))
        K.kicker(c.d, (left, by), "BEFORE", (140, 134, 120), 8)
        K.text(c.d, (left, by + 16), "50 items, 10 per task, alpha .97",
               K.font("serif", 23, weight=500, opsz=72), INK)
        K.kicker(c.d, (left, by + 66), "AFTER", (150, 110, 10), 8)
        K.text(c.d, (left, by + 82), "25 items, 5 per task, alpha .94",
               K.font("serif", 23, weight=500, opsz=72), AMBER)

    # ---- dark panel
    px0 = 744
    py0 = 118 if tall else 96
    px1 = 1144
    label_f = K.font("sans", 11.5, 400)
    rows = [(num, K.wrap(label, label_f, 296)) for num, label in ROWS]
    panel_h = 56 + sum(30 + 14 * (len(ls) - 1) for _, ls in rows) + 12
    c.d.rounded_rectangle(K.px(px0, py0, px1, py0 + panel_h), radius=int(8 * K.S), fill=DARK)
    K.text(c.d, (px0 + 22, py0 + 18), PANEL_TITLE, K.font("sans", 13, weight=600), CREAM)
    K.kicker(c.d, (px1 - 22, py0 + 20), "1996", AMBER, 9, anchor="ra")
    ry = py0 + 58
    for num, lines in rows:
        c.d.line([K.px(px0 + 22, ry - 10), K.px(px1 - 22, ry - 10)],
                 fill=DARK_LINE, width=max(1, int(K.S)))
        K.text(c.d, (px0 + 22, ry), num, K.font("sans", 9, weight=700), (192, 154, 34))
        for j, ln in enumerate(lines):
            K.text(c.d, (px0 + 52, ry - 1 + j * 14), ln, label_f, (234, 230, 220))
        ry += 30 + 14 * (len(lines) - 1)

    # ---- fact strip
    fy = (h_design - 140) if tall else (h_design - 122)
    c.d.line([K.px(left, fy), K.px(right, fy)], fill=(217, 210, 194), width=max(1, int(K.S)))
    col_w = (right - left) // 3
    for i, fact in enumerate(FACTS):
        x = left + i * col_w
        K.kicker(c.d, (x, fy + 16), f"FACT {i+1:02d}", (150, 110, 10), 8)
        K.text(c.d, (x, fy + 32), fact, K.font("serif", 19, weight=500, opsz=72), INK)

    # ---- foot
    foot_y = h_design - 56
    K.kicker(c.d, (left, foot_y), "CAREER PSYCHOLOGY  ·  01", (140, 134, 120), 8)
    K.kicker(c.d, (right, foot_y), "DESKINKOREA.COM", (140, 134, 120), 8, anchor="ra")

    out = c.img.convert("RGB")
    return out


def main():
    cover = card(tall=True).resize((1200, 750), Image.LANCZOS)
    cover.save(OUT / "cover-psych-01.jpg", quality=90, subsampling=0, optimize=True, progressive=True)
    print("cover-psych-01.jpg", cover.size)

    og = card(tall=False)
    og.save(OUT / "og-psych-01.png")
    print("og-psych-01.png", og.size)


if __name__ == "__main__":
    main()
