#!/usr/bin/env python3
"""Renders 1200×750 article covers (at 2x) with Pillow, using the site's fonts.

    python3 tools/make-covers.py

The composition is code, so a cover can be corrected here and re-rendered.
Writes assets/img/cover-*.jpg (and one PNG fallback card).
"""

import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / ".fonts"
OUT = ROOT / "assets" / "img"

# Pillow cannot read woff2 directly, so the site's woff2 files are converted once.
WOFF2 = {
    "newsreader-normal-400.ttf": "newsreader-normal-400.woff2",
    "newsreader-italic-400.ttf": "newsreader-italic-400.woff2",
    "inter-normal-400.ttf": "inter-normal-400.woff2",
    "jbmono-normal.ttf": "jbmono-normal.woff2",
}


def ensure_fonts():
    missing = [t for t in WOFF2 if not (FONTS / t).exists()]
    if not missing:
        return
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        raise SystemExit("pip install fonttools brotli  (needed once to convert the woff2 fonts)")
    FONTS.mkdir(exist_ok=True)
    for ttf in missing:
        font = TTFont(str(ROOT / "assets" / "fonts" / WOFF2[ttf]))
        font.flavor = None
        font.save(str(FONTS / ttf))

S = 1.5                     # supersample factor (canvas 1800x1125)
W, H = int(1200 * S), int(750 * S)

INK = (19, 18, 16)
PAPER = (247, 243, 233)
CREAM = (246, 241, 228)
AMBER = (232, 181, 17)
AMBER_DEEP = (143, 100, 0)


def px(*values):
    return tuple(int(round(v * S)) for v in values)


def font(family, size, weight=None, opsz=None):
    path = {
        "serif": FONTS / "newsreader-normal-400.ttf",
        "serif-i": FONTS / "newsreader-italic-400.ttf",
        "sans": FONTS / "inter-normal-400.ttf",
        "mono": FONTS / "jbmono-normal.ttf",
    }[family]
    f = ImageFont.truetype(str(path), int(round(size * S)))
    try:
        if family == "serif":
            f.set_variation_by_axes([weight or 500, opsz if opsz is not None else 72])
        elif family == "serif-i":
            f.set_variation_by_axes([opsz if opsz is not None else 72])
        else:
            f.set_variation_by_axes([weight or 400])
    except Exception:
        pass
    return f


def text(draw, xy, s, f, fill, tracking=0, anchor="la"):
    """Draw with letter-spacing (design units, 1200×750 space)."""
    x, y = px(*xy)
    if not tracking:
        draw.text((x, y), s, font=f, fill=fill, anchor=anchor)
        return
    tr = tracking * S
    total = sum(f.getlength(ch) + tr for ch in s) - tr
    if anchor.startswith("r"):
        x -= total
    elif anchor.startswith("m"):
        x -= total / 2
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill, anchor="l" + anchor[1])
        x += f.getlength(ch) + tr


def measure(s, f, tracking=0):
    return (sum(f.getlength(ch) for ch in s) + tracking * S * max(0, len(s) - 1)) / S


def wrap(s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if measure(test, f) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def glow(img, cx, cy, rx, ry, color, strength=0.5):
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    alpha = np.clip(1 - d, 0, 1) ** 2.2 * strength
    layer = np.zeros((h, w, 4), dtype=np.uint8)
    layer[..., :3] = color
    layer[..., 3] = (alpha * 255).astype(np.uint8)
    return Image.alpha_composite(img, Image.fromarray(layer, "RGBA"))


def hairlines(img, color, every, alpha):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x = 0
    while x < img.size[0]:
        d.line([(x, 0), (x, img.size[1])], fill=color + (alpha,), width=int(S))
        x += every * S
    return Image.alpha_composite(img, layer)


def grain(img, amount=5):
    w, h = img.size
    rng = np.random.default_rng(11)
    noise = rng.normal(0, amount, (h, w)).astype(np.int16)
    base = np.clip(np.array(img.convert("RGB")).astype(np.int16) + noise[..., None], 0, 255)
    return Image.fromarray(base.astype(np.uint8), "RGB")


class Canvas:
    """RGBA canvas with an alpha-compositing shape layer."""

    def __init__(self, bg):
        self.img = Image.new("RGBA", (W, H), bg + (255,))
        self.shapes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.sd = ImageDraw.Draw(self.shapes)

    def glow(self, *a, **k):
        self.img = glow(self.img, *a, **k)
        return self

    def hairlines(self, *a, **k):
        self.img = hairlines(self.img, *a, **k)
        return self

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=None):
        kw = {"fill": fill, "outline": outline, "width": max(1, int(width * S))}
        if radius:
            self.sd.rounded_rectangle(px(x0, y0, x1, y1), radius=radius * S, **kw)
        else:
            self.sd.rectangle(px(x0, y0, x1, y1), **kw)

    def line(self, x0, y0, x1, y1, fill, width=1):
        self.sd.line(px(x0, y0, x1, y1), fill=fill, width=max(1, int(width * S)))

    def flush(self):
        self.img = Image.alpha_composite(self.img, self.shapes)
        self.shapes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.sd = ImageDraw.Draw(self.shapes)
        return self

    @property
    def draw(self):
        return ImageDraw.Draw(self.img)

    @property
    def d(self):
        return ImageDraw.Draw(self.img)

    def save(self, path, quality=88):
        self.img.convert("RGB").save(path, quality=quality, subsampling=0, optimize=True)


