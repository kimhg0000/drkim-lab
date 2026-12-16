#!/usr/bin/env python3
"""Desk in Korea — static blog generator.

Markdown lives in posts/, the finished site is written to docs/ so GitHub Pages
can serve it straight from the branch (Settings -> Pages -> main /docs).

    python3 build.py            # build + report
    python3 build.py --serve    # build, then serve docs/ on :8000

No framework, no node_modules: markdown + a few string templates.
"""

import argparse
import datetime as dt
import html
import json
import pathlib
import re
import shutil
import sys

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("Install the one dependency first:  pip install markdown")

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "docs"
ASSET_V = "20261213a"          # cache-buster for site.css / site.js

# --------------------------------------------------------------------------
# Site settings — edit these, then run the build again.
# --------------------------------------------------------------------------
SITE = {
    "name": "Desk in Korea",
    "short": "Notes on social-science statistics, AI workflows, psychology, Korean food, and travel.",
    "tagline": "Field notes on statistics, AI workflows, psychology, and eating and walking in Korea.",
    "author": "Dr. Kim",
    "author_full": "Dr. Kim",
    "author_role": "Researcher in educational counseling, Daegu, Korea",
    "author_bio": (
        "I finished my PhD in educational counseling in August 2025 and work at the "
        "Center for Teaching and Learning at a university in Daegu, Korea. I write down the method "
        "after I have actually used it: the prompts, the numbers, and the parts that did not work."
    ),
    "url": "https://deskinkorea.com",   # no trailing slash
    "domain": "deskinkorea.com",       # written to docs/CNAME, the GitHub Pages custom domain
    "repo": "https://github.com/kimhg0000/drkim-lab",
    "contact_email": "by.kimhg@gmail.com",
    "lang": "en",
    "locale": "en_US",
    # Fill these in when the custom domain and AdSense account exist.
    "gsc_verification": "",       # Search Console HTML-tag token
    "adsense_client": "",         # ca-pub-0000000000000000
    "ga4_id": "G-92BTXKR418",     # Google Analytics 4 measurement id (Desk in Korea stream)
    "cf_beacon": "86a5bd15854c45f5aab914e3f5f87e2d",  # Cloudflare Web Analytics site token
    "twitter": "",                # @handle for twitter:site
}

NUM_WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
            7: "seven", 8: "eight", 9: "nine", 10: "ten"}

CATEGORIES = [
    {
        "slug": "ai-workflows",
        "name": "AI Workflows",
        "blurb": "Tool notes with the exact prompts and steps, checked against official documentation.",
        "order": "01",
        "lede": "What a tool really does, the prompts I actually paste, and where the documentation ends and the experience starts.",
    },
    {
        "slug": "statistics",
        "name": "Statistics",
        "blurb": "Social-science statistics for graduate students: what to run, what to report, what to write.",
        "order": "02",
        "lede": "The tests, tables, and sentences a social-science thesis needs, explained the way I would explain them across a desk.",
    },
    {
        "slug": "psychology",
        "name": "Psychology",
        "blurb": "Counseling theory, supervision, and research on how students make career decisions.",
        "order": "03",
        "lede": "Counseling theory and supervision, and research on career psychology, written for practitioners rather than reviewers.",
    },
    {
        "slug": "korea-travel",
        "name": "Korea Travel",
        "blurb": "Neighbourhood guides for visitors: which exit, which hour, which queue to join.",
        "order": "04",
        "lede": "Seoul and Daegu on foot, the way I would walk a friend through them: the exit, the hour, the queue, and the price before you commit.",
    },
    {
        "slug": "korean-food",
        "name": "Korean Food",
        "blurb": "Meals I paid for myself, with the menu, the prices, and what to order first.",
        "order": "05",
        "lede": "Restaurants, bars, and the occasional chain, recorded as a customer: what it cost, what came out of the kitchen, and whether I would go back.",
    },
]
CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}
THREADS_WORD = NUM_WORD.get(len(CATEGORIES), str(len(CATEGORIES)))
THREADS_WORD_CAP = THREADS_WORD.capitalize()

FEED_LIMIT = 20

# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def base_path() -> str:
    """URL path the site lives under: '/' on the custom domain, '/repo/' on a project page.

    404.html sits at the root of whatever host serves the site, so it has no depth
    of its own and every link in it has to be written from here.
    """
    from urllib.parse import urlparse
    path = urlparse(SITE["url"]).path or ""
    return (path.rstrip("/") + "/") if path.strip("/") else "/"


def parse_date(text: str) -> dt.date:
    return dt.date.fromisoformat(text.strip())


def human_date(d: dt.date) -> str:
    return f"{d.day} {d.strftime('%B %Y')}"


def short_date(d: dt.date) -> str:
    return d.strftime("%b %Y")


def iso_date(d: dt.date) -> str:
    return d.isoformat()


def read_minutes(text: str) -> int:
    words = len(re.findall(r"\b[\w'-]+\b", text))
    return max(1, round(words / 220))


def parse_front_matter(raw: str):
    if not raw.startswith("---"):
        raise ValueError("post is missing front matter")
    _, fm, body = raw.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        val = val.strip().strip('"').strip("'")
        meta[key.strip()] = val
    return meta, body.lstrip("\n")


