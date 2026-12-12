#!/usr/bin/env python3
"""Figures and the social card for 'Why a Frightening Bridge Made a Stranger More Attractive'.

    python3 tools/make-bridge-figures.py

HTML/CSS laid out at 1040px (figures) or 1200x630 (card), rendered at 2x with the
site's own fonts. Same paper, gold, and hairline vocabulary as the rest of the site.
"""

import base64
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "img"

GOLD = "#E8B511"
DEEP = "#A67C00"
INK = "#17161A"
MUTE = "#6F6858"
LINE = "#E1DACA"


def font_face(family, filename, style="normal"):
    data = base64.b64encode((FONTS / filename).read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-weight:400 700;font-style:{style};"
            f"font-display:block;src:url(data:font/woff2;base64,{data}) format('woff2');}}")


FONT_CSS = "\n".join([
    font_face("Newsreader", "newsreader-normal-400.woff2"),
    font_face("Newsreader", "newsreader-italic-400.woff2", style="italic"),
    font_face("Inter", "inter-normal-400.woff2"),
])

NOISE = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/></filter>"
         "<rect width='160' height='160' filter='url(%23n)' opacity='.4'/></svg>\")")

BASE_CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{background:#FAF7F0;}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:{INK};
  overflow:hidden;overflow-wrap:break-word;}}
.frame{{position:relative;width:1040px;background:#FAF7F0;overflow:hidden;padding:44px 60px 34px;
  display:flex;flex-direction:column;}}
.frame.og{{width:1200px;height:630px;padding:46px 64px 38px;}}
.noise{{position:absolute;inset:0;pointer-events:none;background-image:{NOISE};
  background-size:160px 160px;opacity:.045;mix-blend-mode:multiply;}}
