#!/usr/bin/env python3
"""Cover (1200x750) and OG card (1800x944) for the Prompt Drawer post.

Both are built from the real screenshots of deskinkorea.com/prompts/ so the card shows the
page itself instead of an illustration or a type-only card. Run from the repo root:

    python3 tools/make-prompt-drawer-cover.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / ".fonts"
IMG = ROOT / "assets" / "img"
SHOTS = pathlib.Path("/workspace/downloads/blog/prompts-shots")

PAPER = (247, 243, 233)
INK = (19, 18, 16)
BODY = (74, 71, 64)
RULE = (214, 207, 191)
MUTED = (107, 101, 88)


def font(family, size, s, weight=None, opsz=None):
    path = {
        "serif": FONTS / "newsreader-normal-400.ttf",
        "sans": FONTS / "inter-normal-400.ttf",
        "mono": FONTS / "jbmono-normal.ttf",
    }[family]
    f = ImageFont.truetype(str(path), max(1, int(round(size * s))))
    try:
        if family == "serif":
            f.set_variation_by_axes([weight or 500, opsz if opsz is not None else 72])
        elif family == "sans":
            f.set_variation_by_axes([weight or 400])
    except Exception:
        pass
    return f


def track(draw, xy, text, f, fill, s, tracking=0.0, anchor="la"):
    """Draw text with letter-spacing; tracking is in design px."""
    x, y = xy[0] * s, xy[1] * s
    if not tracking:
        draw.text((x, y), text, font=f, fill=fill, anchor=anchor)
        return
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill, anchor=anchor)
        x += draw.textlength(ch, font=f) + tracking * s


def dashed(draw, y, s, width=1200, dash=6, gap=6, color=(205, 197, 180)):
    x = 0
    while x < width:
        draw.line([(x * s, y * s), (min(x + dash, width) * s, y * s)], fill=color, width=max(1, int(s)))
        x += dash + gap


def build_cover():
    s = 2.0
    W, H = int(1200 * s), int(750 * s)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_kick = font("mono", 11, s)
    f_head = font("serif", 56, s, weight=500)
    f_deck = font("sans", 16, s)

    track(d, (64, 46), "DESK IN KOREA   /   AI WORKFLOWS   /   DESKINKOREA.COM/PROMPTS", f_kick, MUTED, s, tracking=1.6)
    d.text((64 * s, 72 * s), "Thirty-four prompts,", font=f_head, fill=INK)
    d.text((64 * s, 132 * s), "one copy button.", font=f_head, fill=INK)

    deck = [
        "Fun prompts to paste into your AI: 34 of them, six themes,",
        "and one button that copies the whole thing.",
    ]
    for i, line in enumerate(deck):
        d.text((64 * s, (206 + i * 23) * s), line, font=f_deck, fill=BODY)

    # real screenshot band: filters, section heading and a full row of cards
    shot = Image.open(SHOTS / "en-copy-toast.png").convert("RGB").crop((0, 90, 2880, 1215))
    band_h = int(round(1200 * shot.height / shot.width))
    band = shot.resize((int(1200 * s), int(band_h * s)), Image.LANCZOS)
    top = 246
    d.line([(0, (top - 1) * s), (1200 * s, (top - 1) * s)], fill=RULE, width=max(1, int(s)))
    img.paste(band, (0, int(top * s)))
    d.line([(0, (top + band_h) * s), (1200 * s, (top + band_h) * s)], fill=RULE, width=max(1, int(s)))
    print("band_h", band_h, "ends at", top + band_h)

    out = img.resize((1600, 1000), Image.LANCZOS)
    out.save(IMG / "cover-prompt-drawer.jpg", "JPEG", quality=90, optimize=True, progressive=True)
    print("cover-prompt-drawer.jpg", out.size)


def build_og():
    s = 2.0
    W, H = int(1800 * s), int(944 * s)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_kick = font("mono", 17, s)
    f_head = font("serif", 84, s, weight=500)
    f_deck = font("sans", 25, s)

    track(d, (80, 62), "DESK IN KOREA   /   AI WORKFLOWS", f_kick, MUTED, s, tracking=2.2)
    d.text((80 * s, 90 * s), "Thirty-four prompts, one page.", font=f_head, fill=INK)
    d.text((80 * s, 196 * s), "Fun prompts to paste into your AI, in English and in Korean.", font=f_deck, fill=BODY)
    track(d, (80, 248), "DESKINKOREA.COM/PROMPTS", f_kick, MUTED, s, tracking=2.0)

    shot = Image.open(SHOTS / "en-copy-toast.png").convert("RGB").crop((0, 340, 2880, 1270))
    band_css_h = round(1800 * shot.height / shot.width)
    top_css = 944 - band_css_h
    band = shot.resize((W, int(band_css_h * s)), Image.LANCZOS)
    d.line([(0, top_css * s - 1), (W, top_css * s - 1)], fill=RULE, width=max(1, int(s)))
    img.paste(band, (0, int(top_css * s)))
    print("og band", band_css_h, "top", top_css)

    img.save(IMG / "og-prompt-drawer.png", "PNG", optimize=True)
    img.convert("RGB").save(IMG / "og-prompt-drawer.jpg", "JPEG", quality=90, optimize=True, progressive=True)
    print("og-prompt-drawer.png", img.size)


if __name__ == "__main__":
    build_cover()
    build_og()
