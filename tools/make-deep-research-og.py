#!/usr/bin/env python3
"""Renders the social card for the ChatGPT deep research post with Pillow.

    python3 tools/make-deep-research-og.py

Same typographic card as statistics parts 07-13 (head line, serif title, dark
panel of points, fact strip), drawn with the site's own fonts instead of a
headless browser, because this machine has no Chromium libraries. Writes
assets/img/og-deep-research.png (1200x630 at 1.5x for the social card).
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

DATE_LABEL = "14 DEC 2026"
TITLE_LINES = ["Deep research, used properly", "sources, the plan, the export"]
DECK = ("Search answers in seconds. Deep research reads for twenty minutes and returns a cited "
        "report. Two controls decide whether that report is worth reading.")
PANEL_TITLE = "A RUN, END TO END"
ROWS = [
    ("01", "/Deepresearch, or the plus menu"),
    ("02", "Sites: domains in, full-web search off"),
    ("03", "Edit the plan before the run starts"),
    ("04", "Interrupt once, narrow the focus"),
]
FACTS = ["5 to 30 minutes, cited", "Markdown, Word or PDF", "Sources before reading"]


def card():
    """Draw the 1200x630 social card."""
    h_design = 630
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
    top = 34

    # ---- head line
    K.kicker(c.d, (left, top), f"AI WORKFLOWS  ·  {DATE_LABEL}", (120, 100, 30), 10)
    K.kicker(c.d, (right, top), "DESK IN KOREA", (140, 134, 120), 10, anchor="ra")
    c.d.line([K.px(left, top + 30), K.px(right, top + 30)], fill=(206, 198, 180), width=max(1, int(K.S)))

    # ---- title
    ty = 96
    K.text(c.d, (left, ty), TITLE_LINES[0], K.font("serif", 45, weight=600, opsz=72), INK)
    K.text(c.d, (left, ty + 56), TITLE_LINES[1], K.font("serif", 45, weight=400, opsz=72), (92, 87, 76))
    c.d.rectangle(K.px(left, ty + 132, left + 44, ty + 136), fill=AMBER)

    deck_f = K.font("serif-i", 17, opsz=72)
    dy = ty + 156
    for line in K.wrap(DECK, deck_f, 590):
        K.text(c.d, (left, dy), line, deck_f, BODY)
        dy += 26

    # ---- dark panel
    px0, py0, px1 = 744, 96, 1144
    label_f = K.font("sans", 11.5, 400)
    rows = [(num, K.wrap(label, label_f, 296)) for num, label in ROWS]
    panel_h = 56 + sum(30 + 14 * (len(ls) - 1) for _, ls in rows) + 12
    c.d.rounded_rectangle(K.px(px0, py0, px1, py0 + panel_h), radius=int(8 * K.S), fill=DARK)
    K.text(c.d, (px0 + 22, py0 + 18), PANEL_TITLE, K.font("sans", 13, weight=600), CREAM)
    K.kicker(c.d, (px1 - 22, py0 + 20), "CHECKED", AMBER, 9, anchor="ra")
    ry = py0 + 58
    for num, lines in rows:
        c.d.line([K.px(px0 + 22, ry - 10), K.px(px1 - 22, ry - 10)],
                 fill=DARK_LINE, width=max(1, int(K.S)))
        K.text(c.d, (px0 + 22, ry), num, K.font("sans", 9, weight=700), (192, 154, 34))
        for j, ln in enumerate(lines):
            K.text(c.d, (px0 + 52, ry - 1 + j * 14), ln, label_f, (234, 230, 220))
        ry += 30 + 14 * (len(lines) - 1)

    # ---- fact strip
    fy = h_design - 122
    c.d.line([K.px(left, fy), K.px(right, fy)], fill=(217, 210, 194), width=max(1, int(K.S)))
    col_w = (right - left) // 3
    for i, fact in enumerate(FACTS):
        x = left + i * col_w
        K.kicker(c.d, (x, fy + 16), f"FACT {i+1:02d}", (150, 110, 10), 8)
        K.text(c.d, (x, fy + 32), fact, K.font("serif", 19, weight=500, opsz=72), INK)

    # ---- foot
    foot_y = h_design - 56
    K.kicker(c.d, (left, foot_y), "AI WORKFLOWS  ·  CHECKED AGAINST OFFICIAL DOCUMENTATION",
             (140, 134, 120), 8)
    K.kicker(c.d, (right, foot_y), "DESKINKOREA.COM", (140, 134, 120), 8, anchor="ra")

    return c.img.convert("RGB")


def main():
    og = card()
    og.save(OUT / "og-deep-research.png")
    print("og-deep-research.png", og.size)


if __name__ == "__main__":
    main()
