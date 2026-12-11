#!/usr/bin/env python3
"""QA pass against the deployed site (HTTP, rendering, mobile width, copy button).

    python3 tools/live-verify.py                       # the live base URL from build.py
    python3 tools/live-verify.py https://example.com/  # any deployed base

Checks HTTP status for every page and asset class, then renders the home and both
posts at 390x844 and 1280x800: horizontal overflow, images loaded, webfonts, the
code-block Copy button actually putting the code on the clipboard.
Screenshots land in ../qa-live/.
"""

import sys
import pathlib
import urllib.parse

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = ROOT.parent / "qa-live"

PATHS = [
    ("home", ""),
    ("post-gemini", "posts/gemini-notebook-5-prompts/"),
    ("post-nano", "posts/nano-banana-3-prompt-formula/"),
    ("category-ai", "category/ai-workflows/"),
    ("about", "about/"),
    ("rss", "rss.xml"),
    ("sitemap", "sitemap.xml"),
    ("robots", "robots.txt"),
    ("ads", "ads.txt"),
    ("favicon", "assets/img/favicon.svg"),
    ("css", "assets/css/site.css"),
    ("js", "assets/js/site.js"),
    ("404", "404.html"),
]
VIEWPORTS = [("mobile", 390, 844), ("desktop", 1280, 800)]
RENDER = ["home", "post-gemini", "post-nano"]


def default_base() -> str:
    import re
    text = (ROOT / "build.py").read_text(encoding="utf-8")
    url = re.search(r'"url":\s*"([^"]+)"', text).group(1)
    return url.rstrip("/") + "/"


def main() -> int:
    base = (sys.argv[1] if len(sys.argv) > 1 else default_base()).rstrip("/") + "/"
    SHOTS.mkdir(exist_ok=True)
    failures = []
    print(f"live base: {base}")

    import urllib.request
    for name, path in PATHS:
        url = urllib.parse.urljoin(base, path)
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                code, size = r.status, len(r.read())
        except urllib.error.HTTPError as e:
            code, size = e.code, 0
        except Exception as e:  # network
            code, size = "ERR", 0
            failures.append(f"{name}: {e}")
        print(f"  {code}  {size:>8,}  {url}")
        if code != 200:
            failures.append(f"{name}: HTTP {code} {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for label, width, height in VIEWPORTS:
            ctx = browser.new_context(
                viewport={"width": width, "height": height},
                device_scale_factor=2,
                permissions=["clipboard-read", "clipboard-write"],
            )
            for name in RENDER:
                path = dict(PATHS)[name]
                url = urllib.parse.urljoin(base, path)
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                resp = page.goto(url, wait_until="load")
                page.wait_for_timeout(400)
                page.evaluate("""() => { document.querySelectorAll('img').forEach(img => {
                    img.loading = 'eager';
                    const s = img.src; img.removeAttribute('src'); img.src = s;
                }); }""")
                try:
                    page.wait_for_function(
                        "() => [...document.images].every(i => i.complete && i.naturalWidth > 0)",
                        timeout=10000)
                except Exception:
                    pass
                report = page.evaluate("""() => {
                  const doc = document.documentElement;
                  const vw = doc.clientWidth;
                  const bad = [...document.querySelectorAll('body *')]
                    .filter(e => {
                      const r = e.getBoundingClientRect();
                      if (r.width === 0 && r.height === 0) return false;
                      return r.right > vw + 1 || r.left < -1;
                    })
                    .filter(e => !e.closest('.table-wrap, pre, .nav'))
                    .slice(0, 6)
                    .map(e => (e.tagName + '.' + (e.className || '')).slice(0, 48));
                  const imgs = [...document.images].map(i => ({src: i.currentSrc.split('/').pop(), ok: i.naturalWidth > 0}));
                  return {scrollW: doc.scrollWidth, clientW: vw,
                          overflow: doc.scrollWidth > vw + 1, bad, imgs,
                          h1: (document.querySelector('h1') || {}).textContent || '',
                          fontSerif: document.fonts.check('600 30px Newsreader'),
                          fontSans: document.fonts.check('400 14px Inter')};
                }""")
                page.screenshot(path=str(SHOTS / f"{name}-{label}.png"), full_page=True)
                status = "ok"
                if report["overflow"]:
                    failures.append(f"{name}/{label}: overflow {report['scrollW']}>{report['clientW']}")
                    status = "OVERFLOW"
                if report["bad"]:
                    failures.append(f"{name}/{label}: past viewport {report['bad']}")
                broken = [i for i in report["imgs"] if not i["ok"]]
                if broken:
                    failures.append(f"{name}/{label}: broken images {broken}")
                if resp is None or resp.status >= 400:
                    failures.append(f"{name}/{label}: HTTP {resp.status if resp else '-'}")
                noise = [e for e in errors if "Failed to load resource" not in e]
                if noise:
                    failures.append(f"{name}/{label}: console {noise[:3]}")
                print(f"{label:8s} {name:14s} {resp.status if resp else '-':>3} "
                      f"overflow={report['overflow']} imgs={len(report['imgs'])} "
                      f"serif={report['fontSerif']} sans={report['fontSans']} {status}")
                page.close()

            for name in ["post-gemini", "post-nano"]:
                url = urllib.parse.urljoin(base, dict(PATHS)[name])
                page = ctx.new_page()
                page.goto(url, wait_until="load")
                page.wait_for_timeout(300)
                btn = page.locator(".code-block .copy").first
                before = btn.inner_text()
                btn.click()
                page.wait_for_timeout(400)
                after = btn.inner_text()
                copied = page.evaluate("() => navigator.clipboard.readText()")
                expected = page.evaluate("() => document.querySelector('.code-block code').innerText")
                ok = after.strip().lower() == "copied" and copied.strip() == expected.strip()
                print(f"{label:8s} copy-{name:14s} {before!r}->{after!r} match={copied.strip()==expected.strip()}")
                if not ok:
                    failures.append(f"{name}/{label}: copy button (after={after!r})")
                page.screenshot(path=str(SHOTS / f"copied-{name}-{label}.png"))
                page.close()
            ctx.close()
        browser.close()

    print("\n--- failures ---" if failures else "\nall live checks passed")
    for f in failures:
        print(" !", f)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