def load_posts():
    posts = []
    for path in sorted((ROOT / "posts").glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        slug = meta.get("slug") or path.stem
        cat = meta["category"].strip()
        if cat not in CAT_BY_SLUG:
            raise SystemExit(f"{path.name}: unknown category '{cat}'")
        image = meta.get("image", "assets/img/og-default.png")
        posts.append(
            {
                "slug": slug,
                "title": meta["title"],
                "deck": meta.get("deck", ""),
                "category": cat,
                "date": parse_date(meta["date"]),
                "updated": parse_date(meta["updated"]) if meta.get("updated") else None,
                "image": image,
                "hero": meta.get("hero", image),
                "cover": meta.get("cover", "assets/img/cover-default.jpg"),
                "image_alt": meta.get("image_alt", ""),
                "cover_alt": meta.get("cover_alt", meta.get("image_alt", "")),
                "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
                "sources": [s.strip() for s in meta.get("sources", "").split(" | ") if s.strip()],
                "draft": meta.get("draft", "false").lower() == "true",
                "body": body,
                "reading": read_minutes(body),
                "path": f"posts/{slug}/",
            }
        )
    posts = [p for p in posts if not p["draft"]]
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts


# --------------------------------------------------------------------------
# Markdown → HTML
# --------------------------------------------------------------------------
CODE_RE = re.compile(
    r'<pre><code(?: class="language-([\w+#-]+)")?>(.*?)</code></pre>', re.S
)
LANG_LABEL = {
    "text": "Prompt template",
    "txt": "Prompt template",
    "plaintext": "Prompt template",
    "prompt": "Prompt template",
    "bash": "Shell",
    "sh": "Shell",
    "js": "JavaScript",
    "javascript": "JavaScript",
    "html": "HTML",
    "css": "CSS",
    "python": "Python",
    "r": "R",
    "json": "JSON",
}
PROMPT_LANGS = {"text", "txt", "plaintext", "prompt"}


def wrap_code_blocks(html_text: str) -> str:
    def repl(m):
        lang = (m.group(1) or "text").lower()
        label = LANG_LABEL.get(lang, lang)
        prompt = " prompt" if lang in PROMPT_LANGS else ""
        glyph = (
            '<span class="code-glyph" aria-hidden="true">[ ]</span>'
            if prompt
            else '<span class="code-glyph" aria-hidden="true">&lt;/&gt;</span>'
        )
        return (
            f'<div class="code-block{prompt}"><div class="bar">'
            f'<span class="lang">{glyph}{esc(label)}</span>'
            '<button class="copy" type="button" data-label="Copy">'
            '<svg viewBox="0 0 16 16" aria-hidden="true" width="12" height="12">'
            '<path d="M5.5 5.5V3.2c0-.7.5-1.2 1.2-1.2h6.1c.7 0 1.2.5 1.2 1.2v6.1c0 .7-.5 1.2-1.2 1.2h-2.3" '
            'fill="none" stroke="currentColor" stroke-width="1.3"/>'
            '<rect x="2" y="5.5" width="8" height="8" rx="1.2" fill="none" stroke="currentColor" stroke-width="1.3"/>'
            "</svg><span>Copy</span></button>"
            f"</div><pre><code>{m.group(2)}</code></pre></div>"
        )

    html_text = CODE_RE.sub(repl, html_text)
    # Figures open their full-size file in a new tab (the phone reader's zoom).
    html_text = re.sub(r"<figure>.*?</figure>", link_figure, html_text, flags=re.S)
    # Wide tables scroll on their own instead of pushing the page sideways.
    html_text = re.sub(r"<table>", '<div class="table-wrap"><table>', html_text).replace(
        "</table>", "</table></div>"
    )
    return html_text


def link_figure(match):
    block = match.group(0)
    img = re.search(r"<img ([^>]*?)>", block)
    if not img:
        return block
    src = re.search(r'src="([^"]+)"', img.group(1))
    if not src:
        return block
    linked = (f'<a class="fig-link" href="{src.group(1)}" target="_blank" rel="noopener">'
              f"<img {img.group(1)}></a>")
    return block.replace(img.group(0), linked)


CALLOUT_LABEL = {
    "note": "Note",
    "tip": "Tip",
    "warning": "Careful",
    "source": "Source",
}
CALLOUT_RE = re.compile(
    r"^::: ?(note|tip|warning|source)(?:[ \t]+([^\n]+))?\n(.*?)\n:::[ \t]*$",
    re.S | re.M,
)


def expand_callouts(body: str) -> str:
    """`::: note Title` … `:::` → a styled-aside div that markdown still reads."""
    def repl(m):
        kind = m.group(1)
        title = (m.group(2) or "").strip()
        inner = m.group(3).strip("\n")
        label = f'<p class="callout-title">{esc(title or CALLOUT_LABEL[kind])}</p>'
        return (
            f'\n<div class="callout callout--{kind}" markdown="1">\n'
            f"{label}\n\n{inner}\n\n</div>\n"
        )

    return CALLOUT_RE.sub(repl, body)


def render_markdown(body: str):
    md = markdown.Markdown(
        extensions=["extra", "sane_lists", "toc", "smarty", "md_in_html"],
        extension_configs={"toc": {"permalink": False}},
        output_format="html5",
    )
    html_text = md.convert(expand_callouts(body))
    html_text = wrap_code_blocks(html_text)
    sections = [
        {"id": m.group(1), "text": re.sub(r"<[^>]+>", "", m.group(2)).strip()}
        for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', html_text, re.S)
    ]
    return html_text, sections


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------
def assets(root: str) -> dict:
    return {
        "css": f"{root}assets/css/site.css?v={ASSET_V}",
        "js": f"{root}assets/js/site.js?v={ASSET_V}",
        "favicon": f"{root}assets/img/favicon.svg",
        "rss": f"{root}rss.xml",
        "home": f"{root}index.html",
    }


def head_tags(title, description, canonical, root, page_type="website",
              image=None, extra_head="", published=None, modified=None,
              tags=None, jsonld=None, noindex=False):
    image_url = image if image and image.startswith("http") else f"{SITE['url']}/{(image or 'assets/img/og-default.png').lstrip('/')}"
    image_url = image_url.replace(" ", "%20")
    a = assets(root)
    og = [
        f'<meta property="og:type" content="{page_type}">',
        f'<meta property="og:site_name" content="{esc(SITE["name"])}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:url" content="{esc(canonical)}">',
        f'<meta property="og:image" content="{esc(image_url)}">',
        f'<meta property="og:image:alt" content="{esc(title)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{SITE["locale"]}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(description)}">',
        f'<meta name="twitter:image" content="{esc(image_url)}">',
    ]
    if SITE["twitter"]:
        og.append(f'<meta name="twitter:site" content="{esc(SITE["twitter"])}">')
        og.append(f'<meta name="twitter:creator" content="{esc(SITE["twitter"])}">')
    if page_type == "article" and published:
        og.append(f'<meta property="article:published_time" content="{published}">')
        if modified:
            og.append(f'<meta property="article:modified_time" content="{modified}">')
        if tags:
            og.append(f'<meta property="article:tag" content="{esc(tags)}">')

    seo_placeholders = [
        "<!-- Google Search Console: paste your HTML-tag token into SITE['gsc_verification']",
        "     in build.py and rebuild, or uncomment the tag below. -->",
        '<!-- <meta name="google-site-verification" content="PASTE_GSC_TOKEN_HERE"> -->',
        "<!-- Google AdSense: paste your publisher id into SITE['adsense_client'] in build.py.",
        "     The script tag and ads.txt line then switch on for every page. -->",
        '<!-- <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script> -->',
    ]
    if SITE["gsc_verification"]:
        seo_placeholders = [
            f'<meta name="google-site-verification" content="{esc(SITE["gsc_verification"])}">'
        ]
    if SITE["adsense_client"]:
        seo_placeholders.append(
            '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
            f'?client={esc(SITE["adsense_client"])}" crossorigin="anonymous"></script>'
        )
    if SITE["ga4_id"]:
        ga_id = esc(SITE["ga4_id"])
        seo_placeholders.extend([
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={ga_id}"></script>',
            "<script>window.dataLayer=window.dataLayer||[];"
            "function gtag(){dataLayer.push(arguments);}"
            "gtag('js',new Date());"
            f"gtag('config','{ga_id}');</script>",
        ])
    if SITE["cf_beacon"]:
        seo_placeholders.append(
            "<script defer src='https://static.cloudflareinsights.com/beacon.min.js'"
            f" data-cf-beacon='{{\"token\": \"{esc(SITE['cf_beacon'])}\"}}'></script>"
        )

    ld = ""
    if jsonld:
        ld = ('<script type="application/ld+json">'
              + json.dumps(jsonld, ensure_ascii=False, indent=None)
              + "</script>")

    theme_init = (
        "<script>(function(){try{var s=localStorage.getItem('dkl-theme');"
        "var t=s||(window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');"
        "document.documentElement.setAttribute('data-theme',t);"
        "document.documentElement.classList.add('js');}"
        "catch(e){document.documentElement.classList.add('js');}})();</script>"
    )

    return "\n".join(
        [
            "<!doctype html>",
            f'<html lang="{SITE["lang"]}" data-theme="light">',
            "<head>",
            '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            theme_init,
            f"<title>{esc(title)}</title>",
            f'<meta name="description" content="{esc(description)}">',
            f'<meta name="author" content="{esc(SITE["author_full"])}">',
            '<meta name="robots" content="noindex,follow">' if noindex
            else '<meta name="robots" content="index,follow,max-image-preview:large">',
            f'<link rel="canonical" href="{esc(canonical)}">',
            '<meta name="theme-color" content="#FBFAF7" media="(prefers-color-scheme: light)">',
            '<meta name="theme-color" content="#0D0D10" media="(prefers-color-scheme: dark)">',
            '<meta name="color-scheme" content="light dark">',
            f'<link rel="preload" href="{root}assets/fonts/newsreader-normal-400.woff2" as="font" type="font/woff2" crossorigin>',
            f'<link rel="preload" href="{root}assets/fonts/inter-normal-400.woff2" as="font" type="font/woff2" crossorigin>',
            f'<link rel="alternate" type="application/rss+xml" title="{esc(SITE["name"])} · RSS" href="{a["rss"]}">',
            f'<link rel="icon" href="{a["favicon"]}" type="image/svg+xml">',
            f'<link rel="apple-touch-icon" href="{a["favicon"]}">',
            *og,
            *seo_placeholders,
            f'<link rel="stylesheet" href="{a["css"]}">',
            f'<script src="{a["js"]}" defer></script>',
            ld,
            extra_head,
            "</head>",
        ]
    )


ICON = {
    "search": '<svg viewBox="0 0 20 20" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="8.8" cy="8.8" r="5.4"/><path d="m12.9 12.9 4 4" stroke-linecap="round"/></svg>',
    "sun": '<svg viewBox="0 0 20 20" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 2.2v1.9M10 15.9v1.9M2.2 10h1.9M15.9 10h1.9M4.5 4.5l1.3 1.3M14.2 14.2l1.3 1.3M15.5 4.5l-1.3 1.3M5.8 14.2l-1.3 1.3" stroke-linecap="round"/></svg>',
    "moon": '<svg viewBox="0 0 20 20" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M16.4 12.3A6.8 6.8 0 0 1 7.7 3.6a6.8 6.8 0 1 0 8.7 8.7Z" stroke-linejoin="round"/></svg>',
    "rss": '<svg viewBox="0 0 20 20" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 16h.01" stroke-linecap="round" stroke-width="2.4"/><path d="M4 11.4a4.6 4.6 0 0 1 4.6 4.6M4 6.6a9.4 9.4 0 0 1 9.4 9.4" stroke-linecap="round"/></svg>',
    "arrow": '<svg viewBox="0 0 20 20" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3.5 10h12M11 5.5 15.5 10 11 14.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "link": '<svg viewBox="0 0 20 20" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M8.4 11.6a3.2 3.2 0 0 0 4.5 0l2.6-2.6a3.2 3.2 0 0 0-4.5-4.5l-1.3 1.3" stroke-linecap="round"/><path d="M11.6 8.4a3.2 3.2 0 0 0-4.5 0l-2.6 2.6a3.2 3.2 0 0 0 4.5 4.5l1.3-1.3" stroke-linecap="round"/></svg>',
    "up": '<svg viewBox="0 0 20 20" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M10 16V4.5M5 9.5 10 4.5l5 5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


def brand_mark(root, size=""):
    return f"""<a class="brand" href="{root}index.html" aria-label="{esc(SITE['name'])} — home">
      <span class="brand-mark" aria-hidden="true"><span>D</span></span>
      <span class="brand-text">
        <span class="brand-name">{esc(SITE['name'])}</span>
        <span class="brand-sub">Field notes · est. 2026</span>
      </span>
    </a>"""


def site_header(root, active=""):
    def naver(slug, label):
        cur = ' aria-current="page"' if slug == active else ""
        href = f"{root}{slug}" if slug else f"{root}index.html"
        return f'<a class="nav-link" href="{href}"{cur}>{label}</a>'

    nav = [
        naver("", "All notes"),
        naver("category/ai-workflows/", "AI Workflows"),
        naver("category/statistics/", "Statistics"),
        naver("category/psychology/", "Psychology"),
        naver("category/korea-travel/", "Korea Travel"),
        naver("category/korean-food/", "Korean Food"),
        naver("prompts/", "Prompts"),
        naver("about/", "About"),
    ]
    return f"""<header class="site-head" id="site-head">
  <div class="head-inner shell">
    {brand_mark(root)}
    <nav class="site-nav" aria-label="Primary">{''.join(nav)}</nav>
    <div class="head-tools">
      <button class="tool tool-search" type="button" data-search-open aria-label="Search notes" aria-haspopup="dialog">
        {ICON['search']}<span class="tool-text">Search</span><kbd>⌘K</kbd>
      </button>
      <button class="tool tool-theme" type="button" data-theme-toggle aria-label="Switch colour theme" title="Switch colour theme">
        <span class="ico-sun">{ICON['sun']}</span><span class="ico-moon">{ICON['moon']}</span>
      </button>
      <a class="tool tool-rss" href="{root}rss.xml" aria-label="RSS feed" title="RSS feed">{ICON['rss']}</a>
    </div>
  </div>
  <div class="head-rule"><span class="head-progress" id="progress"></span></div>
</header>"""


def search_overlay(root):
    return f"""<div class="search" id="search" hidden>
  <div class="search-scrim" data-search-close></div>
  <div class="search-panel" role="dialog" aria-modal="true" aria-labelledby="search-title">
    <h2 class="sr-only" id="search-title">Search the notes</h2>
    <div class="search-field">
      {ICON['search']}
      <input id="search-input" type="search" aria-label="Search the notes" placeholder="Search notes — prompts, statistics, psychology" autocomplete="off" spellcheck="false">
      <button class="search-esc" type="button" data-search-close aria-label="Close search">Esc</button>
    </div>
    <div class="search-body" id="search-results" role="listbox" aria-label="Results"></div>
    <div class="search-foot">
      <span><kbd>↑</kbd><kbd>↓</kbd> to move</span>
      <span><kbd>↵</kbd> to open</span>
      <span><kbd>esc</kbd> to close</span>
      <span class="search-count" id="search-count"></span>
    </div>
  </div>
</div>"""


def search_index_script(posts, root):
    items = [
        {
            "t": p["title"],
            "d": p["deck"],
            "u": root + p["path"],
            "c": CAT_BY_SLUG[p["category"]]["name"],
            "s": p["category"],
            "k": " ".join(p["tags"]),
            "m": human_date(p["date"]),
            "r": p["reading"],
        }
        for p in posts
    ]
    blob = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/json" id="search-index">{blob}</script>'


def site_footer(root):
    cats = "".join(
        f'<a href="{root}category/{c["slug"]}/">{esc(c["name"])}</a>' for c in CATEGORIES
    )
    return f"""<footer class="footer">
  <div class="shell">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand brand--foot" href="{root}index.html" aria-label="{esc(SITE['name'])} — home">
          <span class="brand-mark" aria-hidden="true"><span>D</span></span>
          <span class="brand-text">
            <span class="brand-name">{esc(SITE['name'])}</span>
            <span class="brand-sub">Field notes · est. 2026</span>
          </span>
        </a>
        <p>{esc(SITE['short'])}<br>Written by {esc(SITE['author'])}, a researcher in educational counseling in Daegu, Korea.</p>
        <div class="foot-feed">
          <a class="btn btn--line btn--sm" href="{root}rss.xml">{ICON['rss']} RSS feed</a>
        </div>
      </div>
      <div class="foot-col">
        <h4>Sections</h4>
        {cats}
      </div>
      <div class="foot-col">
        <h4>Elsewhere</h4>
        <a href="{root}about/">About this site</a>
        <a href="{root}contact/">Contact</a>
        <a href="{root}privacy/">Privacy policy</a>
        <a href="{esc(SITE['repo'])}" rel="noopener">Source on GitHub</a>
        <a href="{root}sitemap.xml">Sitemap</a>
      </div>
      <div class="foot-col">
        <h4>Colophon</h4>
        <p class="foot-note">Set in Newsreader &amp; Inter. Built from Markdown, no sponsored posts, two quiet page counters.</p>
        <p class="foot-note">Corrections are welcome and made in place.</p>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© {dt.date.today().year} {esc(SITE['author_full'])}. All notes are my own.</span>
      <span class="foot-meta">Daegu, Korea · <a href="{root}privacy/">Privacy</a> · <a href="{root}contact/">Contact</a> · <a href="{root}rss.xml">RSS</a> · <a href="#top">Back to top ↑</a></span>
    </div>
  </div>
</footer>"""


def page(title, description, canonical, root, body, active="", page_type="website",
         image=None, extra_head="", published=None, modified=None, tags=None,
         jsonld=None, posts=None, noindex=False):
    return "\n".join(
        [
            head_tags(title, description, canonical, root, page_type, image,
                      extra_head, published, modified, tags, jsonld, noindex),
            '<body id="top">',
            '<a class="skip" href="#main">Skip to content</a>',
            site_header(root, active),
            '<main id="main">',
            body,
            "</main>",
            site_footer(root),
            search_overlay(root),
            search_index_script(posts or [], root),
            "</body>",
            "</html>",
        ]
    )


# --------------------------------------------------------------------------
# Building blocks
# --------------------------------------------------------------------------
def cat_chip(cat, root=None, link=True, cls="chip"):
    inner = f'<span class="chip-dot" aria-hidden="true"></span>{esc(cat["name"])}'
    if link and root is not None:
        return f'<a class="{cls}" data-cat="{cat["slug"]}" href="{root}category/{cat["slug"]}/">{inner}</a>'
    return f'<span class="{cls}" data-cat="{cat["slug"]}">{inner}</span>'


def card(post, root, index=None, featured=False):
    cat = CAT_BY_SLUG[post["category"]]
    num = f'<span class="card-num">{index:02d}</span>' if index is not None else ""
    tags = "".join(f'<span class="tag tag--sm">{esc(t)}</span>' for t in post["tags"][:3])
    return f"""<article class="card{' card--featured' if featured else ''}" data-cat="{post['category']}" data-text="{esc((post['title'] + ' ' + post['deck'] + ' ' + ' '.join(post['tags'])).lower())}">
  <a class="card-link" href="{root}{post['path']}" aria-label="{esc(post['title'])}">
    <div class="card-media">
      <img src="{root}{post['cover']}" alt="{esc(post['cover_alt'] or post['image_alt'] or post['title'])}" loading="lazy" width="1200" height="750">
      <span class="card-shade" aria-hidden="true"></span>
    </div>
    <div class="card-body">
      <div class="card-top">
        {cat_chip(cat, root=None, link=False)}
        {num}
      </div>
      <h3 class="card-title">{esc(post['title'])}</h3>
      <p class="card-deck">{esc(post['deck'])}</p>
      <div class="card-foot">
        <span class="card-meta">{human_date(post['date'])}<span class="midot">·</span>{post['reading']} min read</span>
        <span class="card-tags">{tags}</span>
      </div>
    </div>
  </a>
</article>"""


def filter_bar(posts):
    counts = {c["slug"]: sum(1 for p in posts if p["category"] == c["slug"]) for c in CATEGORIES}
    pills = [
        f'<button class="pill" type="button" data-filter="all" aria-pressed="true">All<span class="pill-n">{len(posts):02d}</span></button>'
    ]
    for c in CATEGORIES:
        pills.append(
            f'<button class="pill" type="button" data-filter="{c["slug"]}" aria-pressed="false" data-cat="{c["slug"]}">'
            f'{esc(c["name"])}<span class="pill-n">{counts[c["slug"]]:02d}</span></button>'
        )
    return f"""<div class="archive-tools">
    <div class="filters" role="group" aria-label="Filter by section">{''.join(pills)}</div>
    <label class="quick-search" for="filter-q">
      <span class="quick-icon" aria-hidden="true">{ICON['search']}</span>
      <input id="filter-q" type="search" placeholder="Filter notes…" autocomplete="off">
      <span class="quick-hint" aria-hidden="true">/</span>
    </label>
  </div>"""


def section_cards(root, posts):
    cards = []
    for c in CATEGORIES:
        n = sum(1 for p in posts if p["category"] == c["slug"])
        word = "note" if n == 1 else "notes"
        cards.append(
            f"""<a class="thread" data-cat="{c['slug']}" href="{root}category/{c['slug']}/">
  <span class="thread-top"><span class="thread-n">{c['order']}</span><span class="thread-count">{n:02d} {word}</span></span>
  <h3>{esc(c['name'])}</h3>
  <p>{esc(c['blurb'])}</p>
  <span class="thread-go">Read the section {ICON['arrow']}</span>
</a>"""
        )
    return ''.join(cards)


def subscribe_block(root):
    return f"""<section class="subscribe">
  <div class="shell">
    <div class="sub-panel">
      <div class="sub-copy">
        <p class="eyebrow eyebrow--light">Stay in the loop</p>
        <h2>Read it as it lands.</h2>
        <p>New notes land here as they are written: prompts, statistics walkthroughs, and counseling theory. No newsletter sign-up, no accounts, just the page counters described in the privacy policy. The RSS feed is the whole list.</p>
        <div class="sub-actions">
          <a class="btn btn--accent" href="{root}rss.xml">{ICON['rss']} Subscribe by RSS</a>
          <button class="btn btn--ghost" type="button" data-copy-feed="{SITE['url']}/rss.xml">{ICON['link']} Copy feed URL</button>
        </div>
      </div>
      <div class="sub-figure" aria-hidden="true">
        <span class="sub-ring"></span><span class="sub-ring sub-ring--2"></span>
        <span class="sub-mark">D</span>
        <span class="sub-caption">{esc(SITE['name'])} · RSS</span>
      </div>
    </div>
  </div>
</section>"""


def breadcrumbs(items):
    """items: [(label, href|None)] — rendered as the visible chip row + JSON-LD."""
    parts = []
    for i, (label, href) in enumerate(items):
        if href and i < len(items) - 1:
            parts.append(f'<a href="{href}">{esc(label)}</a>')
        else:
            parts.append(f'<span>{esc(label)}</span>')
        if i < len(items) - 1:
            parts.append('<span class="crumb-sep" aria-hidden="true">/</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(parts) + "</nav>"


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def build_home(posts):
    root = ""
    latest = posts[0]
    cat = CAT_BY_SLUG[latest["category"]]
    total_min = sum(p["reading"] for p in posts)
    avg_min = round(total_min / len(posts)) if posts else 0

    hero = f"""<section class="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="shell hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="live-dot" aria-hidden="true"></span>Latest note<span class="sep">/</span><a href="{root}category/{cat['slug']}/">{esc(cat['name'])}</a></p>
      <h1 class="hero-title"><a href="{root}{latest['path']}">{esc(latest['title'])}</a></h1>
      <p class="hero-deck">{esc(latest['deck'])}</p>
      <div class="hero-tags">{"".join(f'<span class="tag tag--sm">{esc(t)}</span>' for t in latest['tags'][:4])}</div>
      <div class="hero-meta">
        <span class="avatar avatar--sm" aria-hidden="true">DK</span>
        <span class="hero-by"><b>{esc(SITE['author'])}</b><span>{human_date(latest['date'])}<span class="midot">·</span>{latest['reading']} min read</span></span>
      </div>
      <div class="hero-actions">
        <a class="btn btn--ink" href="{root}{latest['path']}">Read the note {ICON['arrow']}</a>
        <a class="btn btn--line" href="#archive">Browse the archive</a>
      </div>
    </div>
    <div class="hero-visual">
      <a class="hero-cover" href="{root}{latest['path']}" tabindex="-1" aria-hidden="true">
        <img src="{root}{latest['cover']}" alt="" width="1200" height="750" fetchpriority="high">
        <span class="cover-flag">Latest · {esc(cat['name'])}</span>
        <span class="cover-open">Read {ICON['arrow']}</span>
      </a>
    </div>
  </div>
  <div class="shell">
    <dl class="stat-strip">
      <div class="stat"><dt>Notes in the archive</dt><dd>{len(posts):02d}</dd></div>
      <div class="stat"><dt>Running threads</dt><dd>{len(CATEGORIES):02d}</dd></div>
      <div class="stat"><dt>Average read</dt><dd>{avg_min} min</dd></div>
      <div class="stat"><dt>Last update</dt><dd>{short_date(latest['date'])}</dd></div>
    </dl>
  </div>
</section>"""

    cards = "".join(card(p, root, i + 1) for i, p in enumerate(posts))
    archive = f"""<section class="archive" id="archive">
  <div class="shell">
    <div class="archive-head">
      <div>
        <p class="eyebrow">The archive</p>
        <h2>Everything I have written down</h2>
      </div>
      {filter_bar(posts)}
    </div>
    <p class="filter-status" id="filter-status" aria-live="polite" hidden></p>
    <div class="cards" id="cards">{cards}</div>
    <p class="empty-state" id="empty-state" hidden>No notes match that filter yet. <button class="link-btn" type="button" data-filter-reset>Clear the filter</button></p>
  </div>
</section>"""

    threads = f"""<section class="threads">
  <div class="shell">
    <div class="section-title">
      <div class="title-group">
        <p class="eyebrow">{THREADS_WORD_CAP} running threads</p>
        <h2>What this desk covers</h2>
      </div>
      <a class="title-link" href="{root}about/">About this site {ICON['arrow']}</a>
    </div>
    <div class="thread-grid">{section_cards(root, posts)}</div>
  </div>
</section>"""

    body = hero + archive + threads + subscribe_block(root)

    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE["name"],
        "url": SITE["url"] + "/",
        "description": SITE["short"],
        "inLanguage": "en",
        "author": {"@type": "Person", "name": SITE["author_full"]},
    }
    return page(
        f"{SITE['name']} · {SITE['short']}",
        SITE["short"],
        SITE["url"] + "/",
        root,
        body,
        active="",
        image=latest["image"],
        jsonld=jsonld,
        posts=posts,
    )


def build_post(post, posts):
    root = "../../"
    cat = CAT_BY_SLUG[post["category"]]
    content, sections = render_markdown(post["body"])
    content = content.replace("{{ROOT}}", root)

    toc_items = "".join(
        f'<li><a href="#{s["id"]}"><span class="toc-n">{i + 1:02d}</span><span class="toc-t">{esc(s["text"])}</span></a></li>'
        for i, s in enumerate(sections)
    )
    toc_rail = ""
    toc_mobile = ""
    if len(sections) >= 3:
        toc_rail = f"""<nav class="toc-rail" id="toc" aria-label="On this page">
      <p class="toc-label">On this page</p>
      <ol class="toc-list">{toc_items}</ol>
      <div class="toc-foot">
        <span class="toc-pct" id="toc-pct">0%</span>
        <span class="toc-track"><span class="toc-bar" id="toc-bar"></span></span>
      </div>
      <a class="toc-top" href="#top">{ICON['up']} Back to top</a>
    </nav>"""
        toc_mobile = f"""<details class="toc-mobile">
      <summary>
        <span class="toc-mobile-label">On this page</span>
        <span class="toc-mobile-count">{len(sections)} sections</span>
      </summary>
      <ol class="toc-list">{toc_items}</ol>
    </details>"""

    idx = posts.index(post)
    prev_post = posts[idx + 1] if idx + 1 < len(posts) else None
    next_post = posts[idx - 1] if idx > 0 else None
    pager_cells = []
    if prev_post:
        pager_cells.append(
            f'<a class="pager-cell" rel="prev" href="{root}{prev_post["path"]}"><span class="pager-lbl">← Previous</span>'
            f'<span class="pager-ttl">{esc(prev_post["title"])}</span></a>'
        )
    if next_post:
        pager_cells.append(
            f'<a class="pager-cell pager-cell--next" rel="next" href="{root}{next_post["path"]}"><span class="pager-lbl">Next →</span>'
            f'<span class="pager-ttl">{esc(next_post["title"])}</span></a>'
        )
    pager = f'<div class="pager{" pager--one" if len(pager_cells) == 1 else ""}">{"".join(pager_cells)}</div>'

    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in post["tags"])

    others = [p for p in posts if p["slug"] != post["slug"]]
    related = [p for p in others if p["category"] == post["category"]] + \
              [p for p in others if p["category"] != post["category"]]
    related = related[:2]
    read_next = ""
    if related:
        read_next = f"""<section class="read-next">
      <div class="read-next-head"><h2>Read next</h2><a href="{root}index.html">All notes {ICON['arrow']}</a></div>
      <div class="read-next-grid{" read-next-grid--one" if len(related) == 1 else ""}">{''.join(card(p, root, i + 1, featured=True) for i, p in enumerate(related))}</div>
    </section>"""

    body = f"""<article class="article" data-slug="{post['slug']}">
  <div class="shell">
    <header class="article-head">
      {breadcrumbs([("Notes", root + "index.html"), (cat["name"], f"{root}category/{cat['slug']}/")])}
      <div class="article-kicker">
        {cat_chip(cat, root)}
        <span class="article-date"><time datetime="{iso_date(post['date'])}">{human_date(post['date'])}</time></span>
        {'<span class="article-updated">Updated ' + human_date(post['updated']) + '</span>' if post['updated'] else ''}
      </div>
      <h1>{esc(post['title'])}</h1>
      <p class="article-deck">{esc(post['deck'])}</p>
      <div class="byline">
        <span class="avatar" aria-hidden="true">DK</span>
        <span class="byline-text"><b>{esc(SITE['author'])}</b><span>{post['reading']} min read · {esc(cat['name'])}</span></span>
        <div class="byline-tools">
          <button class="icon-btn" type="button" data-copy-link aria-label="Copy link to this note">{ICON['link']}<span class="tip">Copy link</span></button>
        </div>
      </div>
    </header>
    {toc_mobile}
    <div class="article-body">
      {toc_rail}
      <div class="prose" id="prose">
        {content}
      </div>
    </div>
    <div class="post-end">
      <div class="post-tags">{tags}</div>
      <aside class="author-card">
        <span class="avatar avatar--lg" aria-hidden="true">DK</span>
        <div class="author-text">
          <p class="author-role">Written by</p>
          <h2>{esc(SITE['author'])}</h2>
          <p>{esc(SITE['author_bio'])}</p>
          <div class="author-links">
            <a href="{root}about/">About this site {ICON['arrow']}</a>
            <a href="{esc(SITE['repo'])}" rel="noopener">GitHub</a>
            <a href="{root}rss.xml">RSS</a>
          </div>
        </div>
      </aside>
      {read_next}
      {pager}
    </div>
  </div>
</article>"""

    canonical = f"{SITE['url']}/{post['path']}"
    image = post["image"] if post["image"].startswith("http") else f"{SITE['url']}/{post['image']}"
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": post["title"],
                "description": post["deck"],
                "image": [image],
                "datePublished": iso_date(post["date"]),
                "dateModified": iso_date(post["updated"] or post["date"]),
                "wordCount": len(re.findall(r"\b[\w'-]+\b", post["body"])),
                "inLanguage": "en",
                "articleSection": cat["name"],
                "keywords": ", ".join(post["tags"]),
                "author": {
                    "@type": "Person",
                    "name": SITE["author_full"],
                    "url": SITE["url"] + "/about/",
                    "jobTitle": "Researcher, educational counseling",
                },
                "publisher": {
                    "@type": "Organization",
                    "name": SITE["name"],
                    "logo": {
                        "@type": "ImageObject",
                        "url": SITE["url"] + "/assets/img/favicon.svg",
                    },
                },
                "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
                "isAccessibleForFree": True,
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Notes", "item": SITE["url"] + "/"},
                    {"@type": "ListItem", "position": 2, "name": cat["name"],
                     "item": f"{SITE['url']}/category/{cat['slug']}/"},
                    {"@type": "ListItem", "position": 3, "name": post["title"], "item": canonical},
                ],
            },
        ],
    }
    return page(
        f"{post['title']} · {SITE['name']}",
        post["deck"],
        canonical,
        root,
        body,
        active=f"category/{cat['slug']}/",
        page_type="article",
        image=post["image"],
        published=iso_date(post["date"]) + "T09:00:00+09:00",
        modified=iso_date(post["updated"] or post["date"]) + "T09:00:00+09:00",
        tags=", ".join(post["tags"]),
        jsonld=jsonld,
        posts=posts,
    )


