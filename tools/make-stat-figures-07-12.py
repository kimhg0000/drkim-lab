#!/usr/bin/env python3
"""Renders the English figures for statistics posts 7-12 with headless Chromium at 2x.

    python3 tools/make-stat-figures-07-12.py

SUPERSEDED for posts 07-12: the slide-style figures this script draws were
replaced in December 2026 by plain matplotlib charts in
`tools/make-stat-charts-07-12.py`, and the card figures it writes (court
comparison, five moves, three myths, choose-a-test, results tables) are no
longer used by any post. Kept for the 01-06 figures it shares helpers with;
run the charts script instead for anything in 07-12.

Everything is CSS and inline SVG, so a figure can be corrected by editing a
string here and re-running. Writes PNGs into assets/img/ and the HTML into
.render/ (gitignored).
"""
import base64
import math
import pathlib

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "img"
RENDER = ROOT / ".render"

PAPER = "#FAF7F0"
INK = "#17161A"
AMBER = "#E8B511"
AMBER_INK = "#9A7300"
MUTED = "#6F6858"
LINE = "#E1DACA"
DARK = "#16151A"
CREAM = "#FAF7F0"
DARK_MUTED = "#B9B2A3"


def font_face(family, filename, weight="400 700", style="normal"):
    data = base64.b64encode((FONTS / filename).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};"
        f"font-display:block;src:url(data:font/woff2;base64,{data}) format('woff2');}}"
    )


FONT_CSS = "\n".join(
    [
        font_face("Newsreader", "newsreader-normal-400.woff2"),
        font_face("Newsreader", "newsreader-italic-400.woff2", style="italic"),
        font_face("Inter", "inter-normal-400.woff2"),
    ]
)

