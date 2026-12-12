#!/usr/bin/env python3
"""Renders the site's figures from HTML/CSS with headless Chromium at 2x.

    python3 tools/make-images.py

Writes PNGs into assets/img/. Everything is laid out in CSS, so a figure can be
corrected by changing a string here and re-running, with no image editor.
"""

import base64
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "img"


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

BASE_CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{background:#FAF7F0;}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:#17161A;
  overflow:hidden;word-break:normal;overflow-wrap:break-word;}}
.frame{{position:relative;width:1040px;background:#FAF7F0;overflow:hidden;
  padding:44px 60px 34px;display:flex;flex-direction:column;}}
.frame.og{{width:1200px;height:630px;padding:48px 68px 40px;}}
.noise{{position:absolute;inset:0;pointer-events:none;background-image:{NOISE};
  background-size:160px 160px;opacity:.045;mix-blend-mode:multiply;}}
.warm{{position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(80% 60% at 103% -8%, rgba(232,181,17,.12), rgba(232,181,17,0) 60%);}}
.head{{position:relative;display:flex;align-items:center;gap:14px;}}
.kick{{font-size:10.5px;font-weight:600;letter-spacing:.19em;color:#9C9484;text-transform:uppercase;}}
.kick b{{color:#A67C00;font-weight:700;}}
.hr{{height:1px;background:#E1DACA;flex:1;}}
.serif{{font-family:'Newsreader',Georgia,serif;}}
.mono{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
  gap:16px;padding-top:26px;}}
.mark{{background:#E8B511;color:#17161A;padding:0 4px 2px;border-radius:2px;}}
"""


def page(name, body, height=1400, og=False):
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f"<style>{FONT_CSS}{BASE_CSS}</style></head><body>{body}</body></html>"
    )
    (ROOT / ".render").mkdir(exist_ok=True)
    path = ROOT / ".render" / f"{name}.html"
    path.write_text(html, encoding="utf-8")
    return path


# ---------------------------------------------------------------- title card
def og_card(name, section, date, title_lines, deck, slots, panel_title="The five slots", facts=None):
    left = "".join(
        f'<div class="serif" style="font-size:56px;line-height:1.08;font-weight:600;letter-spacing:-.035em;'
        f'{"color:#5C574C;font-weight:400;" if i else ""}">{t}</div>'
        for i, t in enumerate(title_lines)
    )
    rows = "".join(
        f'<div style="display:flex;gap:11px;padding:11px 0;border-top:1px solid rgba(255,255,255,.1);">'
        f'<span style="font-size:9.5px;font-weight:700;letter-spacing:.1em;color:#C09A22;padding-top:3px;">{n}</span>'
        f'<span style="font-size:12px;line-height:1.45;color:#EAE6DC;">{t}</span></div>'
        for n, t in slots
    )
    fact_html = ""
    if facts:
        fact_html = '<div style="position:relative;display:flex;gap:0;border-top:1px solid #E1DACA;">' + "".join(
            f'<div style="flex:1;padding:14px 24px 0 0;">'
            f'<span style="font-size:9px;font-weight:700;letter-spacing:.18em;color:#C09A22;">FACT {i+1:02d}</span>'
            f'<div style="font-family:\'Newsreader\',serif;font-size:19px;line-height:1.35;color:#17161A;margin-top:5px;">{f}</div>'
            f"</div>"
            for i, f in enumerate(facts)
        ) + "</div>"
    body = f"""
<div class="frame og">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>{section}</b>&nbsp;&nbsp;·&nbsp;&nbsp;{date}</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">DR. KIM'S LAB</span>
  </div>
  <div style="position:relative;display:flex;justify-content:space-between;gap:44px;margin-top:40px;">
    <div style="width:610px;">
      {left}
      <div style="width:44px;height:3px;background:#E8B511;margin:22px 0 16px;"></div>
      <div style="font-family:'Newsreader',serif;font-style:italic;font-size:18.5px;line-height:1.5;color:#3E3A33;">
        {deck}
      </div>
    </div>
    <div style="width:396px;background:#16151A;border-radius:8px;padding:20px 22px 16px;
      box-shadow:0 26px 44px -38px rgba(22,21,26,.6);">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:14px;font-weight:600;color:#FAF7F0;">{panel_title}</span>
        <span style="font-size:9px;font-weight:700;letter-spacing:.14em;color:#E8B511;">COPY-READY</span>
      </div>
      <div style="margin-top:10px;">{rows}</div>
    </div>
  </div>
  <div style="position:relative;margin-top:auto;">
    {fact_html}
    <div class="foot" style="padding-top:16px;">
      <span class="kick" style="letter-spacing:.14em;">CHECKED AGAINST OFFICIAL DOCUMENTATION</span>
      <span class="kick" style="letter-spacing:.1em;">DRKIM-LAB</span>
    </div>
  </div>
</div>"""
    return page(name, body, og=True)


# ---------------------------------------------------------------- three panes
def pane(no, label, title, bullets, dark=False):
    if dark:
        bg, fg, body_c, line, num_c = "#16151A", "#FAF7F0", "#B9B2A3", "rgba(255,255,255,.12)", "#E8B511"
        border = "box-shadow:0 26px 44px -38px rgba(22,21,26,.5);"
    else:
        bg, fg, body_c, line, num_c = "#FFFFFF", "#17161A", "#6F6858", "#E7E0CF", "#C09A22"
        border = f"border:1px solid {line};"
    items = "".join(
        f'<div style="display:grid;grid-template-columns:10px 1fr;gap:8px;padding:9px 0;'
        f'{"border-top:1px solid " + line if i else ""};">'
        f'<span style="font-size:10px;color:{num_c};line-height:1.5;">&#8226;</span>'
        f'<span style="font-size:12.5px;line-height:1.55;color:{body_c};">{b}</span></div>'
        for i, b in enumerate(bullets)
    )
    return f"""
    <div style="flex:1;background:{bg};border-radius:7px;padding:19px 20px 15px;display:flex;flex-direction:column;{border}">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9.5px;font-weight:700;letter-spacing:.14em;color:{num_c};">{no}</span>
        <span style="font-size:8.5px;font-weight:600;letter-spacing:.14em;color:{num_c};">{label}</span>
      </div>
      <div style="font-family:'Newsreader',serif;font-size:24px;font-weight:600;color:{fg};letter-spacing:-.02em;margin-top:6px;">{title}</div>
      <div style="margin-top:11px;">{items}</div>
    </div>"""


def three_panes():
    body = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>THREE PANES</b>&nbsp;&nbsp;01</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">THE SCREEN</span>
  </div>
  <div style="position:relative;margin-top:32px;">
    <div class="serif" style="font-size:42px;line-height:1.18;font-weight:600;letter-spacing:-.03em;">
      Put, ask, pull. <span style="color:#5C574C;font-weight:400;">That is the whole product.</span>
    </div>
    <div style="font-size:14.5px;line-height:1.6;color:#6F6858;margin-top:12px;max-width:760px;">
      Sources on the left, cited chat in the middle, Studio on the right. Notebooks do not see each other.
    </div>
  </div>
  <div style="position:relative;display:flex;gap:11px;margin-top:28px;">
    {pane("01", "PUT", "Sources", ["PDF, Word, slides, YouTube, web pages", "500,000 words per source, 200 MB per file", "Five or more sources get topic labels"])}
    {pane("02", "ASK", "Chat", ["Every claim carries a citation number", "Click the number, land on the sentence", "No answer from outside the sources"], dark=True)}
    {pane("03", "PULL", "Studio", ["Reports, tables, slides, audio, video", "Comics and interactive sites too", "Export to Docs, Sheets, PDF, PPTX"])}
  </div>
  <div style="position:relative;margin-top:20px;background:#FBF0CE;border-left:3px solid #E8B511;padding:14px 20px 15px 18px;">
    <div class="kick" style="font-size:9.5px;letter-spacing:.16em;"><b>ONE HABIT TO KEEP</b></div>
    <div style="font-size:14px;line-height:1.6;color:#2A251A;margin-top:6px;">
      One project, one notebook. Material you need to compare has to sit in the same notebook.
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">GEMINI NOTEBOOK (FORMERLY NOTEBOOKLM)</span>
    <span class="kick" style="letter-spacing:.1em;">DR. KIM'S LAB</span>
  </div>
</div>"""
    return page("fig-gemini-three-panes", body)


# ---------------------------------------------------------------- five slots
SLOTS = [
    ("01", "Source", "Which files it may read", "Name the files, or tick them on the left."),
    ("02", "Role", "Who it answers as", "Journal reviewer, project lead, tutor."),
    ("03", "Request", "What to produce", "Compare, summarize, draft, list questions."),
    ("04", "Format", "What shape it takes", "One table, five paragraphs, ten slides."),
    ("05", "Grounding", "What must hold", "Cite, and write \"not in sources\" when it is not."),
]


def five_slots():
    cols = ""
    for no, name, sub, desc in SLOTS:
        cols += f"""
    <div style="flex:1;border-top:2px solid #17161A;padding-top:11px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span class="serif" style="font-size:23px;font-weight:600;letter-spacing:-.02em;">{name}</span>
        <span style="font-size:9px;font-weight:700;letter-spacing:.1em;color:#C09A22;">{no}</span>
      </div>
      <div style="font-size:11px;font-weight:600;color:#3E3A33;margin-top:8px;">{sub}</div>
      <div style="font-size:10.5px;line-height:1.55;color:#6F6858;margin-top:5px;">{desc}</div>
    </div>"""
    body = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>PROMPT FORMULA</b>&nbsp;&nbsp;02</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">FIVE SLOTS</span>
  </div>
  <div style="position:relative;margin-top:30px;">
    <div class="serif" style="font-size:42px;line-height:1.18;font-weight:600;letter-spacing:-.03em;">
      A prompt is <span class="mark">five slots</span>, not a nicer sentence.
    </div>
    <div style="font-size:14.5px;line-height:1.6;color:#6F6858;margin-top:12px;max-width:780px;">
      Leave a slot empty and the model decides it for you, differently every time.
    </div>
  </div>
  <div style="position:relative;display:flex;gap:14px;margin-top:28px;">{cols}</div>
  <div style="position:relative;display:flex;gap:11px;margin-top:26px;">
    <div style="flex:.9;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:14px 17px 13px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#B4533A;">THIS WANDERS</div>
      <div class="mono" style="font-size:11.5px;line-height:1.6;color:#6F6858;margin-top:7px;">
        "Summarize these documents. Focus on what matters."
      </div>
    </div>
    <div style="flex:1.5;background:#16151A;border-radius:6px;padding:14px 17px 13px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#E8B511;">THIS HOLDS</div>
      <div class="mono" style="font-size:11.5px;line-height:1.6;color:#EAE6DC;margin-top:7px;">
        "From files A, B and C only: one comparison table and a five-sentence summary.<br>
        Anything not in the files: write 'not in sources'."
      </div>
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">SWAP THE BRACKETS, KEEP THE SHAPE</span>
    <span class="kick" style="letter-spacing:.1em;">DR. KIM'S LAB</span>
  </div>
</div>"""
    return page("fig-gemini-five-slots", body)


# ---------------------------------------------------------------- audio formats
AUDIO = [
    ("01", "Deep dive", "DEFAULT", "Two hosts work through the material at length.", "Several papers at once", True),
    ("02", "Brief", "2 MINUTES", "One host, the core only.", "Before a meeting, in transit", False),
    ("03", "Critique", "REVIEW", "A constructive read of a draft.", "Before you submit", False),
    ("04", "Debate", "TWO SIDES", "Both positions argued out.", "Sources that disagree", False),
]


def audio_formats():
    cards = ""
    for no, name, tag, desc, use, dark in AUDIO:
        bg = "#16151A" if dark else "#FFFFFF"
        fg = "#FAF7F0" if dark else "#17161A"
        body_c = "#B9B2A3" if dark else "#6F6858"
        line = "rgba(255,255,255,.12)" if dark else "#E7E0CF"
        accent = "#E8B511" if dark else "#C09A22"
        border = "box-shadow:0 26px 44px -38px rgba(22,21,26,.5);" if dark else f"border:1px solid {line};"
        cards += f"""
    <div style="flex:1;background:{bg};border-radius:7px;padding:17px 17px 15px;display:flex;flex-direction:column;{border}">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-size:9px;font-weight:700;letter-spacing:.13em;color:{accent};">{no}</span>
        <span style="font-size:8.5px;font-weight:600;letter-spacing:.1em;color:{accent};">{tag}</span>
      </div>
      <div class="serif" style="font-size:22px;font-weight:600;color:{fg};letter-spacing:-.02em;margin-top:8px;">{name}</div>
      <div style="font-size:11.5px;line-height:1.55;color:{body_c};margin-top:7px;">{desc}</div>
      <div style="margin-top:auto;padding-top:11px;border-top:1px solid {line};font-size:10px;line-height:1.5;color:{body_c};">{use}</div>
    </div>"""
    body = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>AUDIO OVERVIEW</b>&nbsp;&nbsp;03</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">FOUR FORMATS</span>
  </div>
  <div style="position:relative;margin-top:30px;">
    <div class="serif" style="font-size:40px;line-height:1.2;font-weight:600;letter-spacing:-.03em;">
      Pick the format <span class="mark">before</span> you generate.
    </div>
    <div style="font-size:14px;line-height:1.6;color:#6F6858;margin-top:11px;max-width:720px;">
      Format, language, and a custom instruction are all set in advance. Get them right and you generate once.
    </div>
  </div>
  <div style="position:relative;display:flex;gap:10px;margin-top:26px;">{cards}</div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">80+ LANGUAGES · CONVERSATIONAL MODE: ENGLISH ONLY</span>
    <span class="kick" style="letter-spacing:.1em;">DR. KIM'S LAB</span>
  </div>
</div>"""
    return page("fig-gemini-audio-formats", body)


# ---------------------------------------------------------------- six slots
SIX = [
    ("01", "Subject", "Who or what is in the frame", "a researcher in her forties"),
    ("02", "Action", "What is happening right now", "closes her laptop, looks out the window"),
    ("03", "Place", "Where, and what is behind it", "a rainy university office, stacked papers"),
    ("04", "Composition", "How close, from which angle", "medium shot from the side, shallow depth"),
    ("05", "Style", "Photo, film, drawing, 3D", "cinematic photoreal"),
    ("06", "Light", "Time of day and source of light", "overcast afternoon window light"),
]


def six_slots():
    rows = ""
    for no, name, q, ex in SIX:
        rows += f"""
    <div style="display:grid;grid-template-columns:34px 132px 236px 1fr;gap:14px;align-items:baseline;
      padding:13px 0;border-top:1px solid #E3DCCB;">
      <span style="font-size:9.5px;font-weight:700;letter-spacing:.1em;color:#C09A22;">{no}</span>
      <span class="serif" style="font-size:20px;font-weight:600;letter-spacing:-.02em;">{name}</span>
      <span style="font-size:11.5px;line-height:1.5;color:#6F6858;">{q}</span>
      <span class="mono" style="font-size:11.5px;line-height:1.5;color:#17161A;">{ex}</span>
    </div>"""
    body = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>PROMPT FORMULA</b>&nbsp;&nbsp;01</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">SIX SLOTS</span>
  </div>
  <div style="position:relative;margin-top:30px;">
    <div class="serif" style="font-size:42px;line-height:1.18;font-weight:600;letter-spacing:-.03em;">
      Fill six slots. <span style="color:#5C574C;font-weight:400;">Join them into one sentence.</span>
    </div>
    <div style="font-size:14.5px;line-height:1.6;color:#6F6858;margin-top:11px;max-width:790px;">
      A good prompt is not a prettier sentence. It is a sentence with no blanks left in it.
    </div>
  </div>
  <div style="position:relative;margin-top:24px;border-bottom:1px solid #CFC6B2;">{rows}</div>
  <div style="position:relative;margin-top:22px;background:#16151A;border-radius:6px;padding:16px 20px 17px;">
    <div class="kick" style="font-size:9px;letter-spacing:.16em;color:#E8B511;">JOINED, IN ORDER</div>
    <div class="mono" style="font-size:12px;line-height:1.75;color:#EAE6DC;margin-top:8px;">
      A researcher in her forties closes her laptop and looks out the window of a rainy university office.
      Papers stacked on the desk, medium shot from the side, shallow depth of field. Cinematic photoreal,
      overcast afternoon window light, 16:9.
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">NO BLANKS, NO SURPRISES</span>
    <span class="kick" style="letter-spacing:.1em;">DR. KIM'S LAB</span>
  </div>
</div>"""
    return page("fig-nano-six-slots", body)


# ---------------------------------------------------------------- edit rule
def edit_rule():
    keep = ["the face and the expression", "the background", "the lighting", "everything else in frame"]
    keeps = "".join(
        f'<div style="display:flex;gap:9px;padding:7px 0;border-top:1px solid #E7E0CF;">'
        f'<span style="font-size:10px;color:#1F6E4A;">&#10003;</span>'
        f'<span style="font-size:12px;color:#3E3A33;">{k}</span></div>'
        for k in keep
    )
    body = f"""
<div class="frame">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>EDITING</b>&nbsp;&nbsp;02</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">CHANGE + KEEP</span>
  </div>
  <div style="position:relative;margin-top:30px;">
    <div class="serif" style="font-size:40px;line-height:1.2;font-weight:600;letter-spacing:-.03em;">
      Say what changes, <span class="mark">and what must not</span>.
    </div>
    <div style="font-size:14px;line-height:1.6;color:#6F6858;margin-top:11px;max-width:740px;">
      Write only the first half and the model improves the rest of the photo while it is in there.
    </div>
  </div>
  <div style="position:relative;display:flex;gap:12px;margin-top:26px;">
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:17px 19px 15px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#B4533A;">CHANGE: ONE THING</div>
      <div style="display:flex;align-items:baseline;gap:9px;margin-top:10px;">
        <span style="width:22px;height:22px;background:#1F4E3D;border-radius:2px;display:inline-block;"></span>
        <span class="mono" style="font-size:12px;color:#17161A;">the bag becomes #1F4E3D</span>
      </div>
      <div style="font-size:10.5px;line-height:1.6;color:#6F6858;margin-top:10px;">
        A HEX code is one color. "Deep green" is a different color each run.
      </div>
      <div style="font-size:10.5px;line-height:1.6;color:#6F6858;margin-top:9px;padding-top:9px;border-top:1px solid #E7E0CF;">
        One change per turn. Two at once and something unrelated moves with them.
      </div>
    </div>
    <div style="flex:1;background:#FFFFFF;border:1px solid #E7E0CF;border-radius:6px;padding:17px 19px 15px;">
      <div class="kick" style="font-size:9px;letter-spacing:.15em;color:#1F6E4A;">KEEP: LIST THEM</div>
      <div style="margin-top:4px;">{keeps}</div>
    </div>
  </div>
  <div style="position:relative;margin-top:20px;background:#16151A;border-radius:6px;padding:16px 20px 17px;">
    <div class="kick" style="font-size:9px;letter-spacing:.16em;color:#E8B511;">THE WHOLE PROMPT</div>
    <div class="mono" style="font-size:12px;line-height:1.75;color:#EAE6DC;margin-top:8px;">
      In this photo, change only the bag to #1F4E3D. Keep the face, the expression, the background and the
      lighting exactly as they are.
    </div>
  </div>
  <div class="foot">
    <span class="kick" style="letter-spacing:.14em;">THE CLOSING LINE IS THE ONE THAT PROTECTS THE ORIGINAL</span>
    <span class="kick" style="letter-spacing:.1em;">DR. KIM'S LAB</span>
  </div>
</div>"""
    return page("fig-nano-edit-rule", body)


# ---------------------------------------------------------------- run
def og_default():
    body = """
<div class="frame og">
  <div class="warm"></div><div class="noise"></div>
  <div class="head">
    <span class="kick"><b>DR. KIM'S LAB</b>&nbsp;&nbsp;·&nbsp;&nbsp;EST. 2026</span>
    <span class="hr"></span>
    <span class="kick" style="letter-spacing:.14em;">STATISTICS · AI · PSYCHOLOGY</span>
  </div>
  <div style="position:relative;margin-top:56px;">
    <div class="serif" style="font-size:86px;line-height:1.02;font-weight:600;letter-spacing:-.04em;">Dr. Kim's Lab</div>
    <div style="width:44px;height:3px;background:#E8B511;margin:26px 0 18px;"></div>
    <div style="font-family:'Newsreader',serif;font-style:italic;font-size:23px;line-height:1.5;color:#3E3A33;width:700px;">
      Field notes on social-science statistics, AI workflows, and psychology. Checked against primary sources.
    </div>
  </div>
  <div class="foot" style="padding-top:0;">
    <span class="kick" style="letter-spacing:.16em;">A RESEARCH NOTEBOOK, KEPT IN PUBLIC</span>
    <span class="kick" style="letter-spacing:.1em;">DRKIM-LAB</span>
  </div>
</div>"""
    return page("og-default", body, og=True)


JOBS = {
    "og-default": og_default,
    "og-gemini-notebook": lambda: og_card(
        "og-gemini-notebook",
        "AI WORKFLOWS",
        "11 DEC 2026",
        ["Gemini Notebook", "5 prompts that work"],
        "The rename is the least interesting part. Five slots, five templates, and the Studio outputs worth exporting.",
        [
            ("01", "Compare three papers in one table"),
            ("02", "Draft a report in three turns"),
            ("03", "Pull decisions and actions from a meeting"),
            ("04", "Write the audio overview brief"),
            ("05", "Slides plus the speaker script"),
        ],
        facts=["Five slots, five prompts", "Paste-ready prompt blocks", "Every claim cited to a source"],
    ),
    "og-nano-banana-3": lambda: og_card(
        "og-nano-banana-3",
        "AI WORKFLOWS",
        "10 DEC 2026",
        ["Nano Banana 3", "Six slots, then done"],
        "No blank spaces for the model to fill in. The formula, seven paste-ready templates, and the line that protects an edit.",
        [
            ("01", "Subject"),
            ("02", "Action"),
            ("03", "Place"),
            ("04", "Composition"),
            ("05", "Style"),
            ("06", "Light"),
        ],
        panel_title="The six slots",
        facts=["Six slots, no blanks", "Seven paste-ready templates", "The line that protects an edit"],
    ),
    # fig-gemini-three-panes is now a product screenshot; fig-gemini-five-slots,
    # fig-gemini-audio-formats, fig-nano-six-slots and fig-nano-edit-rule were
    # replaced by markdown tables, an illustration and generated example images.
}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, factory in JOBS.items():
            path = factory()
            is_og = name.startswith("og-")
            page_obj = browser.new_page(
                viewport={"width": 1240 if is_og else 1080, "height": 900},
                device_scale_factor=2,
            )
            page_obj.goto(path.as_uri())
            page_obj.wait_for_timeout(450)
            info = page_obj.evaluate(
                """() => {
                  const f = document.querySelector('.frame');
                  const r = f.getBoundingClientRect();
                  const bad = [...f.querySelectorAll('*')].filter(e => {
                    const b = e.getBoundingClientRect();
                    return b.right > r.right + 0.5 || b.bottom > r.bottom + 0.5;
                  }).slice(0, 4).map(e => e.tagName + '.' + e.className + ':' + (e.textContent || '').slice(0, 20));
                  return {w: Math.round(r.width), h: Math.round(r.height), bad,
                          fonts: document.fonts.check("600 40px Newsreader") && document.fonts.check("400 14px Inter")};
                }"""
            )
            page_obj.query_selector(".frame").screenshot(path=str(OUT / f"{name}.png"))
            print(f"{name}: {info}")
            page_obj.close()
        browser.close()


if __name__ == "__main__":
    build()