def build_category(cat, posts):
    root = "../../"
    own = [p for p in posts if p["category"] == cat["slug"]]
    if own:
        listing = f'<div class="cards">{"".join(card(p, root, i + 1) for i, p in enumerate(own))}</div>'
    else:
        listing = f"""<div class="section-empty">
        <span class="section-empty-mark" aria-hidden="true">{cat['order']}</span>
        <div>
          <h2>The first note is in the works</h2>
          <p>Nothing has been published in {esc(cat['name'])} yet. {esc(cat['lede'])} The RSS feed will carry it the day it lands.</p>
          <a class="btn btn--line btn--sm" href="{root}rss.xml">{ICON['rss']} Follow the RSS feed</a>
        </div>
      </div>"""
    others = "".join(
        f"""<a class="thread thread--mini" data-cat="{c['slug']}" href="{root}category/{c['slug']}/">
      <span class="thread-top"><span class="thread-n">{c['order']}</span><span class="thread-count">{sum(1 for p in posts if p['category'] == c['slug']):02d} notes</span></span>
      <h3>{esc(c['name'])}</h3>
      <span class="thread-go">Read the section {ICON['arrow']}</span>
    </a>"""
        for c in CATEGORIES if c["slug"] != cat["slug"]
    )
    body = f"""<div class="section-head-wrap">
  <div class="shell">
    <header class="section-head">
      {breadcrumbs([("Notes", root + "index.html"), (cat["name"], None)])}
      <p class="eyebrow">Section {cat['order']}</p>
      <h1 class="section-h1">{esc(cat['name'])}</h1>
      <p class="section-lede">{esc(cat['lede'])}</p>
      <div class="section-stats">
        {f'<span><b>{len(own):02d}</b> {("note" if len(own) == 1 else "notes")} published</span><span class="midot">·</span><span>{sum(p["reading"] for p in own)} min of reading</span>' if own else '<span>First note in progress</span>'} 
      </div>
    </header>
  </div>
</div>
<section class="section-list">
  <div class="shell">
    {listing}
  </div>
</section>
<section class="threads threads--mini">
  <div class="shell">
    <div class="section-title"><div class="title-group"><p class="eyebrow">Keep reading</p><h2>Other sections</h2></div></div>
    <div class="thread-grid thread-grid--two">{others}</div>
  </div>
</section>
{subscribe_block(root)}"""
    return page(
        f"{cat['name']} · {SITE['name']}",
        cat["blurb"],
        f"{SITE['url']}/category/{cat['slug']}/",
        root,
        body,
        active=f"category/{cat['slug']}/",
        posts=posts,
    )