NOISE = (
    "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'>"
    "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/></filter>"
    "<rect width='160' height='160' filter='url(%23n)' opacity='.4'/></svg>\")"
)

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box;}
html,body{background:#FAF7F0;}
body{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:#17161A;
  overflow:hidden;word-break:normal;overflow-wrap:break-word;}
.frame{position:relative;width:1040px;background:#FAF7F0;overflow:hidden;
  padding:44px 60px 34px;display:flex;flex-direction:column;}
.frame.og{width:1200px;height:630px;padding:48px 68px 40px;}
.frame.og.tall{height:750px;}
.noise{position:absolute;inset:0;pointer-events:none;background-image:NOISEIMG;
  background-size:160px 160px;opacity:.045;mix-blend-mode:multiply;}
.warm{position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(80% 60% at 103% -8%, rgba(232,181,17,.12), rgba(232,181,17,0) 60%);}
.head{position:relative;display:flex;align-items:center;gap:14px;}
.kick{font-size:10.5px;font-weight:600;letter-spacing:.19em;color:#9C9484;text-transform:uppercase;}
.kick b{color:#A67C00;font-weight:700;}
.hr{height:1px;background:#E1DACA;flex:1;}
.serif{font-family:'Newsreader',Georgia,serif;}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
  gap:16px;padding-top:26px;}
.mark{background:#E8B511;color:#17161A;padding:0 4px 2px;border-radius:2px;}
.tnum{font-variant-numeric:tabular-nums;}
""".replace("NOISEIMG", NOISE)


def page(name, body, og=False):
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f"<style>{FONT_CSS}{BASE_CSS}</style></head><body>{body}</body></html>"
    )
    RENDER.mkdir(exist_ok=True)
    path = RENDER / f"{name}.html"
    path.write_text(html, encoding="utf-8")
    return path


def frame(name, kick_l, kick_r, title, deck, body, foot_l, foot_r, og=False):
    html = f"""
<div class="frame{' og' if og else ''}">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>{kick_l}</b></span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">{kick_r}</span>
  </div>
  <div style="position:relative;margin-top:30px;">
    <div class="serif" style="font-size:40px;line-height:1.16;font-weight:600;letter-spacing:-.03em;">{title}</div>
    <div style="font-size:14px;line-height:1.6;color:{MUTED};margin-top:12px;max-width:810px;">{deck}</div>
  </div>
  {body}
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">{foot_l}</span>
    <span class="kick" style="letter-spacing:.1em;">{foot_r}</span>
  </div>
</div>"""
    return page(name, html, og=og)


def foot_default():
    return "DR. KIM'S LAB"


# ------------------------------------------------------------------ helpers
def table(headers, rows, widths=None, align=None, size=12.5, head_size=9.5):
    cols = ""
    if widths:
        cols = f"grid-template-columns:{widths};"
    th = "".join(
        f'<div style="font-size:{head_size}px;font-weight:700;letter-spacing:.13em;'
        f'text-transform:uppercase;color:#9C9484;padding:8px 0 7px;">{h}</div>'
        for h in headers
    )
    body = ""
    for r in rows:
        cells = ""
        for i, c in enumerate(r):
            a = align[i] if align else "left"
            weight = 600 if i == 0 else 400
            color = INK if i == 0 else "#3E3A33"
            cells += (
                f'<div style="font-size:{size}px;line-height:1.45;color:{color};'
                f'font-weight:{weight};text-align:{a};padding:10px 0;">{c}</div>'
            )
        body += (
            f'<div style="display:grid;{cols}gap:16px;border-top:1px solid {LINE};'
            f'align-items:start;">{cells}</div>'
        )
    head = f'<div style="display:grid;{cols}gap:16px;border-bottom:1px solid #CFC6B2;">{th}</div>'
    return f'<div style="position:relative;">{head}{body}</div>'


# ------------------------------------------------------------------ post 7
def fig_07_court():
    rows = [
        ("The defendant walks in presumed innocent", "H₀ walks in presumed true"),
        ("The prosecution carries the burden of proof", "Your data carry the burden"),
        ("Proof beyond reasonable doubt", "p below the alpha you set"),
        ("A guilty verdict", "Reject H₀"),
        ("Not guilty, which is not the same as innocent", "Fail to reject, which is not the same as no difference"),
    ]
    body_rows = ""
    for i, (l, r) in enumerate(rows):
        last = i == len(rows) - 1
        body_rows += f"""
    <div style="display:grid;grid-template-columns:1fr 46px 1fr;gap:0;align-items:center;
      border-top:1px solid {LINE if not last else '#CFC6B2'};padding:1px 0;">
      <div style="font-size:13px;line-height:1.5;color:{'#3E3A33' if not last else MUTED};padding:13px 0;">{l}</div>
      <div style="text-align:center;font-size:12px;color:#B7AE99;">{'' if last else '&#8594;'}</div>
      <div style="font-size:13px;line-height:1.5;color:{'#3E3A33' if not last else MUTED};padding:13px 0;">{r}</div>
    </div>"""

    body = f"""
  <div style="position:relative;margin-top:26px;display:grid;grid-template-columns:1fr 46px 1fr;gap:0;">
    <div style="font-size:9.5px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};padding-bottom:6px;">A CRIMINAL COURT</div>
    <div></div>
    <div style="font-size:9.5px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};padding-bottom:6px;">A HYPOTHESIS TEST</div>
  </div>
  <div style="position:relative;border-top:1px solid #CFC6B2;">{body_rows}
  </div>
  <div style="position:relative;margin-top:24px;background:#FBF0CE;border-left:3px solid {AMBER};padding:14px 20px 15px 18px;">
    <div class="kick" style="font-size:9.5px;letter-spacing:.16em;"><b>THE PART PEOPLE SKIP</b></div>
    <div style="font-size:13.5px;line-height:1.6;color:#2A251A;margin-top:6px;">
      The test never proves the thing you want to prove. It only shows that the baseline cannot survive the data,
      which is a smaller and more honest claim.
    </div>
  </div>"""
    return frame(
        "fig-stat-07-court-and-null",
        "UNTANGLED&nbsp;&nbsp;01",
        "THE LOGIC",
        'The null is a <span class="mark">presumption</span>, not a finding.',
        "A court starts from not guilty. A test starts from no difference. Both need evidence to move, and both move in one direction only.",
        body,
        "ONE RULE: THE BURDEN SITS WITH THE DATA",
        foot_default(),
    )


def fig_07_sequence():
    steps = [
        ("01", "HYPOTHESES", "H₀: no difference.<br>H₁: the difference you want to show."),
        ("02", "DATA", "78 against 74 points,<br>25 students in each group."),
        ("03", "STATISTIC", "t(48) = 2.31.<br>The gap, counted in standard errors."),
        ("04", "p VALUE", "p = .026.<br>H₀ alone produces a gap this big 2.6% of the time."),
        ("05", "DECISION", "p &lt; .05: reject H₀.<br>p ≥ .05: keep it."),
    ]
    cards = []
    for i, (no, name, text) in enumerate(steps):
        dark = i == 4
        bg = DARK if dark else "#FFFFFF"
        fg = CREAM if dark else INK
        bc = DARK_MUTED if dark else MUTED
        accent = AMBER if dark else AMBER_INK
        border = "box-shadow:0 22px 38px -34px rgba(22,21,26,.55);" if dark else f"border:1px solid #E7E0CF;"
        cards.append(f"""
    <div style="flex:1;background:{bg};border-radius:7px;padding:15px 15px 14px;{border}">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.13em;color:{accent};">{no}</span>
      </div>
      <div class="serif" style="font-size:19px;font-weight:600;color:{fg};letter-spacing:-.02em;margin-top:7px;">{name}</div>
      <div style="font-size:11px;line-height:1.55;color:{bc};margin-top:8px;">{text}</div>
    </div>""")
    arrow = '<div style="width:13px;display:flex;align-items:center;justify-content:center;font-size:12px;color:#C2B9A2;">&#8594;</div>'
    row = arrow.join(cards)
    body = f"""
  <div style="position:relative;display:flex;align-items:stretch;gap:0;margin-top:26px;">
    {row}
  </div>
  <div style="position:relative;margin-top:22px;display:flex;gap:12px;">
    <div style="flex:1;border-top:2px solid #17161A;padding-top:10px;">
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;">
        <b>Reject H₀</b> means the data are hard to explain without a difference. It is not proof that your theory is right.
      </div>
    </div>
    <div style="flex:1;border-top:2px solid {AMBER};padding-top:10px;">
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;">
        <b>Fail to reject</b> means the sample was not strong enough to move the baseline. It is never "no difference".
      </div>
    </div>
    <div style="flex:1;border-top:2px solid #CFC6B2;padding-top:10px;">
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;">
        <b>Two-sided</b> if you only claim "different". <b>One-sided</b> if you claim a direction, and then say why.
      </div>
    </div>
  </div>"""
    return frame(
        "fig-stat-07-five-moves",
        "THE SEQUENCE&nbsp;&nbsp;02",
        "FIVE MOVES",
        "Every test runs the <span class=\"mark\">same five moves</span>.",
        "Change the test and the labels change. The order does not. Once you see it here, an ANOVA table is the same picture with more groups.",
        body,
        "WORKED EXAMPLE: 78 vs 74 POINTS, n = 25 EACH",
        foot_default(),
    )


def fig_08_coin():
    from math import comb

    probs = [comb(10, k) / 1024 for k in range(11)]
    peak = max(probs)
    h = 210
    bars = ""
    for k, p in enumerate(probs):
        tail = k >= 9
        bh = max(2, h * p / peak)
        fill = AMBER if tail else "#DDD5C4"
        color = INK if tail else MUTED
        bars += f"""
      <div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
        <div style="font-size:9.5px;font-weight:600;color:{color};padding-bottom:5px;background:{PAPER};
          visibility:{'visible' if tail else 'hidden'};">{p*100:.1f}%</div>
        <div style="width:100%;height:{bh:.1f}px;background:{fill};border-radius:2px 2px 0 0;"></div>
        <div style="font-size:10.5px;color:{'#17161A' if tail else '#9C9484'};font-weight:{700 if tail else 400};padding-top:7px;">{k}</div>
      </div>"""
    body = f"""
  <div style="position:relative;margin-top:26px;padding:22px 0 0;">
    <div style="position:absolute;left:0;right:0;top:{22 + h*0.0:.0f}px;border-top:1px dashed #D8D0BE;"></div>
    <div style="position:absolute;left:0;right:0;top:{22 + h*(1-0.10/peak):.0f}px;border-top:1px dashed #D8D0BE;"></div>
    <div style="position:absolute;left:0;right:0;top:{22 + h*(1-0.20/peak):.0f}px;border-top:1px dashed #D8D0BE;"></div>
    <div style="position:absolute;left:-6px;top:{22 + h*(1-0.20/peak) - 7:.0f}px;font-size:9px;color:#9C9484;">20%</div>
    <div style="position:absolute;left:-6px;top:{22 + h*(1-0.10/peak) - 7:.0f}px;font-size:9px;color:#9C9484;">10%</div>
    <div style="position:absolute;right:0;top:0;width:154px;text-align:center;padding-bottom:6px;
      border-bottom:1px solid {AMBER};">
      <div style="font-size:10px;font-weight:700;letter-spacing:.08em;color:{AMBER_INK};">9 OR MORE HEADS</div>
      <div style="font-size:11px;color:#3E3A33;margin-top:2px;">11 of 1,024 = 1.07%</div>
    </div>
    <div style="display:flex;align-items:flex-end;gap:7px;height:{h+28}px;">{bars}
    </div>
    <div style="display:flex;justify-content:space-between;margin-top:12px;padding-top:10px;border-top:1px solid #CFC6B2;">
      <span style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#9C9484;">Heads in ten flips</span>
      <span style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#9C9484;">Fair coin, p = 0.5 on every flip</span>
    </div>
  </div>
  <div style="position:relative;margin-top:22px;display:flex;gap:12px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:14px 17px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#1F6E4A;">WHAT IT SAYS</div>
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;margin-top:7px;">
        If the coin is fair, a run this extreme is rare. Rare enough to doubt the coin.
      </div>
    </div>
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:14px 17px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#B4533A;">WHAT IT DOES NOT SAY</div>
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;margin-top:7px;">
        The probability that the coin is bent. That needs a prior, and one test does not carry one.
      </div>
    </div>
  </div>"""
    return frame(
        "fig-stat-08-coin-tail",
        "THE COIN&nbsp;&nbsp;01",
        "TAIL PROBABILITY",
        "Nine heads in ten: <span class=\"mark\">11 chances in 1,024</span>.",
        "The p value is the tail a fair coin would produce. Nothing in it says the coin is bent, only that fair is a hard story to keep.",
        body,
        "1024 = EVERY RUN OF TEN FLIPS",
        foot_default(),
    )


def fig_08_myths():
    items = [
        (
            "MYTH 01",
            "p = .03 means there is a 3 percent chance that H₀ is true.",
            "ACTUALLY",
            "H₀ was assumed true to compute p. A number that starts from an assumption cannot price it.",
        ),
        (
            "MYTH 02",
            "There is a 3 percent chance the result was luck.",
            "ACTUALLY",
            "p measures the distance between your data and H₀. It says nothing about what caused the result.",
        ),
        (
            "MYTH 03",
            "A small p means a big, important effect.",
            "ACTUALLY",
            "p shrinks as n grows. At n = 100,000 even a 0.1-point gap returns p &lt; .001.",
        ),
    ]
    rows = ""
    for i, (la, a, lb, b) in enumerate(items):
        rows += f"""
    <div style="display:grid;grid-template-columns:1fr 34px 1.15fr;gap:0;align-items:center;
      border-top:1px solid {LINE};padding:1px 0;">
      <div style="padding:15px 0;">
        <div style="font-size:8.5px;font-weight:700;letter-spacing:.16em;color:#B4533A;">{la}</div>
        <div style="font-size:12.5px;line-height:1.5;color:#B7AE99;margin-top:6px;text-decoration:line-through;
          text-decoration-color:#D8A99B;">{a}</div>
      </div>
      <div style="text-align:center;font-size:13px;color:#C2B9A2;">&#8594;</div>
      <div style="padding:15px 0;">
        <div style="font-size:8.5px;font-weight:700;letter-spacing:.16em;color:#1F6E4A;">{lb}</div>
        <div style="font-size:12.5px;line-height:1.5;color:#2A251A;margin-top:6px;">{b}</div>
      </div>
    </div>"""
    body = f"""
  <div style="position:relative;margin-top:24px;border-top:1px solid #CFC6B2;">{rows}
  </div>
  <div style="position:relative;margin-top:22px;background:{DARK};border-radius:6px;padding:16px 22px 17px;">
    <div class="kick" style="font-size:9px;letter-spacing:.16em;color:{AMBER};">THE SENTENCE THAT IS TRUE</div>
    <div class="serif" style="font-size:17px;line-height:1.5;color:#EAE6DC;margin-top:7px;">
      p = .03 means: if H₀ were true, a result at least this far from it would appear about three times in a hundred.
    </div>
  </div>"""
    return frame(
        "fig-stat-08-three-myths",
        "MISREADINGS&nbsp;&nbsp;02",
        "THREE SENTENCES",
        'Three sentences <span class="mark">p cannot say</span>.',
        "Each one asks the number a question it was never given. The correction is not a detail: it changes what the result means.",
        body,
        "p IS A DISTANCE, NOT A VERDICT",
        foot_default(),
    )


# ------------------------------------------------------------------ chart helpers
def normal_path(mean, sd, x0, x1, w, h, ymax):
    xs = np.linspace(x0, x1, 240)
    ys = (1 / (sd * math.sqrt(2 * math.pi))) * np.exp(-0.5 * ((xs - mean) / sd) ** 2)
    pts = []
    for x, y in zip(xs, ys):
        px = (x - x0) / (x1 - x0) * w
        py = h - (y / ymax) * h
        pts.append(f"{px:.1f},{py:.1f}")
    return "M" + " L".join(pts)


def f_pdf(x, d1, d2):
    num = math.sqrt(((d1 * x) ** d1) * d2 ** d2 / ((d1 * x + d2) ** (d1 + d2)))
    den = x * beta(d1 / 2, d2 / 2)
    return num / den


def beta(a, b):
    return math.gamma(a) * math.gamma(b) / math.gamma(a + b)


def fig_09_signal():
    panels = [
        ("TIGHT DATA, LARGE n", 4.4, "t(48) = 4.02", "p &lt; .001", True),
        ("WIDE DATA, SMALL n", 14.4, "t(48) = 1.23", "p = .225", False),
    ]
    cards = ""
    for label, sd, tline, pline, hit in panels:
        w, h = 380, 150
        ymax = 1 / (sd * math.sqrt(2 * math.pi)) * 1.18
        x0, x1 = 40, 110
        p1 = normal_path(78, sd, x0, x1, w, h, ymax)
        p2 = normal_path(73, sd, x0, x1, w, h, ymax)
        accent = AMBER if hit else "#C9C0AB"
        ink = INK if hit else MUTED
        cards += f"""
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:7px;padding:16px 18px 14px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">{label}</span>
        <span style="font-size:9px;color:#9C9484;">n = 25 + 25</span>
      </div>
      <svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="margin-top:10px;display:block;">
        <path d="{p1}" fill="rgba(232,181,17,{0.20 if hit else 0.10})" stroke="{accent}" stroke-width="1.6"/>
        <path d="{p2}" fill="rgba(23,22,26,{0.06 if hit else 0.05})" stroke="{ink}" stroke-width="1.6"/>
        <line x1="0" y1="{h}" x2="{w}" y2="{h}" stroke="#E1DACA" stroke-width="1"/>
        <text x="{(78-x0)/(x1-x0)*w:.0f}" y="{h-6}" font-family="Inter" font-size="9" fill="#9C9484" text-anchor="middle">78</text>
        <text x="{(73-x0)/(x1-x0)*w:.0f}" y="{h-6}" font-family="Inter" font-size="9" fill="#9C9484" text-anchor="middle">73</text>
      </svg>
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:8px;padding-top:9px;border-top:1px solid #E7E0CF;">
        <span class="mono" style="font-size:12px;color:{ink};">{tline}</span>
        <span style="font-size:11px;color:{MUTED};">{pline}</span>
      </div>
    </div>"""
    body = f"""
  <div style="position:relative;display:flex;gap:10px;margin-top:24px;">{cards}</div>
  <div style="position:relative;margin-top:22px;display:flex;align-items:center;gap:14px;">
    <div style="flex:1;height:1px;background:#CFC6B2;"></div>
    <div style="font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#9C9484;">t = the gap, divided by the noise of that gap</div>
    <div style="flex:1;height:1px;background:#CFC6B2;"></div>
  </div>
  <div style="position:relative;margin-top:18px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;">
    <div><div style="font-size:22px;font-weight:600;color:{INK};">5.0</div>
      <div style="font-size:10.5px;line-height:1.5;color:{MUTED};margin-top:3px;">points between the two means</div></div>
    <div><div style="font-size:22px;font-weight:600;color:{INK};">&#247;</div>
      <div style="font-size:10.5px;line-height:1.5;color:{MUTED};margin-top:3px;">the standard error of that gap, which grows with spread and shrinks with n</div></div>
    <div><div style="font-size:22px;font-weight:600;color:{AMBER_INK};">t</div>
      <div style="font-size:10.5px;line-height:1.5;color:{MUTED};margin-top:3px;">how many standard errors the gap is worth</div></div>
  </div>"""
    return frame(
        "fig-stat-09-signal-noise",
        "SIGNAL&nbsp;&nbsp;01",
        "OVER NOISE",
        "A five-point gap <span class=\"mark\">means nothing</span> on its own.",
        "Divide it by the noise and the same gap becomes decisive in one study and invisible in the next. That division is the whole test.",
        body,
        "TWO CURVES: SAME GAP, DIFFERENT SPREAD",
        foot_default(),
    )


def fig_09_design():
    def row(y, label, color, hollow=False, connect_to=None):
        out = (f'<text x="0" y="{y + 4}" font-family="Inter" font-size="9" fill="#9C9484">{label}</text>')
        for i in range(6):
            cx = 104 + i * 25
            if connect_to is not None:
                out += (f'<line x1="{cx}" y1="{y}" x2="{cx}" y2="{connect_to}" '
                        f'stroke="rgba(255,255,255,.22)" stroke-width="1"/>')
            fill = "none" if hollow else color
            out += (f'<circle cx="{cx}" cy="{y}" r="7.5" fill="{fill}" '
                    f'stroke="{color}" stroke-width="1.4"/>')
        return out

    body = f"""
  <div style="position:relative;display:flex;gap:10px;margin-top:24px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:7px;padding:17px 19px 15px;">
      <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">DIFFERENT PEOPLE</div>
      <div class="serif" style="font-size:21px;font-weight:600;margin-top:7px;">Independent samples</div>
      <svg width="255" height="96" viewBox="0 0 255 96" style="margin-top:14px;display:block;">
        {row(20, "Group A", INK)}
        {row(76, "Group B", "#8A8272")}
      </svg>
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;margin-top:12px;padding-top:11px;border-top:1px solid #E7E0CF;">
        Treatment against control, one department against another. Nobody appears twice.
      </div>
      <div class="mono" style="font-size:11.5px;color:{AMBER_INK};margin-top:9px;">df = n&#8321; + n&#8322; - 2</div>
    </div>
    <div style="flex:1;background:{DARK};border-radius:7px;padding:17px 19px 15px;">
      <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER};">THE SAME PEOPLE TWICE</div>
      <div class="serif" style="font-size:21px;font-weight:600;color:{CREAM};margin-top:7px;">Paired samples</div>
      <svg width="255" height="96" viewBox="0 0 255 96" style="margin-top:14px;display:block;">
        {row(20, "Before", "#EAE6DC")}
        {row(76, "After", "#EAE6DC", hollow=True, connect_to=20)}
      </svg>
      <div style="font-size:11.5px;line-height:1.55;color:#D8D1C2;margin-top:12px;padding-top:11px;border-top:1px solid rgba(255,255,255,.12);">
        Pre and post, matched pairs, twins. Each person is their own comparison, so stable differences drop out of the noise.
      </div>
      <div class="mono" style="font-size:11.5px;color:{AMBER};margin-top:9px;">df = pairs - 1</div>
    </div>
  </div>
  <div style="position:relative;margin-top:20px;display:flex;gap:10px;">
    <div style="flex:1;border-top:2px solid #17161A;padding-top:9px;font-size:11.5px;line-height:1.55;color:#3E3A33;">
      <b>Run a paired design as independent</b> and the pairing is thrown away. Noise goes up, t comes down, and a real effect disappears.
    </div>
    <div style="flex:1;border-top:2px solid #CFC6B2;padding-top:9px;font-size:11.5px;line-height:1.55;color:#3E3A33;">
      <b>Run independent groups as paired</b> is not possible, and the software will make you feel it before it runs.
    </div>
  </div>"""
    return frame(
        "fig-stat-09-independent-paired",
        "DESIGN&nbsp;&nbsp;02",
        "WHO IS COMPARED",
        "The same word, <span class=\"mark\">two designs</span>.",
        "Independent samples compare strangers. Paired samples compare a person with themselves, and that changes both the noise and the degrees of freedom.",
        body,
        "CHOOSE BY HOW THE DATA WERE MADE, NOT BY THE SOFTWARE MENU",
        foot_default(),
    )


def fig_10_fwer():
    data = [("1", 5.0, False), ("2", 9.8, False), ("3", 14.3, True), ("4", 18.5, False),
            ("5", 22.6, False), ("6", 26.5, True), ("10", 40.1, False)]
    h = 200
    bars = ""
    for label, v, hit in data:
        bh = h * v / 40.1
        fill = AMBER if hit else "#DDD5C4"
        bars += f"""
      <div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
        <div style="position:relative;z-index:2;font-size:11px;font-weight:600;color:{INK if hit else MUTED};
          padding-bottom:5px;background:{PAPER};margin-bottom:{16 if v == 5.0 else 0}px;">{v:.1f}%</div>
        <div style="width:78%;height:{bh:.1f}px;background:{fill};border-radius:2px 2px 0 0;"></div>
        <div style="font-size:10.5px;color:{'#17161A' if hit else '#9C9484'};font-weight:{700 if hit else 400};padding-top:7px;">{label}</div>
      </div>"""
    body = f"""
  <div style="position:relative;margin-top:28px;">
    <div style="position:absolute;left:0;right:0;top:{h*(1-5.0/40.1):.0f}px;border-top:1px dashed #B4533A;"></div>
    <div style="display:flex;align-items:flex-end;gap:9px;height:{h+30}px;">{bars}
    </div>
    <div style="display:flex;justify-content:space-between;margin-top:12px;padding-top:10px;border-top:1px solid #CFC6B2;">
      <span style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#9C9484;">Separate t tests run on the same study</span>
      <span style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#9C9484;">Chance that at least one is falsely significant</span>
    </div>
    <div style="display:flex;align-items:center;gap:9px;margin-top:14px;">
      <span style="width:30px;border-top:1px dashed #B4533A;"></span>
      <span style="font-size:10.5px;color:#B4533A;">the 5 percent each single test promises, and the set does not keep</span>
    </div>
  </div>
  <div style="position:relative;margin-top:22px;display:flex;gap:12px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:14px 17px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:{AMBER_INK};">THREE GROUPS, THREE TESTS</div>
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;margin-top:7px;">1 - 0.95³ = 14.3%. One in seven studies would report a difference that was never there.</div>
    </div>
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:14px 17px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#1F6E4A;">ONE TEST, THREE GROUPS</div>
      <div style="font-size:11.5px;line-height:1.55;color:#3E3A33;margin-top:7px;">H₀: all three means are equal. One test, one 5 percent, whichever way the groups multiply.</div>
    </div>
  </div>"""
    return frame(
        "fig-stat-10-family-wise-error",
        "ERROR&nbsp;&nbsp;01",
        "THE SET, NOT THE TEST",
        "Five percent, <span class=\"mark\">three times over</span>.",
        "Each test keeps its own 5 percent promise. Nobody keeps the set. Three comparisons leave a 14.3 percent chance that at least one of them lied.",
        body,
        "1 - .95 TO THE POWER OF THE NUMBER OF TESTS",
        foot_default(),
    )


def fig_10_ratio():
    groups = [("Lecture", 70.9), ("Cooperative", 74.6), ("Self-regulated", 77.1)]
    lo, hi = 58, 88
    h = 190
    cols = ""
    for name, m in groups:
        y = h * (1 - (m - lo) / (hi - lo))
        sd = 7.37
        top = h * (1 - (m + sd - lo) / (hi - lo))
        bot = h * (1 - (m - sd - lo) / (hi - lo))
        cols += f"""
      <div style="flex:1;position:relative;height:{h}px;">
        <div style="position:absolute;left:26%;right:26%;top:{top:.0f}px;height:{bot-top:.0f}px;
          background:rgba(232,181,17,.16);border-radius:3px;"></div>
        <div style="position:absolute;left:14%;right:14%;top:{y:.0f}px;height:2px;background:{INK};"></div>
        <div style="position:absolute;left:50%;top:{y-4:.0f}px;width:8px;height:8px;margin-left:-4px;
          border-radius:50%;background:{INK};"></div>
        <div style="position:absolute;left:0;right:0;bottom:-22px;text-align:center;font-size:10px;color:{MUTED};">{name}</div>
      </div>"""
    grand_y = h * (1 - (74.2 - lo) / (hi - lo))
    # F distribution, df 2, 87
    w, fh = 330, 190
    xs = np.linspace(0.0005, 8, 260)
    ys = np.array([f_pdf(x, 2, 87) for x in xs])
    ymax = ys.max() * 1.18
    def px(x):
        return x / 8 * w
    def py(y):
        return fh - y / ymax * fh
    pts = "M" + " L".join(f"{px(x):.1f},{py(y):.1f}" for x, y in zip(xs, ys))
    crit_x = px(3.10)
    obs_x = px(5.38)
    tail = " L".join(f"{px(x):.1f},{py(y):.1f}" for x, y in zip(xs[xs >= 5.38], ys[xs >= 5.38]))
    fill_tail = f"M{obs_x:.1f},{fh} L{tail} L{w},{fh} Z"
    body = f"""
  <div style="position:relative;display:flex;gap:26px;margin-top:24px;">
    <div style="width:470px;">
      <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">BETWEEN, MEASURED AGAINST WITHIN</div>
      <div style="position:relative;height:{h+26}px;margin-top:12px;">
        <div style="position:absolute;left:0;right:0;top:{grand_y:.0f}px;border-top:1px dashed #9C9484;"></div>
        <div style="display:flex;gap:6px;height:{h}px;">{cols}</div>
      </div>
      <div style="margin-top:24px;font-size:10.5px;line-height:1.55;color:{MUTED};">
        Between: how far each group mean sits from the grand mean of 74.2, the dashed line. Within: the shaded band, one SD inside each group.
      </div>
    </div>
    <div style="flex:1;">
      <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">THEN THE TAIL</div>
      <svg width="{w}" height="{fh+26}" viewBox="0 0 {w} {fh+26}" style="margin-top:12px;display:block;">
        <path d="{fill_tail}" fill="rgba(232,181,17,.28)"/>
        <path d="{pts}" fill="none" stroke="{INK}" stroke-width="1.6"/>
        <line x1="0" y1="{fh}" x2="{w}" y2="{fh}" stroke="#CFC6B2" stroke-width="1"/>
        <text x="2" y="{fh+16}" font-family="Inter" font-size="9" fill="#9C9484">0</text>
        <text x="{w}" y="{fh+16}" font-family="Inter" font-size="9" fill="#9C9484" text-anchor="end">8</text>
        <line x1="{crit_x:.1f}" y1="12" x2="{crit_x:.1f}" y2="{fh}" stroke="#9C9484" stroke-width="1" stroke-dasharray="3 3"/>
        <text x="{crit_x-6:.0f}" y="10" font-family="Inter" font-size="9" fill="#9C9484" text-anchor="end">3.10</text>
        <text x="{obs_x+4:.0f}" y="{fh-8}" font-family="Inter" font-size="9" fill="{AMBER_INK}">5.38</text>
        <text x="{w-4}" y="{fh-30}" font-family="Inter" font-size="9" fill="{MUTED}" text-anchor="end">p = .006</text>
      </svg>
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:4px;padding-top:10px;border-top:1px solid #E7E0CF;">
        <span class="mono" style="font-size:12px;">F = 291.90 / 54.31</span>
        <span style="font-size:11px;color:{MUTED};">F(2, 87) = 5.38</span>
      </div>
    </div>
  </div>"""
    return frame(
        "fig-stat-10-f-ratio",
        "THE RATIO&nbsp;&nbsp;02",
        "F AND ITS TAIL",
        "Two spreads, <span class=\"mark\">one ratio</span>.",
        "Between-group spread over within-group spread. 291.90 / 54.31 = 5.38, and a number that large has almost no room left in the F distribution.",
        body,
        "WORKED EXAMPLE: 30 STUDENTS PER GROUP, n = 90",
        foot_default(),
    )


def fig_11_flow():
    cards = [
        ("2 GROUPS", "Independent t test", "d, 95% CI", "Different people, one measurement each.", True),
        ("2 MEASUREMENTS", "Paired t test", "d<sub>z</sub>", "The same people before and after.", True),
        ("3+ GROUPS", "One-way ANOVA", "η², then post hoc", "One F for the set, then Tukey or Games-Howell.", False),
        ("3+ MEASUREMENTS", "Repeated-measures ANOVA", "partial η<sub>p</sub>²", "Same people at three or more time points.", False),
    ]
    grid = ""
    for kick, name, stat, desc, left in cards:
        accent = AMBER_INK if left else "#1F6E4A"
        grid += f"""
    <div style="background:#FFFFFF;border:1px solid #E7E0CF;border-radius:7px;padding:15px 17px 14px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.13em;color:{accent};">{kick}</span>
        <span class="mono" style="font-size:11px;color:#9C9484;">{stat}</span>
      </div>
      <div class="serif" style="font-size:18px;font-weight:600;letter-spacing:-.01em;margin-top:6px;">{name}</div>
      <div style="font-size:11px;line-height:1.5;color:{MUTED};margin-top:6px;">{desc}</div>
    </div>"""
    body = f"""
  <div style="position:relative;margin-top:24px;display:grid;grid-template-columns:1fr 1fr;gap:10px;">
    <div style="grid-column:1 / span 2;display:flex;gap:10px;">
      <div style="flex:1;background:#FBF0CE;border-left:3px solid {AMBER};padding:11px 15px;">
        <span style="font-size:10.5px;font-weight:700;letter-spacing:.12em;color:{AMBER_INK};">STEP 1</span>
        <span style="font-size:12px;color:#2A251A;margin-left:8px;">How many groups, and is the same person in more than one of them?</span>
      </div>
      <div style="flex:1;background:#EEEDE6;border-left:3px solid #8A8272;padding:11px 15px;">
        <span style="font-size:10.5px;font-weight:700;letter-spacing:.12em;color:#5C574C;">STEP 2</span>
        <span style="font-size:12px;color:#2A251A;margin-left:8px;">Is there something to hold constant, such as a pretest score?</span>
      </div>
    </div>
    {grid}
    <div style="grid-column:1 / span 2;background:{DARK};border-radius:7px;padding:14px 18px;display:flex;align-items:center;gap:16px;">
      <div style="flex:1;">
        <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER};">ANY ANSWER TO STEP 2 GOES HERE</div>
        <div class="serif" style="font-size:18px;color:{CREAM};margin-top:5px;">ANCOVA: the group comparison with the covariate taken out first</div>
      </div>
      <div class="mono" style="font-size:11.5px;color:{DARK_MUTED};">η<sub>p</sub>², adjusted means</div>
    </div>
  </div>"""
    return frame(
        "fig-stat-11-choose-a-test",
        "CHOOSING&nbsp;&nbsp;01",
        "A SHORT FLOW",
        "Count the groups <span class=\"mark\">first</span>.",
        "Then ask whether the same people were measured twice, and what has to be held constant. Three answers and the method is decided.",
        body,
        "EFFECT SIZE IN THE CORNER OF EACH CARD",
        foot_default(),
    )


def fig_11_identity():
    body = f"""
  <div style="position:relative;display:flex;align-items:stretch;gap:0;margin-top:26px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:7px;padding:18px 20px 16px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">INDEPENDENT t TEST</span>
        <span style="font-size:9px;color:#9C9484;">n = 32 + 32</span>
      </div>
      <div class="serif" style="font-size:19px;font-weight:600;margin-top:7px;">t(62) = 2.50</div>
      <div style="display:grid;grid-template-columns:1fr auto;gap:6px 14px;margin-top:12px;padding-top:11px;border-top:1px solid #E7E0CF;">
        <span style="font-size:11.5px;color:{MUTED};">p</span><span class="mono" style="font-size:12px;">.015</span>
        <span style="font-size:11.5px;color:{MUTED};">95% CI of the gap</span><span class="mono" style="font-size:12px;">[0.40, 3.60]</span>
        <span style="font-size:11.5px;color:{MUTED};">effect size</span><span class="mono" style="font-size:12px;">d = 0.63</span>
      </div>
    </div>
    <div style="width:118px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:4px;">
      <div style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#9C9484;">square it</div>
      <div style="font-size:20px;color:{AMBER};">&#8594;</div>
      <div class="mono" style="font-size:11px;color:{AMBER_INK};">2.50² = 6.25</div>
    </div>
    <div style="flex:1;background:{DARK};border-radius:7px;padding:18px 20px 16px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER};">ONE-WAY ANOVA</span>
        <span style="font-size:9px;color:{DARK_MUTED};">same 64 students</span>
      </div>
      <div class="serif" style="font-size:19px;font-weight:600;color:{CREAM};margin-top:7px;">F(1, 62) = 6.25</div>
      <div style="display:grid;grid-template-columns:1fr auto;gap:6px 14px;margin-top:12px;padding-top:11px;border-top:1px solid rgba(255,255,255,.12);">
        <span style="font-size:11.5px;color:{DARK_MUTED};">p</span><span class="mono" style="font-size:12px;color:#EAE6DC;">.015</span>
        <span style="font-size:11.5px;color:{DARK_MUTED};">η²</span><span class="mono" style="font-size:12px;color:#EAE6DC;">.092</span>
        <span style="font-size:11.5px;color:{DARK_MUTED};">η² from d</span><span class="mono" style="font-size:12px;color:#EAE6DC;">6.25 / 68.25</span>
      </div>
    </div>
  </div>
  <div style="position:relative;margin-top:22px;display:flex;gap:12px;">
    <div style="flex:1;border-top:2px solid #17161A;padding-top:9px;font-size:11.5px;line-height:1.55;color:#3E3A33;">
      <b>The p value is identical to three decimals</b>, so the tests have the same power. ANOVA is not a stronger test here, it is the same test wearing a different name.
    </div>
    <div style="flex:1;border-top:2px solid {AMBER};padding-top:9px;font-size:11.5px;line-height:1.55;color:#3E3A33;">
      <b>d and η² are the same distance</b> in different units: η² = t² / (t² + df). Pick one and use it throughout the paper.
    </div>
  </div>"""
    return frame(
        "fig-stat-11-f-equals-t2",
        "IDENTITY&nbsp;&nbsp;02",
        "F = t²",
        "Same data, two names, <span class=\"mark\">one p value</span>.",
        "Two groups through ANOVA give you t squared. The freedom to choose the label is not the freedom to get a different answer.",
        body,
        "SAME 64 STUDENTS, SAME QUIZ, SAME RESULT",
        foot_default(),
    )


# ------------------------------------------------------------------ post 12
def regression_points(n=40, seed=7, r=0.6351, b=2.4014, a=34.806):
    """A 40-point data set whose OLS fit reproduces the article's numbers,
    including the student at 12 hours who scored 86.9 (residual +23.3)."""
    base = [3, 4, 5, 5, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 10, 10,
            11, 11, 11, 12, 12, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 18, 18, 19, 20]
    # force the mean to 10.3 (sum 412)
    x = np.array(base, dtype=float)
    x = x + (10.3 - x.mean())
    x = np.round(x, 2)
    i12 = 23
    x[i12] = 12.0
    # re-balance so that the mean is still 10.3
    x[0] += 10.3 - x.mean()
    xc = x - x.mean()
    ss_x = (xc ** 2).sum()
    ss_e_target = b ** 2 * ss_x * (1 - r ** 2) / r ** 2
    w = 86.9 - (a + b * 12.0)          # the fixed residual
    idx = [i for i in range(n) if i != i12]

    rng = np.random.default_rng(seed)
    A = np.vstack([np.ones(len(idx)), xc[idx]])
    targ = np.array([-w, -w * xc[i12]])
    p0 = A.T @ np.linalg.solve(A @ A.T, targ)
    g = rng.normal(size=len(idx))
    # project out the row space of A
    Q, _ = np.linalg.qr(A.T)
    g = g - Q @ (Q.T @ g)
    g = g / np.linalg.norm(g)
    rem = ss_e_target - (p0 @ p0) - w ** 2
    s = math.sqrt(max(rem, 0.0))
    e = np.empty(n)
    e[i12] = w
    e[idx] = p0 + s * g
    y = a + b * x + e
    return x, y


def fig_12_scatter():
    x, y = regression_points()
    # check the fit
    b, a = np.polyfit(x, y, 1)
    r = np.corrcoef(x, y)[0, 1]
    print(f"  scatter fit: a={a:.3f} b={b:.3f} r={r:.4f} R2={r**2:.4f} "
          f"xbar={x.mean():.2f} ybar={y.mean():.2f} y range={y.min():.1f}-{y.max():.1f}")

    W, H = 700, 320
    X0, X1 = 1, 21.5
    Y0, Y1 = 18, 104

    def px(v):
        return (v - X0) / (X1 - X0) * W

    def py(v):
        return H - (v - Y0) / (Y1 - Y0) * H

    grid = ""
    for gx in range(5, 21, 5):
        grid += f'<line x1="{px(gx):.1f}" y1="0" x2="{px(gx):.1f}" y2="{H}" stroke="#EAE3D2" stroke-width="1"/>'
    for gy in range(20, 101, 20):
        grid += f'<line x1="0" y1="{py(gy):.1f}" x2="{W}" y2="{py(gy):.1f}" stroke="#EAE3D2" stroke-width="1"/>'
    for gy in range(20, 101, 20):
        grid += (f'<text x="5" y="{py(gy)-5:.1f}" font-family="Inter" font-size="9" '
                 f'fill="#9C9484">{gy}</text>')
    for gx in range(5, 21, 5):
        grid += (f'<text x="{px(gx):.1f}" y="{H+14:.1f}" font-family="Inter" font-size="9" '
                 f'fill="#9C9484" text-anchor="middle">{gx}</text>')
    dots = "".join(
        f'<circle cx="{px(xi):.1f}" cy="{py(yi):.1f}" r="3.4" fill="#2A251A" opacity=".72"/>'
        for xi, yi in zip(x, y)
    )
    # the fitted line, drawn across the observed range
    lx0, lx1 = 3, 20
    dot12 = [i for i in range(len(x)) if abs(x[i] - 12) < 0.01][0]
    yhat12 = a + b * 12
    body = f"""
  <div style="position:relative;margin-top:20px;">
    <div style="display:flex;gap:20px;">
      <svg width="{W}" height="{H+30}" viewBox="0 0 {W} {H+30}" style="display:block;flex:0 0 auto;">
        {grid}
        <line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="#CFC6B2" stroke-width="1"/>
        {dots}
        <line x1="{px(lx0):.1f}" y1="{py(a+b*lx0):.1f}" x2="{px(lx1):.1f}" y2="{py(a+b*lx1):.1f}"
          stroke="{AMBER}" stroke-width="2.6"/>
        <line x1="{px(12):.1f}" y1="{py(86.9):.1f}" x2="{px(12):.1f}" y2="{py(yhat12):.1f}"
          stroke="#B4533A" stroke-width="1.3" stroke-dasharray="3 3"/>
        <circle cx="{px(12):.1f}" cy="{py(86.9):.1f}" r="6.2" fill="none" stroke="#B4533A" stroke-width="1.6"/>
        <text x="{px(12)+11:.1f}" y="{py(86.9)-4:.1f}" font-family="Inter" font-size="10" fill="#B4533A" stroke="{PAPER}" stroke-width="3" paint-order="stroke">12 h, 86.9</text>
        <text x="{px(12)+10:.1f}" y="{py(yhat12)+22:.1f}" font-family="Inter" font-size="10" fill="#B4533A" stroke="{PAPER}" stroke-width="3" paint-order="stroke">predicted 63.6</text>
        <text x="{W}" y="{H+26}" font-family="Inter" font-size="10" fill="#9C9484" text-anchor="end">self-study hours per week</text>
        <text x="0" y="{H+26}" font-family="Inter" font-size="10" fill="#9C9484">achievement, out of 100</text>
      </svg>
      <div style="flex:1;padding-top:4px;">
        <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">READ IN TWO WAYS</div>
        <div style="font-size:11px;line-height:1.55;color:{MUTED};margin-top:8px;">
          <b style="color:{INK};">r = .64</b> says the two move together, with no units attached.
        </div>
        <div style="font-size:11px;line-height:1.55;color:{MUTED};margin-top:10px;padding-top:9px;border-top:1px solid #E7E0CF;">
          <b style="color:{INK};">b = 2.40</b> says one more hour is 2.40 more points. That sentence can go in a paper.
        </div>
        <div style="font-size:11px;line-height:1.55;color:{MUTED};margin-top:10px;padding-top:9px;border-top:1px solid #E7E0CF;">
          The dashed line is the residual of one student who studied 12 hours: 23.3 points above where the model put them.
        </div>
      </div>
    </div>
  </div>"""
    return frame(
        "fig-stat-12-scatter-and-line",
        "THE LINE&nbsp;&nbsp;01",
        "40 STUDENTS",
        "One hour, <span class=\"mark\">2.40 points</span>.",
        "The slope is the sentence you will write. The scatter decides whether you are allowed to write it: a curve or one outlier bends the line.",
        body,
        "n = 40, R² = .40, 95% CI OF b [1.44, 3.36]",
        foot_default(),
    )


def fig_12_table():
    rows = [
        ("(Constant)", "34.81 (5.26)", "", "6.62", "&lt; .001"),
        ("Self-study hours", "2.40 (0.47)", ".64", "5.07", "&lt; .001"),
    ]
    trs = ""
    for name, bse, beta, t, p in rows:
        strong = name != "(Constant)"
        color = INK if strong else MUTED
        weight = 600 if strong else 400
        trs += f"""
      <div style="display:grid;grid-template-columns:1.5fr .95fr .55fr .6fr .7fr;gap:10px;align-items:center;
        border-top:1px solid {LINE};padding:11px 0;">
        <div style="font-size:12.5px;font-weight:{weight};color:{color};">{name}</div>
        <div class="mono" style="font-size:12px;color:{color};text-align:right;">{bse}</div>
        <div class="mono" style="font-size:12px;color:{color};text-align:right;">{beta or '&#183;'}</div>
        <div class="mono" style="font-size:12px;color:{color};text-align:right;">{t}</div>
        <div class="mono" style="font-size:12px;color:{color};text-align:right;">{p}</div>
      </div>"""
    notes = [
        ("1", "R² = .40", "The model explains 40% of the spread in scores. That is a description, not a grade."),
        ("2", "F(1, 38) = 25.69", "The line beats the group mean. With one predictor, F is the slope's t squared."),
        ("3", "B = 2.40, β = .64", "Points per hour, and the same slope in standard-deviation units."),
        ("4", "t(38) = 5.07, p < .001", "The slope is not zero; the 95% CI [1.44, 3.36] agrees."),
    ]
    cards = ""
    for no, head, text in notes:
        cards += f"""
      <div style="display:grid;grid-template-columns:20px 1fr;gap:8px;padding:10px 0;border-top:1px solid #E7E0CF;">
        <div style="font-size:9.5px;font-weight:700;color:{AMBER_INK};padding-top:3px;">{no}</div>
        <div>
          <div class="mono" style="font-size:11.5px;color:{INK};">{head}</div>
          <div style="font-size:10.5px;line-height:1.5;color:{MUTED};margin-top:3px;">{text}</div>
        </div>
      </div>"""
    body = f"""
  <div style="position:relative;display:flex;gap:26px;margin-top:24px;">
    <div style="flex:1.35;">
      <div style="display:grid;grid-template-columns:1.5fr .95fr .55fr .6fr .7fr;gap:10px;
        border-bottom:1px solid #CFC6B2;padding-bottom:8px;">
        <div style="font-size:9px;font-weight:700;letter-spacing:.12em;color:#9C9484;">PREDICTOR</div>
        <div style="font-size:9px;font-weight:700;letter-spacing:.12em;color:#9C9484;text-align:right;">B (SE)</div>
        <div style="font-size:9px;font-weight:700;letter-spacing:.12em;color:#9C9484;text-align:right;">β</div>
        <div style="font-size:9px;font-weight:700;letter-spacing:.12em;color:#9C9484;text-align:right;">t</div>
        <div style="font-size:9px;font-weight:700;letter-spacing:.12em;color:#9C9484;text-align:right;">p</div>
      </div>
      {trs}
      <div style="font-size:10px;line-height:1.5;color:{MUTED};margin-top:9px;padding-top:9px;border-top:1px solid {LINE};">
        Note. Dependent variable: achievement out of 100, n = 40. R² = .40, F(1, 38) = 25.69, p &lt; .001.
      </div>
      <div class="mono" style="font-size:11.5px;color:{INK};margin-top:14px;padding:10px 12px;background:#FBF0CE;border-left:3px solid {AMBER};">
        Y = 34.8 + 2.40X + e
      </div>
      <div style="margin-top:16px;padding-top:13px;border-top:1px solid {LINE};">
        <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">THE SAME NUMBERS AS A SENTENCE</div>
        <div class="serif" style="font-size:13px;line-height:1.65;color:#2A251A;margin-top:7px;">
          Self-study hours significantly predicted achievement,
          <i>B</i> = 2.40, <i>SE</i> = 0.47, β = .64, <i>t</i>(38) = 5.07, <i>p</i> &lt; .001,
          95% CI [1.44, 3.36].
        </div>
      </div>
    </div>
    <div style="flex:1;">
      <div style="font-size:9px;font-weight:700;letter-spacing:.14em;color:{AMBER_INK};">FOUR PLACES TO LOOK</div>
      {cards}
    </div>
  </div>"""
    return frame(
        "fig-stat-12-table-four-places",
        "THE TABLE&nbsp;&nbsp;02",
        "FOUR NUMBERS",
        "A regression table has <span class=\"mark\">four numbers</span> that matter.",
        "R² and F describe the model. B and β describe the slope. t and p say whether the slope is zero. Everything else is output.",
        body,
        "APA STYLE: STATISTICS IN ITALICS, NO LEADING ZERO ON p",
        foot_default(),
    )


# ------------------------------------------------------------------ cards
def card(name, part, date_label, title_lines, deck, panel_title, rows, facts, tall=False):
    title_html = ""
    for i, t in enumerate(title_lines):
        style = "font-size:54px;line-height:1.1;font-weight:600;letter-spacing:-.035em;"
        if i:
            style += "color:#5C574C;font-weight:400;"
        title_html += f'<div class="serif" style="{style}">{t}</div>'
    row_html = "".join(
        f'<div style="display:flex;gap:11px;padding:10px 0;border-top:1px solid rgba(255,255,255,.1);">'
        f'<span style="font-size:9.5px;font-weight:700;letter-spacing:.1em;color:#C09A22;padding-top:3px;">{n}</span>'
        f'<span style="font-size:12px;line-height:1.45;color:#EAE6DC;">{t}</span></div>'
        for n, t in rows
    )
    fact_html = "".join(
        f'<div style="flex:1;padding:14px 24px 0 0;">'
        f'<span style="font-size:9px;font-weight:700;letter-spacing:.18em;color:#C09A22;">FACT {i+1:02d}</span>'
        f'<div class="serif" style="font-size:19px;line-height:1.35;color:#17161A;margin-top:5px;">{f}</div></div>'
        for i, f in enumerate(facts)
    )
    progress = "".join(
        f'<span style="flex:1;height:3px;background:{AMBER if i == int(part) else "#DDD5C4"};"></span>'
        for i in range(1, 13)
    )
    body = f"""
<div class="frame og{' tall' if tall else ''}">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>STATISTICS</b>&nbsp;&nbsp;&#183;&nbsp;&nbsp;PART {part}&nbsp;&nbsp;&#183;&nbsp;&nbsp;{date_label}</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">DR. KIM'S LAB</span>
  </div>
  <div style="position:relative;display:flex;justify-content:space-between;align-items:center;gap:44px;margin-top:{40 if tall else 30}px;flex:1;">
    <div style="width:610px;display:flex;flex-direction:column;justify-content:center;">
      {title_html}
      <div style="width:44px;height:3px;background:#E8B511;margin:22px 0 16px;"></div>
      <div class="serif" style="font-style:italic;font-size:18px;line-height:1.5;color:#3E3A33;">{deck}</div>
      <div style="margin-top:44px;padding-bottom:6px;">
        <div style="display:flex;gap:6px;">{progress}</div>
      </div>
    </div>
    <div style="width:400px;background:#16151A;border-radius:8px;padding:20px 22px 16px;
      box-shadow:0 26px 44px -38px rgba(22,21,26,.6);">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:14px;font-weight:600;color:#FAF7F0;">{panel_title}</span>
        <span style="font-size:9px;font-weight:700;letter-spacing:.14em;color:#E8B511;">PART {part}</span>
      </div>
      <div style="margin-top:10px;">{row_html}</div>
    </div>
  </div>
  <div style="position:relative;margin-top:auto;">
    <div style="display:flex;border-top:1px solid #E1DACA;">{fact_html}</div>
    <div class="foot" style="padding-top:16px;">
      <span class="kick" style="letter-spacing:.14em;">SOCIAL-SCIENCE STATISTICS &#183; PART {part} OF 12</span>
      <span class="kick" style="letter-spacing:.1em;">DRKIM-LAB</span>
    </div>
  </div>
</div>"""
    return page(name, body, og=True)


CARDS = {
    "07": dict(
        date_label="7 DEC 2026",
        title_lines=["Hypothesis testing", "and the null it starts from"],
        deck="A court assumes innocence. A test assumes no difference. The burden sits on the data, and the verdict is never a proof.",
        panel_title="THE FIVE MOVES",
        rows=[
            ("01", "Two hypotheses, one of them the baseline"),
            ("02", "Data from two groups of 25"),
            ("03", "A test statistic: the gap in standard errors"),
            ("04", "A p value under the baseline"),
            ("05", "A decision, and what it does not prove"),
        ],
        facts=["α, β, and power", "Reject is not prove", "APA line included"],
    ),
    "08": dict(
        date_label="8 DEC 2026",
        title_lines=["p values", "what .05 really means"],
        deck="Eleven chances in 1,024. A convention borrowed from Fisher. And three sentences the number cannot say.",
        panel_title="THREE MYTHS",
        rows=[
            ("01", "p = .03 is not the chance that H₀ is true"),
            ("02", "p is not the chance the result was luck"),
            ("03", "A small p is not a large effect"),
            ("04", ".05 is a convention, not a law"),
        ],
        facts=["11 / 1,024 = 1.07%", "Fisher, 1920s", "Never p = .000"],
    ),
    "09": dict(
        date_label="9 DEC 2026",
        title_lines=["t tests", "two means, one ratio"],
        deck="The same five-point gap is decisive in one study and invisible in the next. The difference is the noise.",
        panel_title="FOUR CHECKS",
        rows=[
            ("01", "Independent or paired: who is compared"),
            ("02", "Levene, then Welch when variances differ"),
            ("03", "Sample size and the shape of the data"),
            ("04", "An effect size with an interval"),
        ],
        facts=["t = gap / SE", "df = n₁ + n₂ - 2", "d = 0.69 worked out"],
    ),
    "10": dict(
        date_label="10 DEC 2026",
        title_lines=["ANOVA", "three groups, one test"],
        deck="Three t tests leave a 14.3 percent chance that one of them lied. One F keeps the promise at 5 percent.",
        panel_title="THE POST HOCS",
        rows=[
            ("01", "Tukey HSD, the default when variances match"),
            ("02", "Scheffé for complex contrasts"),
            ("03", "Bonferroni when the pairs are few"),
            ("04", "Games-Howell when they do not match"),
            ("05", "Dunnett against a single control"),
        ],
        facts=["F(2, 87) = 5.38", "η² = .11", "Pair CI [2.42, 9.98]"],
    ),
    "11": dict(
        date_label="11 DEC 2026",
        title_lines=["t test or ANOVA", "the same test twice"],
        deck="Two groups through ANOVA is a t test squared. The p value does not move, and neither does the power.",
        panel_title="DECIDE IN ORDER",
        rows=[
            ("01", "Two groups, different people: independent t"),
            ("02", "Same people twice: paired t"),
            ("03", "Three or more groups: one F"),
            ("04", "A pretest to hold constant: ANCOVA"),
        ],
        facts=["2.50² = 6.25", "p = .015 either way", "Post hoc only after F"],
    ),
    "12": dict(
        date_label="12 DEC 2026",
        title_lines=["Simple regression", "one hour, 2.40 points"],
        deck="Correlation says the two move together. A slope says how far, in points, and that is the sentence a paper can use.",
        panel_title="FOUR NUMBERS",
        rows=[
            ("01", "R²: how much spread the line explains"),
            ("02", "F: whether the line beats the mean"),
            ("03", "B and β: the slope in two units"),
            ("04", "t and p, with the 95% interval"),
        ],
        facts=["R² = .40", "b = 2.40 [1.44, 3.36]", "n = 40 students"],
    ),
}


def density_figure(name):
    return name


JOBS = {
    "fig-stat-07-court-and-null": fig_07_court,
    "fig-stat-07-five-moves": fig_07_sequence,
    "fig-stat-08-coin-tail": fig_08_coin,
    "fig-stat-08-three-myths": fig_08_myths,
    "fig-stat-09-signal-noise": fig_09_signal,
    "fig-stat-09-independent-paired": fig_09_design,
    "fig-stat-10-family-wise-error": fig_10_fwer,
    "fig-stat-10-f-ratio": fig_10_ratio,
    "fig-stat-11-choose-a-test": fig_11_flow,
    "fig-stat-11-f-equals-t2": fig_11_identity,
    "fig-stat-12-scatter-and-line": fig_12_scatter,
    "fig-stat-12-table-four-places": fig_12_table,
    "og-stat-07": lambda p="07", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-07": lambda p="07", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "og-stat-08": lambda p="08", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-08": lambda p="08", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "og-stat-09": lambda p="09", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-09": lambda p="09", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "og-stat-10": lambda p="10", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-10": lambda p="10", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "og-stat-11": lambda p="11", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-11": lambda p="11", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "og-stat-12": lambda p="12", t=False: card(f"og-stat-{p}", p, **{**CARDS[p]}, tall=t),
    "cover-stat-12": lambda p="12", t=True: card(f"cover-stat-{p}", p, **{**CARDS[p]}, tall=t),
}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, factory in JOBS.items():
            path = factory()
            page_obj = browser.new_page(
                viewport={"width": 1280, "height": 1000}, device_scale_factor=2
            )
            page_obj.goto(path.as_uri())
            page_obj.wait_for_timeout(350)
            info = page_obj.evaluate(
                """() => {
                  const f = document.querySelector('.frame');
                  const r = f.getBoundingClientRect();
                  const bad = [...f.querySelectorAll('*')].filter(e => {
                    const b = e.getBoundingClientRect();
                    if (e.closest('svg')) return false;
                    return b.right > r.right + 0.5 || b.bottom > r.bottom + 0.5 || b.left < r.left - 0.5;
                  }).slice(0, 5).map(e => e.tagName + '.' + e.className + ':' + (e.textContent || '').slice(0, 24));
                  return {w: Math.round(r.width), h: Math.round(r.height), bad,
                          fonts: document.fonts.check("600 40px Newsreader") && document.fonts.check("400 14px Inter")};
                }"""
            )
            page_obj.query_selector(".frame").screenshot(path=str(OUT / f"{name}.png"))
            size = Image.open(OUT / f"{name}.png").size
            flag = "  OVERFLOW " + str(info["bad"]) if info["bad"] else ""
            print(f"{name}: css {info['w']}x{info['h']}  png {size[0]}x{size[1]}  fonts={info['fonts']}{flag}")
            page_obj.close()
        browser.close()


if __name__ == "__main__":
    build()