def kicker(draw, xy, s, color, size=11, anchor="la", tracking=0.16):
    text(draw, xy, s.upper(), font("mono", size, weight=500), color, tracking=tracking, anchor=anchor)


# ---------------------------------------------------------------- cover A
def cover_a():
    c = Canvas(INK)
    c.glow(W * 0.92, H * -0.04, W * 0.56, H * 0.74, AMBER, 0.30)
    c.hairlines(CREAM, 118, 14)
    c.line(56, 80, 1144, 80, CREAM + (28,))
    c.line(56, 650, 1144, 650, CREAM + (36,))
    c.rect(56, 258, 94, 260, fill=AMBER)

    # five-slot panel (drawn as translucent shapes, text goes on top)
    pw, ph, gap = 306, 40, 8
    x0 = 1144 - pw
    labels = ["Source", "Role", "Request", "Format", "Grounding"]
    y0 = 566 - (len(labels) * ph + (len(labels) - 1) * gap)
    c.line(x0, y0 - 10, 1144, y0 - 10, AMBER + (95,))
    for i in range(len(labels)):
        by = y0 + i * (ph + gap)
        c.rect(x0, by, 1144, by + ph, fill=(232, 181, 17, 14), outline=AMBER + (72,))
        c.line(1144 - 18, by + ph / 2, 1144 - 44, by + ph / 2, AMBER + (120,))
    c.flush()

    d = c.d
    kicker(d, (56, 44), "AI Workflows   ·   Field note 01", AMBER)
    kicker(d, (1144, 44), "Dr. Kim's Lab", CREAM + (120,), anchor="ra")

    title = font("serif", 70, weight=500, opsz=72)
    y = 296
    text(d, (56, y), "Five prompts", title, CREAM)
    prefix = "that "
    text(d, (56, y + 73), prefix, title, CREAM)
    x2 = 56 + measure(prefix, title)
    it = font("serif-i", 70, opsz=72)
    text(d, (x2 - 1, y + 73), "actually", it, AMBER)
    x3 = x2 - 1 + measure("actually", it)
    text(d, (x3 - 1, y + 73), " work.", title, CREAM)

    deck = font("sans", 15.5, weight=400)
    dy = y + 73 + 106
    for line in wrap("Gemini Notebook, formerly NotebookLM. The five slots that keep an answer tethered to your sources.", deck, 420):
        text(d, (56, dy), line, deck, CREAM + (168,))
        dy += 25

    kicker(d, (x0, y0 - 34), "The five slots", CREAM + (105,), 9)
    for i, label in enumerate(labels):
        by = y0 + i * (ph + gap)
        kicker(d, (x0 + 13, by + 15), f"{i + 1:02d}", AMBER, 9, tracking=0.1)
        text(d, (x0 + 46, by + 9), label, font("sans", 13, 400), CREAM + (222,))

    kicker(d, (56, 668), "Research tools · prompt guide", CREAM + (115,), 9)
    kicker(d, (1144, 668), "Dec 2026", AMBER, 9, anchor="ra")
    return grain(c.img, 4)


# ---------------------------------------------------------------- cover B
def cover_b():
    c = Canvas(PAPER)
    c.glow(W * 0.94, H * 0.01, W * 0.5, H * 0.62, AMBER, 0.30)
    c.hairlines(INK, 118, 11)
    c.line(56, 80, 1144, 80, INK + (34,))
    c.line(56, 650, 1144, 650, INK + (44,))
    c.rect(56, 254, 94, 256, fill=AMBER_DEEP)

    labels = ["Subject", "Action", "Style", "Light", "Frame", "Constraint"]
    cw, ch, cg = 166, 92, 10
    gx = 1144 - (cw * 2 + cg)
    gy = 600 - (ch * 3 + cg * 2)
    for i in range(len(labels)):
        col, row = i % 2, i // 2
        x = gx + col * (cw + cg)
        yy = gy + row * (ch + cg)
        c.rect(x, yy, x + cw, yy + ch, fill=(255, 255, 255, 168), outline=(20, 19, 15, 42))
    c.flush()

    d = c.d
    kicker(d, (56, 44), "AI Workflows   ·   Field note 02", AMBER_DEEP)
    kicker(d, (1144, 44), "Dr. Kim's Lab", INK + (105,), anchor="ra")

    title = font("serif", 68, weight=500, opsz=72)
    y = 292
    text(d, (56, y), "Six slots.", title, INK)
    it = font("serif-i", 66, opsz=72)
    text(d, (56, y + 71), "No blank spaces.", it, AMBER_DEEP)

    deck = font("sans", 15.5, weight=400)
    dy = y + 71 + 100
    for line in wrap("The prompt formula for Nano Banana 3, and the one line that keeps an edit from wrecking the original.", deck, 405):
        text(d, (56, dy), line, deck, (58, 54, 46, 218))
        dy += 25

    for i, label in enumerate(labels):
        col, row = i % 2, i // 2
        x = gx + col * (cw + cg) + 14
        yy = gy + row * (ch + cg) + 13
        kicker(d, (x, yy), f"{i + 1:02d}", AMBER_DEEP, 8.5, tracking=0.1)
        text(d, (x, yy + 27), label, font("sans", 13, 500), (38, 35, 29, 255))

    kicker(d, (56, 668), "Image models · prompt guide", INK + (115,), 9)
    kicker(d, (1144, 668), "Dec 2026", AMBER_DEEP, 9, anchor="ra")
    return grain(c.img, 4)