def build_about(posts):
    root = "../"
    total = len(posts)
    body = f"""<article class="about">
  <div class="shell">
    <header class="about-head">
      {breadcrumbs([("Notes", root + "index.html"), ("About", None)])}
      <p class="eyebrow">About this site</p>
      <h1>A working notebook,<br><em>kept in public.</em></h1>
      <p class="about-lede">I write down the method after I have actually used it: the prompts, the numbers, and the parts that did not work.</p>
    </header>

    <div class="about-grid">
      <aside class="profile-card">
        <span class="profile-mark" aria-hidden="true">DK</span>
        <h2>{esc(SITE['author'])}</h2>
        <p class="profile-role">Researcher, educational counseling<br>Daegu, Korea</p>
        <dl class="profile-facts">
          <div><dt>PhD</dt><dd>Educational counseling · 2025</dd></div>
          <div><dt>Day job</dt><dd>Center for Teaching and Learning</dd></div>
          <div><dt>Writes about</dt><dd>Career psychology, statistics, AI tools</dd></div>
          <div><dt>Language</dt><dd>English (second) · Korean (first)</dd></div>
        </dl>
        <div class="profile-links">
          <a href="{root}rss.xml">{ICON['rss']} RSS feed</a>
          <a href="{esc(SITE['repo'])}" rel="noopener">GitHub</a>
        </div>
      </aside>

      <div class="about-body prose">
        <p class="about-first">I am {esc(SITE['author_full'])}, a researcher in educational counseling. I finished my PhD in
        August 2025 and now work at the Center for Teaching and Learning at a university in Daegu, Korea,
        where I study how students make career decisions and what teaching support actually helps them.</p>
        <p>This site is the English counterpart of a Korean blog I have kept for years. It collects five
        kinds of notes:</p>
        <ul>
          <li><strong>Statistics</strong>: the tests, tables, and sentences that social-science graduate
          students need, written the way I explain them to a student across a desk.</li>
          <li><strong>AI workflows</strong>: what a tool really does, checked against the vendor's own
          documentation and demo material, with prompts you can paste.</li>
          <li><strong>Psychology</strong>: counseling theory and supervision, and research on career
          psychology, written for practitioners.</li>
          <li><strong>Korea Travel</strong>: neighbourhood guides for visitors, with the exit, the hour,
          and the queue worked out in advance.</li>
          <li><strong>Korean Food</strong>: meals I paid for myself, with the menu, the prices, and what
          to order first.</li>
        </ul>
        <p>Two rules apply to everything here. Every tool claim is checked against primary sources, and
        anything I have not tested is labelled as documentation rather than experience. I do not run
        sponsored posts, and I do not inflate credentials: if a study is not mine, I link it instead of
        borrowing it.</p>
        <p>English is my second language, so the sentences are shorter than they would be in Korean, and
        that is fine by me. The point is the method. If something here is wrong, write to me and I will
        correct it in place, with a note at the bottom of the piece.</p>
      </div>
    </div>

    <section class="principles">
      <div class="section-title"><div class="title-group"><p class="eyebrow">How it is written</p><h2>Three rules I do not break</h2></div></div>
      <div class="principle-grid">
        <div class="principle"><span class="principle-n">01</span><h3>Primary sources first</h3><p>Every claim about a tool is checked against the vendor's announcement, help centre, or demo video. The link goes at the bottom of the note.</p></div>
        <div class="principle"><span class="principle-n">02</span><h3>Labelled, not blurred</h3><p>What I have used myself reads differently from what I have only read. Where a detail comes from documentation rather than experience, the note says so.</p></div>
        <div class="principle"><span class="principle-n">03</span><h3>Corrections in place</h3><p>No silent edits. A wrong claim is fixed where it stands, with a dated note at the end of the piece, so the archive stays trustworthy.</p></div>
      </div>
    </section>

    <section class="about-sections">
      <div class="section-title"><div class="title-group"><p class="eyebrow">The archive</p><h2>{total:02d} notes across {THREADS_WORD} threads</h2></div></div>
      <div class="thread-grid">{section_cards(root, posts)}</div>
    </section>

    <div class="about-sign">
      <p>{esc(SITE['author'])}, December 2026</p>
      <span class="sign-rule" aria-hidden="true"></span>
    </div>
  </div>
</article>
{subscribe_block(root)}"""

    jsonld = {
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "name": f"About · {SITE['name']}",
        "url": SITE["url"] + "/about/",
        "mainEntity": {
            "@type": "Person",
            "name": SITE["author"],
            "jobTitle": "Researcher in educational counseling",
            "url": SITE["url"] + "/about/",
        },
    }
    return page(
        f"About · {SITE['name']}",
        f"About {SITE['author']}: a researcher in educational counseling writing about statistics, AI workflows, psychology, Korean food, and travel.",
        SITE["url"] + "/about/",
        root,
        body,
        active="about/",
        jsonld=jsonld,
        posts=posts,
    )


