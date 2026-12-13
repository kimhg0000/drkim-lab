#!/usr/bin/env python3
"""Renders the cover and the social card for statistics post 13 with Pillow.

    python3 tools/make-stat-13-card.py

The same typographic card as parts 07-12 (head line, serif title, dark panel of
four points, fact strip), drawn with the site's own fonts instead of a headless
browser, because this machine has no Chromium libraries. Writes
assets/img/cover-stat-13.jpg (1200x750) and assets/img/og-stat-13.png
(1200x630 at 2x for the social card).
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
TITLE_LINES = ["Regression, three ways", "a slope, a stack, an S-curve"]
DECK = ("One predictor became three, and the first two models are the same arithmetic in "
        "blocks. What changes first is the dependent variable.")
PANEL_TITLE = "THREE FAMILIES"
ROWS = [
    ("01", "Multiple: one slope, the rest held constant"),
    ("02", "Hierarchical: R² added per block, F change for the test"),
    ("03", "Logistic: log-odds, reported as an odds ratio"),
    ("04", "Collinearity: the VIF that flattens a slope"),
]
FACTS = ["b: 7.05 to 6.32", "R² added: .327", "OR 6.22 [3.09, 12.51]"]
PARTS = 13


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
    K.kicker(c.d, (left, top), f"STATISTICS  ·  PART {PARTS}  ·  {DATE_LABEL}", (120, 100, 30), 10)
    K.kicker(c.d, (right, top), "DESK IN KOREA", (140, 134, 120), 10, anchor="ra")
    c.d.line([K.px(left, top + 30), K.px(right, top + 30)], fill=(206, 198, 180), width=max(1, int(K.S)))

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

    # ---- progress rail
    rail_y = (h_design - 210) if tall else (h_design - 176)
    seg_w, gap = 38, 5
    for i in range(PARTS):
        c.d.rectangle(K.px(left + i * (seg_w + gap), rail_y,
                           left + i * (seg_w + gap) + seg_w, rail_y + 4),
                      fill=AMBER if i < PARTS else (221, 213, 196))

    # ---- dark panel
    px0 = 744
    py0 = 118 if tall else 96
    px1 = 1144
    label_f = K.font("sans", 11.5, 400)
    rows = [(num, K.wrap(label, label_f, 296)) for num, label in ROWS]
    panel_h = 56 + sum(30 + 14 * (len(ls) - 1) for _, ls in rows) + 12
    c.d.rounded_rectangle(K.px(px0, py0, px1, py0 + panel_h), radius=int(8 * K.S), fill=DARK)
    K.text(c.d, (px0 + 22, py0 + 18), PANEL_TITLE, K.font("sans", 13, weight=600), CREAM)
    K.kicker(c.d, (px1 - 22, py0 + 20), f"PART {PARTS}", AMBER, 9, anchor="ra")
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
    K.kicker(c.d, (left, foot_y), f"SOCIAL-SCIENCE STATISTICS  ·  PART {PARTS}", (140, 134, 120), 8)
    K.kicker(c.d, (right, foot_y), "DESKINKOREA.COM", (140, 134, 120), 8, anchor="ra")

    out = c.img.convert("RGB")
    return out


def main():
    cover = card(tall=True).resize((1200, 750), Image.LANCZOS)
    cover.save(OUT / "cover-stat-13.jpg", quality=90, subsampling=0, optimize=True, progressive=True)
    print("cover-stat-13.jpg", cover.size)

    og = card(tall=False)
    og.save(OUT / "og-stat-13.png")
    print("og-stat-13.png", og.size)


if __name__ == "__main__":
    main()