.warm{{position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(80% 60% at 103% -8%, rgba(232,181,17,.12), rgba(232,181,17,0) 60%);}}
.head{{position:relative;display:flex;align-items:center;gap:14px;}}
.kick{{font-size:10.5px;font-weight:600;letter-spacing:.19em;color:#9C9484;text-transform:uppercase;}}
.kick b{{color:{DEEP};font-weight:700;}}
.hr{{height:1px;background:{LINE};flex:1;}}
.serif{{font-family:'Newsreader',Georgia,serif;}}
.mark{{background:{GOLD};color:{INK};padding:0 5px 2px;border-radius:2px;box-decoration-break:clone;}}
h1{{font-family:'Newsreader',Georgia,serif;font-size:42px;line-height:1.18;font-weight:600;
  letter-spacing:-.03em;}}
.deck{{font-size:15px;line-height:1.65;color:{MUTE};margin-top:10px;max-width:820px;}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
  gap:16px;padding-top:24px;}}
"""


def cable_point(t, x0=84, x1=246, y0=22, sag=58):
    x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * ((x0 + x1) / 2) + t ** 2 * x1
    y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * (y0 + 2 * sag) + t ** 2 * y0
    return x, y


def suspension_svg(color=INK, accent=DEEP):
    deck = [(24, 108), (112, 116), (196, 106), (306, 114)]
    parts = [
        '<svg viewBox="0 0 330 150" width="100%" height="150" fill="none" xmlns="http://www.w3.org/2000/svg">',
        '<path d="M8 140 Q40 134 72 140 T136 140 T200 140 T264 140 T328 140" stroke="#B9B09C" stroke-width="2"/>',
        '<path d="M8 146 Q46 141 84 146 T160 146 T236 146 T312 146" stroke="#CFC7B5" stroke-width="2"/>',
        '<line x1="78" y1="12" x2="78" y2="108" stroke="%s" stroke-width="3"/>' % color,
        '<line x1="252" y1="12" x2="252" y2="108" stroke="%s" stroke-width="3"/>' % color,
        '<path d="M78 22 Q165 80 252 22" stroke="%s" stroke-width="2"/>' % color,
    ]
    for t in [0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92]:
        cx, cy = cable_point(t)
        dy = None
        for (x1, y1), (x2, y2) in zip(deck, deck[1:]):
            if x1 <= cx <= x2:
                dy = y1 + (y2 - y1) * (cx - x1) / (x2 - x1)
                break
        if dy:
            parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.5"/>'
                         % (round(cx, 1), round(cy + 2, 1), round(cx, 1), round(dy - 2, 1), color))
    parts.append('<polyline points="%s" stroke="%s" stroke-width="6" stroke-linejoin="round"/>'
                 % (" ".join(f"{x},{y}" for x, y in deck), color))
    parts.append('<path d="M150 74 q10 -9 20 0" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % accent)
    parts.append('<path d="M140 96 q10 9 20 0" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % accent)
    parts.append('<line x1="165" y1="122" x2="165" y2="137" stroke="%s" stroke-width="1.6" stroke-dasharray="3 3"/>' % accent)
    parts.append('<path d="M161 133 L165 138 L169 133" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % accent)
    parts.append('</svg>')
    return "".join(parts)


def solid_svg(color=INK, accent=DEEP):
    parts = [
        '<svg viewBox="0 0 330 150" width="100%" height="150" fill="none" xmlns="http://www.w3.org/2000/svg">',
        '<path d="M8 132 Q46 127 84 132 T160 132 T236 132 T312 132" stroke="#B9B09C" stroke-width="2"/>',
        '<path d="M8 138 Q46 133 84 138 T160 138 T236 138 T312 138" stroke="#CFC7B5" stroke-width="2"/>',
        '<rect x="26" y="102" width="278" height="9" fill="%s"/>' % color,
    ]
    for x in range(38, 305, 24):
        parts.append('<line x1="%d" y1="62" x2="%d" y2="102" stroke="%s" stroke-width="2"/>' % (x, x, color))
    parts.append('<line x1="30" y1="62" x2="300" y2="62" stroke="%s" stroke-width="3"/>' % color)
    parts.append('<line x1="30" y1="82" x2="300" y2="82" stroke="%s" stroke-width="2"/>' % color)
    parts.append('<line x1="165" y1="111" x2="165" y2="128" stroke="%s" stroke-width="1.6" stroke-dasharray="3 3"/>' % accent)
    parts.append('<path d="M161 124 L165 129 L169 124" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % accent)
    parts.append('</svg>')
    return "".join(parts)


def panel(label, name, svg, specs, value, note, dark=False):
    bg = "#16151A" if dark else "#FFFFFF"
    fg = "#FAF7F0" if dark else INK
    body = "#B9B2A3" if dark else "#5C574C"
    accent = GOLD if dark else DEEP
    border = "" if dark else f"border:1px solid {LINE};"
    shadow = "box-shadow:0 26px 44px -38px rgba(22,21,26,.55);" if dark else ""
    items = "".join(
        f'<div style="display:flex;gap:9px;padding:8px 0;'
        f'{"border-top:1px solid " + (LINE if not dark else "rgba(255,255,255,.12)") + ";" if i else ""}">'
        f'<span style="font-size:15px;line-height:1.5;color:{accent};">-</span>'
        f'<span style="font-size:15px;line-height:1.5;color:{body};">{s}</span></div>'
        for i, s in enumerate(specs)
    )
    return f"""
    <div style="flex:1;background:{bg};border-radius:8px;padding:22px 24px 18px;display:flex;flex-direction:column;{border}{shadow}">
      <div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;">
        <span style="font-size:10.5px;font-weight:700;letter-spacing:.16em;color:{accent};">{label}</span>
        <span style="font-family:'Newsreader',serif;font-size:19px;font-weight:600;color:{fg};text-align:right;">{name}</span>
      </div>
      <div style="margin-top:10px;">{svg}</div>
      <div style="margin-top:8px;">{items}</div>
      <div style="margin-top:auto;display:flex;align-items:flex-end;gap:10px;padding-top:14px;">
        <span style="font-family:'Newsreader',serif;font-size:46px;line-height:.95;font-weight:600;color:{accent};">{value}</span>
        <span style="font-size:13px;line-height:1.45;color:{body};padding-bottom:4px;">{note}</span>
      </div>
    </div>"""


FIG1 = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>Psychology</b>&nbsp;&nbsp;field note</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">Dutton &amp; Aron (1974)</span>
  </div>
  <div style="position:relative;margin-top:24px;">
    <h1>Two bridges.<br>One designed difference: <span class="mark">the sway</span>.</h1>
    <div class="deck">Same river, same interviewer, same questionnaire. Only one bridge tilted and moved.</div>
  </div>
  <div style="position:relative;display:flex;gap:16px;margin-top:22px;">
    {panel("Experimental", "Capilano suspension bridge", suspension_svg("#FAF7F0", GOLD),
           ["450 ft long, 5 ft wide", "Wooden boards on wire cables", "Low cable rails, 230 ft drop"], "65",
           "self-rated fear while crossing (0-100), fifteen men", dark=True)}
    {panel("Control", "Cedar bridge upstream", solid_svg(INK, DEEP),
           ["Heavy cedar, wide and firm", "High handrails, no sway", "10 ft above a shallow rivulet"], "3",
           "self-rated fear while crossing (0-100), fifteen men")}
  </div>
  <div style="position:relative;margin-top:16px;background:#FBF0CE;border-left:3px solid {GOLD};
    padding:13px 20px 14px 18px;">
    <div style="font-size:15px;line-height:1.6;color:#2A251A;">
      Asked how afraid an average person would be, the same men said <b>79</b> on the suspension bridge and <b>18</b> on the cedar one. Forty per cent of crossers gripped the handrail.
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">Capilano River, North Vancouver</span>
    <span class="kick" style="letter-spacing:.1em;">Dr. Kim's Lab</span>
  </div>
</div>
"""


def step(no, label, title, lines, dark=False):
    bg = "#16151A" if dark else "#FFFFFF"
    fg = "#FAF7F0" if dark else INK
    body = "#B9B2A3" if dark else "#5C574C"
    accent = GOLD if dark else DEEP
    border = "" if dark else f"border:1px solid {LINE};"
    shadow = "box-shadow:0 22px 38px -34px rgba(22,21,26,.5);" if dark else ""
    inner = "".join(
        f'<div style="font-size:14px;line-height:1.55;color:{body};padding-top:5px;">{l}</div>'
        for l in lines
    )
    return f"""
    <div style="flex:1;background:{bg};border-radius:8px;padding:18px 18px 16px;display:flex;flex-direction:column;{border}{shadow}">
      <span style="font-size:10.5px;font-weight:700;letter-spacing:.14em;color:{accent};">{no}</span>
      <div style="font-family:'Newsreader',serif;font-size:22px;font-weight:600;line-height:1.25;color:{fg};margin-top:6px;">{title}</div>
      <div style="font-size:10.5px;font-weight:600;letter-spacing:.1em;color:{accent};margin-top:4px;text-transform:uppercase;">{label}</div>
      <div style="margin-top:9px;">{inner}</div>
    </div>"""


FIG2 = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>The setup</b>&nbsp;&nbsp;four steps</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">Female interviewer</span>
  </div>
  <div style="position:relative;margin-top:24px;">
    <h1>A class project, a drawing,<br>a <span class="mark">torn corner</span> of paper</h1>
    <div class="deck">Men 18 to 35, alone, one person per group. Eighty-five contacted across both interviewer conditions.</div>
  </div>
  <div style="position:relative;display:flex;gap:12px;margin-top:22px;">
    {step("01", "Approach", "Psychology class project", ["Scenic settings and creative expression", "A few minutes of help"])}
    {step("02", "Questionnaire", "Six filler items", ["Age, education", "Previous visits to the bridge"], dark=True)}
    {step("03", "Story", "One picture", ["A woman covering her face, reaching out", "Write a brief, dramatic story"])}
    {step("04", "Number", "Name: Gloria", ["Torn corner, name and phone number", "Call to hear more about the study"])}
  </div>
  <div style="position:relative;display:flex;gap:12px;margin-top:14px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid {LINE};border-radius:8px;padding:14px 18px;">
      <div style="font-size:10.5px;font-weight:700;letter-spacing:.14em;color:{DEEP};">SUSPENSION BRIDGE</div>
      <div style="font-size:15px;line-height:1.5;color:{INK};margin-top:5px;"><b>23 of 33</b> agreed, <b>20</b> usable</div>
    </div>
    <div style="flex:1;background:#FFFFFF;border:1px solid {LINE};border-radius:8px;padding:14px 18px;">
      <div style="font-size:10.5px;font-weight:700;letter-spacing:.14em;color:{DEEP};">CEDAR BRIDGE</div>
      <div style="font-size:15px;line-height:1.5;color:{INK};margin-top:5px;"><b>22 of 33</b> agreed, <b>18</b> usable</div>
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">Stories scored 1-5 for sexual imagery, blind, r = .87</span>
    <span class="kick" style="letter-spacing:.1em;">Dr. Kim's Lab</span>
  </div>
</div>
"""


def bar(label, value, pct, strong=False):
    fill = GOLD if strong else "#D8CFBB"
    color = INK if strong else "#6F6858"
    return f"""
    <div style="display:flex;align-items:center;gap:12px;margin-top:9px;">
      <span style="width:98px;font-size:14px;color:{color};text-align:right;">{label}</span>
      <div style="flex:1;height:24px;background:#F1ECE0;border-radius:3px;position:relative;overflow:hidden;">
        <div style="position:absolute;left:0;top:0;bottom:0;width:{pct}%;background:{fill};"></div>
      </div>
      <span style="width:70px;font-size:17px;font-weight:700;color:{color};text-align:right;">{value}</span>
    </div>"""


def metric(title, note, bars):
    return f"""
    <div style="background:#FFFFFF;border:1px solid {LINE};border-radius:8px;padding:17px 21px 17px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'Newsreader',serif;font-size:20px;font-weight:600;color:{INK};">{title}</span>
        <span style="font-size:13px;color:{MUTE};">{note}</span>
      </div>
      {bars}
    </div>"""


FIG3 = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>Results</b>&nbsp;&nbsp;experiment 1</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">Female interviewer</span>
  </div>
  <div style="position:relative;margin-top:24px;">
    <h1>Almost everyone took the number.<br>The <span class="mark">calls</span> were different.</h1>
    <div class="deck">Two measures, same afternoon. The first is what the men wrote. The second is what they did, hours later.</div>
  </div>
  <div style="position:relative;display:flex;flex-direction:column;gap:12px;margin-top:20px;">
    {metric("Sexual imagery in the story", "1-5 scale", bar("Suspension", "2.47", 49.4, True) + bar("Cedar", "1.41", 28.2))}
    {metric("Called the interviewer back", "among those who accepted the number", bar("Suspension", "50%", 50, True) + bar("Cedar", "12.5%", 12.5))}
  </div>
  <div style="position:relative;margin-top:14px;background:#16151A;border-radius:8px;padding:15px 20px 16px;
    display:flex;align-items:center;gap:16px;">
    <span style="font-size:10.5px;font-weight:700;letter-spacing:.14em;color:{GOLD};">MALE INTERVIEWER</span>
    <span style="font-size:15px;line-height:1.55;color:#EAE6DC;flex:1;">
      The same routine produced no difference: imagery 0.80 against 0.61, calls 2 of 7 against 1 of 6.
    </span>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">Accepted the number: 18 of 23 against 16 of 22</span>
    <span class="kick" style="letter-spacing:.1em;">Dr. Kim's Lab</span>
  </div>
</div>
"""


OG = f"""
<div class="frame og">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>Psychology</b>&nbsp;&nbsp;field note</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">Dr. Kim's Lab</span>
  </div>
  <div style="position:relative;display:flex;justify-content:space-between;gap:40px;margin-top:34px;">
    <div style="width:640px;">
      <div class="serif" style="font-size:52px;line-height:1.1;font-weight:600;letter-spacing:-.03em;">
        Why a frightening bridge<br>made a stranger<br><span style="color:#5C574C;">more attractive.</span>
      </div>
      <div style="width:48px;height:3px;background:{GOLD};margin:20px 0 14px;"></div>
      <div class="serif" style="font-style:italic;font-size:19px;line-height:1.5;color:#3E3A33;">
        The 1974 suspension bridge study, read against the paper: the numbers, the control condition, and what one field experiment can carry.
      </div>
    </div>
    <div style="width:372px;background:#16151A;border-radius:8px;padding:22px 24px 18px;">
      <div style="font-size:10px;font-weight:700;letter-spacing:.16em;color:{GOLD};">THE PAPER, IN THREE NUMBERS</div>
      <div style="margin-top:14px;display:flex;justify-content:space-between;align-items:baseline;
        border-top:1px solid rgba(255,255,255,.1);padding-top:11px;">
        <span style="font-size:12px;color:#EAE6DC;">Called her back</span>
        <span style="font-family:'Newsreader',serif;font-size:22px;color:{GOLD};">50% / 12.5%</span>
      </div>
      <div style="margin-top:11px;display:flex;justify-content:space-between;align-items:baseline;
        border-top:1px solid rgba(255,255,255,.1);padding-top:11px;">
        <span style="font-size:12px;color:#EAE6DC;">Imagery score (1-5)</span>
        <span style="font-family:'Newsreader',serif;font-size:22px;color:{GOLD};">2.47 / 1.41</span>
      </div>
      <div style="margin-top:11px;display:flex;justify-content:space-between;align-items:baseline;
        border-top:1px solid rgba(255,255,255,.1);padding-top:11px;">
        <span style="font-size:12px;color:#EAE6DC;">Male interviewer</span>
        <span style="font-family:'Newsreader',serif;font-size:22px;color:{GOLD};">no effect</span>
      </div>
      <div style="margin-top:16px;font-size:10px;letter-spacing:.12em;color:#8C8577;">JPSP 30(4), 510-517</div>
    </div>
  </div>
  <div style="position:relative;margin-top:auto;display:flex;gap:0;border-top:1px solid #E1DACA;padding-top:15px;">
    <div style="flex:1;padding-right:26px;">
      <span class="kick" style="font-size:9.5px;">Fact 01</span>
      <div class="serif" style="font-size:19px;line-height:1.35;margin-top:5px;">Suspension bridge: 450 ft long, 230 ft drop</div>
    </div>
    <div style="flex:1;padding-right:26px;border-left:1px solid #E1DACA;padding-left:26px;">
      <span class="kick" style="font-size:9.5px;">Fact 02</span>
      <div class="serif" style="font-size:19px;line-height:1.35;margin-top:5px;">85 men, 18 to 35, alone, one per group</div>
    </div>
    <div style="flex:1;border-left:1px solid #E1DACA;padding-left:26px;">
      <span class="kick" style="font-size:9.5px;">Fact 03</span>
      <div class="serif" style="font-size:19px;line-height:1.35;margin-top:5px;">No effect when a man asked</div>
    </div>
  </div>
  <div class="foot" style="margin-top:14px;">
    <span class="kick" style="letter-spacing:.14em;">Dutton &amp; Aron, 1974</span>
    <span class="kick" style="letter-spacing:.1em;">kimhg0000.github.io/drkim-lab</span>
  </div>
</div>
"""

PAGES = {
    "fig-bridge-two-bridges": (FIG1, False),
    "fig-bridge-setup": (FIG2, False),
    "fig-bridge-results": (FIG3, False),
    "og-suspension-bridge": (OG, True),
}


def build():
    (ROOT / ".render").mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, (body, is_og) in PAGES.items():
            html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<style>{FONT_CSS}{BASE_CSS}</style></head><body>{body}</body></html>"""
            path = ROOT / ".render" / f"{name}.html"
            path.write_text(html, encoding="utf-8")
            page = browser.new_page(viewport={"width": 1260, "height": 900}, device_scale_factor=2)
            page.goto(path.as_uri())
            page.wait_for_timeout(500)
            info = page.evaluate("""()=>{const f=document.querySelector('.frame');
              const bad=[...document.querySelectorAll('.frame *')]
              .filter(e=>{const r=e.getBoundingClientRect();const fr=f.getBoundingClientRect();
                return r.right>fr.right+0.5||r.left<fr.left-0.5;})
              .slice(0,6).map(e=>e.tagName+'.'+(e.className||'')+':'+e.textContent.slice(0,20));
              return {w:Math.round(f.getBoundingClientRect().width),h:Math.round(f.getBoundingClientRect().height),bad};}""")
            ok = page.evaluate("()=>document.fonts.check('600 42px Newsreader')")
            page.query_selector(".frame").screenshot(path=str(OUT / f"{name}.png"))
            print(f"saved {name} {info} fonts={ok}")
            page.close()
        browser.close()


if __name__ == "__main__":
    build()