def legal_page(title, description, path, crumb, root, eyebrow, headline, lede, meta, inner, posts):
    """Shared shell for the AdSense review pages (privacy, contact)."""
    body = f"""<article class="about">
  <div class="shell">
    <header class="about-head">
      {breadcrumbs([("Notes", root + "index.html"), (crumb, None)])}
      <p class="eyebrow">{esc(eyebrow)}</p>      <h1>{headline}</h1>
      <p class="about-lede">{lede}</p>
      <p class="legal-meta">{esc(meta)}</p>
    </header>
    <div class="about-body prose legal-body">
{inner}
    </div>
  </div>
</article>"""
    return page(
        f"{title} · {SITE['name']}",
        description,
        SITE["url"] + f"/{path}/",
        root,
        body,
        active=f"{path}/",
        posts=posts,
    )


def build_privacy(posts):
    root = "../"
    mail = SITE["contact_email"]
    inner = f"""      <h2>Who runs this site</h2>
      <p>{esc(SITE['name'])} is written, built, and paid for by Dr. Kim, a researcher in educational
      counseling in Daegu, Korea. Every question about personal information goes to one address:
      <a href="mailto:{mail}">{mail}</a>.</p>

      <h2>What the site does not collect</h2>
      <p>There are no reader accounts, no comment section, no newsletter, no contact form, and no
      tracking script beyond the page counter described below. Nothing here is sold or shared, and
      there is no retargeting pixel. There is also nothing to log into.</p>

      <h2>What is stored in your browser</h2>
      <p>The light or dark theme you picked is kept in your browser's local storage under the key
      <code>dkl-theme</code> and never leaves your device. Clear the site data in your browser and it
      is gone. The site sets no cookies of its own; the analytics and advertising cookies described
      below are set by Google.</p>

      <h2>Analytics</h2>
      <p>To know which notes are worth writing more of, page views are counted with Google Analytics
      4 (measurement id <code>{SITE['ga4_id']}</code>). It records the page you opened, how you
      arrived, the language and type of browser, the approximate country and city taken from a
      shortened IP address, and whether you scroll or click out. The data goes to Google and is read
      here only as totals; it is not used to identify you, and Google Signals and advertising
      personalisation are left off.</p>
      <ul>
        <li>Google Analytics sets the cookies <code>_ga</code> and
        <code>_ga_{SITE['ga4_id'].replace('-', '_').replace('G_', '')}</code> so a return visit is
        counted as the same browser. They expire after up to two years.</li>
        <li>Google's handling of this data is described at
        <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google
        uses information from sites that use its services</a>.</li>
        <li>You can block or delete the cookies in your browser, or install the
        <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out
        add-on</a>, and the site still works exactly the same.</li>
      </ul>
      <p>A second, lighter counter runs alongside it: Cloudflare Web Analytics, which records page
      views without cookies, without a fingerprint and without following anyone from site to site.
      It only counts visits and page load speed, and its data stays with Cloudflare.</p>

      <h2>Advertising</h2>
      <p>The site is supported by advertising served by Google AdSense. When ads are shown, Google
      and its partners may use cookies to serve ads based on your earlier visits to this site and to
      other sites, and may collect the technical information needed to deliver and measure them.</p>
      <ul>
        <li>Third-party vendors, including Google, use cookies to serve ads based on a user's prior
        visits to this website or other websites.</li>
        <li>Google's use of advertising cookies enables it and its partners to serve ads to you based
        on your visit to this site and/or other sites on the Internet.</li>
        <li>You can opt out of personalised advertising in
        <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>, and see
        the wider list of opt-outs at
        <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>.</li>
        <li>Where the law requires consent for advertising cookies, for example in the EEA and the
        United Kingdom, Google's consent message is shown before any advertising cookie is set, and
        the choice can be changed later on that message.</li>
        <li>The publisher record for this domain is published as
        <a href="{root}ads.txt">ads.txt</a>.</li>
      </ul>
      <p>No advertiser chooses what is written here: the site takes no sponsored posts and no paid
      links, so ads and notes stay separate.</p>

      <h2>Server logs</h2>
      <p>The site is hosted on GitHub Pages. Like any web host, GitHub records standard request
      information such as the page requested, the date and time, an approximate location derived from
      the IP address, and the browser's user agent, and keeps it for security and operations. GitHub
      handles that data under its own privacy statement. The domain's DNS is managed by Cloudflare,
      which processes the lookups needed to reach the site.</p>

      <h2>Email</h2>
      <p>If you write to <a href="mailto:{mail}">{mail}</a>, your address and the contents of the
      message are used for one purpose: to answer you, or to correct the page you wrote about. The
      mail sits in a Google mailbox, is not added to any list, and is not shared. Ask for an exchange
      to be deleted and it will be.</p>

      <h2>Your choices and rights</h2>
      <p>In practice the only personal data held here is the email you chose to send, plus the
      aggregate page views described above. You can ask what is held, ask for a correction, or ask
      for it to be deleted, and the answer comes within a few days. Readers in Korea, the European Union, the United Kingdom, and California have statutory
      rights to make those requests; the same three requests cover all of them.</p>

      <h2>Children</h2>
      <p>The notes are written for adults, students, and researchers. The site is not directed at
      children and does not knowingly collect information from them.</p>

      <h2>Changes to this policy</h2>
      <p>If what the site does changes, for example when advertising is switched on, this page is
      updated and the date at the top changes with it. Nothing here is rewritten quietly.</p>

      <p>Questions about any of this go to <a href="mailto:{mail}">{mail}</a>, or through the
      <a href="{root}contact/">contact page</a>.</p>"""
    return legal_page(
        "Privacy policy",
        "What Desk in Korea collects, what it deliberately does not, and how Google advertising "
        "cookies work once ads are switched on.",
        "privacy",
        "Privacy",
        root,
        "Privacy policy",
        "Privacy,<br><em>in plain words.</em>",
        "No accounts, no comments, no newsletter. The only personal information I ever see is what "
        "you choose to put in an email. Page views are counted with Google Analytics, and the "
        "analytics and ad cookies described below are set by Google rather than by this site.",
        "Last updated 13 December 2026",
        inner,
        posts,
    )