# ---------------------------------------------------------------- default
def cover_bridge():
    """Psychology note: 'Fear, misplaced.' (2026-12-12)"""
    c = Canvas(INK)
    c.glow(W * 0.93, H * -0.02, W * 0.58, H * 0.78, AMBER, 0.26)
    c.hairlines(CREAM, 118, 13)
    c.line(56, 80, 1144, 80, CREAM + (28,))
    c.line(56, 650, 1144, 650, CREAM + (36,))
    c.rect(56, 250, 94, 252, fill=AMBER)

    rows = [("Called her back", "50% / 12.5%"),
            ("Imagery score (1-5)", "2.47 / 1.41"),
            ("Male interviewer", "no effect")]
    pw, ph, gap = 306, 46, 8
    x0 = 1144 - pw
    y0 = 566 - (len(rows) * ph + (len(rows) - 1) * gap)
    c.line(x0, y0 - 10, 1144, y0 - 10, AMBER + (95,))
    for i in range(len(rows)):
        by = y0 + i * (ph + gap)
        c.rect(x0, by, 1144, by + ph, fill=(232, 181, 17, 14), outline=AMBER + (72,))
    c.flush()

    d = c.d
    kicker(d, (56, 44), "Psychology   \u00b7   Field note 03", AMBER)
    kicker(d, (1144, 44), "Dr. Kim's Lab", CREAM + (120,), anchor="ra")

    title = font("serif", 84, weight=500, opsz=72)
    text(d, (54, 276), "Fear,", title, CREAM)
    text(d, (54, 376), "misplaced.", font("serif-i", 84, opsz=72), AMBER)

    deck = font("sans", 15.5, weight=400)
    dy = 508
    for line in wrap("Why a frightening bridge made a stranger more attractive, and what the 1974 paper actually reported.", deck, 430):
        text(d, (56, dy), line, deck, CREAM + (168,))
        dy += 25

    kicker(d, (x0, y0 - 34), "The paper in three numbers", CREAM + (105,), 9)
    for i, (label, value) in enumerate(rows):
        by = y0 + i * (ph + gap)
        text(d, (x0 + 13, by + 3), value, font("serif", 20, weight=500, opsz=32), AMBER)
        text(d, (x0 + 13, by + 27), label, font("sans", 10.5, 400), CREAM + (160,))

    kicker(d, (56, 668), "Dutton & Aron, 1974 \u00b7 JPSP 30(4)", CREAM + (115,), 9)
    kicker(d, (1144, 668), "Dec 2026", AMBER, 9, anchor="ra")
    return grain(c.img, 4)


def cover_default():
    c = Canvas(INK)
    c.glow(W * 0.84, H * 0.0, W * 0.54, H * 0.7, AMBER, 0.26)
    c.hairlines(CREAM, 118, 12)
    c.line(56, 80, 1144, 80, CREAM + (28,))
    c.line(56, 650, 1144, 650, CREAM + (36,))
    c.flush()

    d = c.d
    kicker(d, (56, 44), "Dr. Kim's Lab", AMBER)
    kicker(d, (1144, 44), "Notes · est. 2026", CREAM + (105,), anchor="ra")

    text(d, (54, 172), "K", font("serif", 104, weight=500, opsz=72), AMBER)
    title = font("serif", 62, weight=500, opsz=72)
    text(d, (56, 316), "A working notebook,", title, CREAM)
    text(d, (56, 382), "kept in public.", title, CREAM)
    text(d, (56, 472), "Statistics · AI workflows · Psychology",
         font("sans", 15, 400), CREAM + (155,))

    kicker(d, (56, 668), "Daegu, Korea", CREAM + (105,), 9)
    kicker(d, (1144, 668), "kimhg0000.github.io/drkim-lab", AMBER, 9, anchor="ra")
    return grain(c.img, 4)


# cover-a, cover-b and cover-bridge were the typographic cards for the Gemini Notebook,
# Nano Banana 3 and suspension bridge posts; those posts now use photographs and
# editorial illustrations, so the cards are no longer generated here.
JOBS = [("cover-default", cover_default)]


def main():
    ensure_fonts()
    OUT.mkdir(exist_ok=True)
    for name, fn in JOBS:
        img = fn()
        target = OUT / f"{name}.jpg"
        img.save(target, quality=88, subsampling=0, optimize=True, progressive=True)
        print(f"{target}  {img.size[0]}×{img.size[1]}  {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