def build_contact(posts):
    root = "../"
    mail = SITE["contact_email"]
    inner = f"""      <h2>Corrections</h2>
      <p>Quote the sentence and give the page address. If the claim is wrong, it is fixed where it
      stands and a dated note is added at the end of the piece, so the correction stays visible.
      Corrections from the person who ran the study or built the tool are especially welcome.</p>

      <h2>Using, quoting, or teaching with a note</h2>
      <p>A short quotation with a link back needs no permission. For a full reprint, a translation,
      or a course pack, write first and say where it will appear and whether students pay for it.
      The answer is usually yes, with a link and the source line kept.</p>

      <h2>Questions about a method</h2>
      <p>Send the page you read, the shape of your data (how many observations, which variables, what
      you are trying to claim), and what you already tried. I answer what I can in an email, at no
      charge. I do not take paid statistical work or consulting through this address.</p>

      <h2>Advertising and sponsorship</h2>
      <p>There are no sponsored posts, no paid links, and no advertorials on this site, so a request
      for placement will not be answered as a placement. If you make a tool and want it covered, the
      way in is a primary source I can check: documentation, a demo, or a trial I can use myself. What
      gets written is still my decision, and a tool I have not used is labelled as documentation.</p>

      <h2>Counseling and emergencies</h2>
      <p>I cannot provide counseling, supervision, or crisis support by email, and this address is not
      monitored around the clock. If you are in danger, contact your local emergency number or a
      crisis line where you are. In Korea: 109 for the suicide prevention line, 119 for an ambulance,
      112 for the police.</p>

      <h2>Languages</h2>
      <p>Korean or English, either is fine. English replies will be shorter than Korean ones.</p>"""
    body_note = f"""      <div class="contact-card">
        <div>
          <p class="contact-label">Email</p>
          <a class="contact-mail" href="mailto:{mail}">{mail}</a>
        </div>
        <a class="btn btn--ink" href="mailto:{mail}?subject=Desk%20in%20Korea">Write an email {ICON['arrow']}</a>
      </div>
      <p class="contact-note">There is no contact form: a form needs a server that would log you, and
      there is none here. Replies usually take a few days.</p>"""
    body = f"""<article class="about">
  <div class="shell">
    <header class="about-head">
      {breadcrumbs([("Notes", root + "index.html"), ("Contact", None)])}
      <p class="eyebrow">The inbox</p>
      <h1>Write to<br><em>the desk.</em></h1>
      <p class="about-lede">One address, read by me. Corrections, permissions, and questions about a
      method all belong there.</p>
{body_note}
    </header>
    <div class="about-body prose legal-body">
{inner}
    </div>
  </div>
</article>"""
    return page(
        f"Contact · {SITE['name']}",
        "How to reach Desk in Korea: corrections, permissions, and questions about a method.",
        SITE["url"] + "/contact/",
        root,
        body,
        active="contact/",
        posts=posts,
    )


def build_404(posts):
    root = base_path()
    recent = "".join(
        f'<a class="error-link" href="{root}{p["path"]}"><span>{esc(CAT_BY_SLUG[p["category"]]["name"])}</span>{esc(p["title"])}</a>'
        for p in posts[:3]
    )
    body = f"""<section class="error">
  <div class="shell">
    <p class="eyebrow">Error 404</p>
    <p class="error-code" aria-hidden="true">404</p>
    <h1>This page is not in the notebook.</h1>
    <p class="error-lede">The link may have moved, or the note may never have existed. The archive has everything that does.</p>
    <div class="error-actions">
      <a class="btn btn--ink" href="{root}index.html">Back to all notes {ICON['arrow']}</a>
      <button class="btn btn--line" type="button" data-search-open>{ICON['search']} Search the archive</button>
    </div>
    <div class="error-recent"><p class="error-recent-label">Recent notes</p>{recent}</div>
  </div>
</section>"""
    return page("Page not found · " + SITE["name"], "Page not found.",
                SITE["url"] + "/404.html", root, body, posts=posts, noindex=True)


def build_rss(posts):
    now = dt.datetime.now(dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    def rfc822(d: dt.date) -> str:
        return dt.datetime(d.year, d.month, d.day, 9, 0, tzinfo=dt.timezone(dt.timedelta(hours=9))
                           ).astimezone(dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    items = []
    for p in posts[:FEED_LIMIT]:
        cat = CAT_BY_SLUG[p["category"]]
        items.append(
            f"""    <item>
      <title>{esc(p['title'])}</title>
      <link>{SITE['url']}/{p['path']}</link>
      <guid isPermaLink="true">{SITE['url']}/{p['path']}</guid>
      <pubDate>{rfc822(p['date'])}</pubDate>
      <category>{esc(cat['name'])}</category>
      <description>{esc(p['deck'])}</description>
    </item>"""
        )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{esc(SITE['name'])}</title>
    <link>{SITE['url']}/</link>
    <atom:link href="{SITE['url']}/rss.xml" rel="self" type="application/rss+xml"/>
    <description>{esc(SITE['short'])}</description>
    <language>en</language>
    <lastBuildDate>{now}</lastBuildDate>
    <generator>build.py</generator>
{chr(10).join(items)}
  </channel>
</rss>
"""


def build_sitemap(posts):
    urls = [
        (SITE["url"] + "/", dt.date.today(), "weekly", "1.0"),
        (SITE["url"] + "/about/", dt.date.today(), "monthly", "0.5"),
        (SITE["url"] + "/contact/", dt.date.today(), "yearly", "0.3"),
        (SITE["url"] + "/privacy/", dt.date.today(), "yearly", "0.3"),
    ]
    # Hand-built standalone pages kept in static/ (copied verbatim by copy_static()).
    for rel in sorted(p.parent.relative_to(ROOT / "static").as_posix()
                      for p in (ROOT / "static").rglob("index.html")):
        urls.append((f"{SITE['url']}/{rel}/", dt.date.today(), "monthly", "0.7"))
    for c in CATEGORIES:
        urls.append((f"{SITE['url']}/category/{c['slug']}/", dt.date.today(), "weekly", "0.6"))
    for p in posts:
        urls.append((f"{SITE['url']}/{p['path']}", p["updated"] or p["date"], "monthly", "0.9"))
    rows = "".join(
        f"  <url><loc>{esc(u)}</loc><lastmod>{iso_date(d)}</lastmod>"
        f"<changefreq>{f}</changefreq><priority>{pr}</priority></url>\n"
        for u, d, f, pr in urls
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + rows + "</urlset>\n")


def build_robots():
    return f"""# {SITE['name']}
User-agent: *
Allow: /

Sitemap: {SITE['url']}/sitemap.xml
"""


def build_ads_txt():
    client = SITE["adsense_client"]
    if client:
        pub = client.replace("ca-", "")
        return f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n"
    return """# Google AdSense — ads.txt placeholder.
# 1. Point deskinkorea.com at GitHub Pages (docs/CNAME) and approve the site in AdSense.
# 2. Put the publisher id (ca-pub-...) into SITE['adsense_client'] in build.py.
# 3. Rebuild: this file then writes the real record:
#    google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
"""


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#14130F"/>
  <rect x="0.75" y="0.75" width="62.5" height="62.5" rx="13.4" fill="none" stroke="#E8B511" stroke-opacity=".55" stroke-width="1.5"/>
  <text x="31" y="45" font-family="Georgia,'Times New Roman',serif" font-size="36" font-weight="600" fill="#FAF7F0" text-anchor="middle">D</text>
  <rect x="44" y="17" width="6" height="2.2" rx="1" fill="#E8B511"/>
</svg>
"""

OG_DEFAULT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630">
  <rect width="1200" height="630" fill="#FAF7F0"/>
  <rect x="0" y="0" width="1200" height="6" fill="#E8B511"/>
  <text x="80" y="250" font-family="Georgia,serif" font-size="76" font-weight="700" fill="#17161A">Desk in Korea</text>
  <text x="80" y="320" font-family="Helvetica,Arial,sans-serif" font-size="26" fill="#6F6858">Statistics · AI workflows · Psychology</text>
</svg>
"""


# --------------------------------------------------------------------------
# Write
# --------------------------------------------------------------------------
def write(rel_path: str, text: str):
    path = OUT / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def copy_assets():
    target = OUT / "assets"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT / "assets", target, ignore=shutil.ignore_patterns(".DS_Store"))


def copy_static():
    """Copy static/ verbatim into the build: standalone pages that do not use
    the blog shell (the prompt library at /prompts/ and /ko/prompts/)."""
    src = ROOT / "static"
    if src.exists():
        shutil.copytree(src, OUT, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".DS_Store"))


def markdown_docs():
    return f"""# {SITE['name']}

English notes on social-science statistics, AI workflows, psychology, Korean food, and travel.
Live site: {SITE['url']}/

## Build

    pip install markdown
    python3 build.py

Output lands in `docs/`, which GitHub Pages serves from the `main` branch
(Settings → Pages → Source: Deploy from a branch → `main` / `/docs`).

## Add a post

1. Create `posts/your-slug.md` with front matter:

```
---
title: "A title that says what the piece delivers"
slug: your-slug
deck: "One or two sentences for cards, search results, and the RSS feed."
category: ai-workflows     # ai-workflows | statistics | psychology | korea-travel | korean-food
date: 2026-12-20
image: assets/img/og-your-piece.png      # 1200×630 social card
cover: assets/img/cover-your-piece.png   # 1200×750 article/card cover
cover_alt: "What the cover shows"
hero: assets/img/fig-your-figure.png
image_alt: "What the figure shows"
tags: tag one, tag two
---
```

2. Write the body in Markdown. `h2` sections are auto-numbered, listed in the
   sticky "On this page" rail, and highlighted as you scroll. Fenced code blocks
   get a label and a copy button; `text` blocks render as prompt templates.
3. Styling components available in Markdown:

```
::: note Optional title
A callout. `note`, `tip`, `warning`, `source` variants exist.
:::
```

4. Reference images with `{{{{ROOT}}}}assets/img/...` so the same path works from
   `/` and from `/posts/<slug>/`.
5. Run `python3 build.py`.

## Layout

    posts/            Markdown sources
    assets/           css, js, fonts, images (copied verbatim into the build)
    tools/            figure/cover renderer (HTML/CSS → PNG, headless Chromium)
    docs/             generated site (GitHub Pages serves this)

## SEO / monetisation switches

`build.py` → `SITE`: set `gsc_verification` (Search Console HTML tag) and
`adsense_client` (`ca-pub-...`). The AdSense script, `ads.txt` record, sitemap,
RSS, canonical URLs, OpenGraph/Twitter cards, and JSON-LD Article schema are all
generated from that one dictionary. When a custom domain is connected, change
`SITE['url']` and rebuild.

## Deploy

GitHub Pages serves `docs/` as-is. To use Cloudflare Pages instead, point it at
this repository with build command `python3 build.py` and output directory
`docs`, then attach the custom domain there.
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--serve", action="store_true")
    args = parser.parse_args()

    posts = load_posts()
    if OUT.exists():
        for child in OUT.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    OUT.mkdir(parents=True, exist_ok=True)

    write("index.html", build_home(posts))
    for post in posts:
        write(f"{post['path']}index.html", build_post(post, posts))
    for cat in CATEGORIES:
        write(f"category/{cat['slug']}/index.html", build_category(cat, posts))
    write("about/index.html", build_about(posts))
    write("privacy/index.html", build_privacy(posts))
    write("contact/index.html", build_contact(posts))
    write("404.html", build_404(posts))
    write("rss.xml", build_rss(posts))
    write("sitemap.xml", build_sitemap(posts))
    write("robots.txt", build_robots())
    write("ads.txt", build_ads_txt())
    write("CNAME", SITE["domain"] + "\n")
    write(".nojekyll", "")
    copy_assets()
    copy_static()
    # Written after copy_assets(), which wipes and re-copies docs/assets.
    write("assets/img/favicon.svg", FAVICON)
    (OUT / "assets" / "img" / "og-default.svg").write_text(OG_DEFAULT, encoding="utf-8")

    pages = sum(1 for _ in OUT.rglob("*.html"))
    print(f"built {pages} html pages, {len(posts)} posts → {OUT}")
    for p in posts:
        print(f"  /{p['path']}  {p['date']}  {p['reading']} min")

    if args.serve:
        import http.server
        import functools
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("serving http://localhost:8000")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()


if __name__ == "__main__":
    main()
