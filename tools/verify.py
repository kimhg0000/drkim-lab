#!/usr/bin/env python3
"""QA pass over the built site: real Chromium, desktop + phone, light + dark.

    python3 tools/verify.py            # local docs/ build
    python3 tools/verify.py --live     # the GitHub Pages URL

Checks overflow, images, links, filter, search, theme, TOC and copy buttons;
writes screenshots to ../qa-drkim-lab/ and exits non-zero on failure.
"""

import argparse
import functools
import http.server
import json
import pathlib
import socketserver
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SHOTS = ROOT.parent / "qa-drkim-lab"
LIVE = "https://deskinkorea.com"

PAGES = [
    ("home", "/"),
    ("post-gemini", "/posts/gemini-notebook-5-prompts/"),
    ("post-nano", "/posts/nano-banana-3-prompt-formula/"),
    ("category-ai", "/category/ai-workflows/"),
    ("category-stats", "/category/statistics/"),
    ("about", "/about/"),
    ("privacy", "/privacy/"),
    ("contact", "/contact/"),
    ("404", "/404.html"),
]
VIEWPORTS = [("desktop", 1280, 800), ("mobile", 390, 844)]


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves docs/ at the site root, the way the custom domain does."""

    def log_message(self, *a, **k):
        pass


def serve():
    handler = functools.partial(Handler, directory=str(DOCS))
    httpd = Server(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def check(cond, label, problems):
    if cond:
        print(f"  ok   {label}")
    else:
        print(f"  FAIL {label}")
        problems.append(label)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()

    SHOTS.mkdir(exist_ok=True)
    base = LIVE if args.live else None
    httpd = None if args.live else serve()
    if not args.live:
        base = f"http://127.0.0.1:{httpd.server_address[1]}"
    print(f"target: {base}")

    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for label, width, height in VIEWPORTS:
            for theme in ("light", "dark"):
                ctx = browser.new_context(
                    viewport={"width": width, "height": height},
                    device_scale_factor=2,
                    color_scheme=theme,
                    permissions=["clipboard-read", "clipboard-write"],
                )
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))

                for name, path in PAGES:
                    page.goto(base + path, wait_until="networkidle")
                    page.wait_for_timeout(200)
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(500)
                    page.evaluate("window.scrollTo(0, 0)")
                    page.wait_for_timeout(250)
                    if theme == "dark":
                        page.evaluate("document.documentElement.setAttribute('data-theme','dark')")
                        page.wait_for_timeout(120)
                    tag = f"{label}-{theme}-{name}"
                    page.screenshot(path=str(SHOTS / f"{tag}.png"), full_page=False)
                    if name in ("home", "post-gemini", "about", "privacy", "contact"):
                        page.screenshot(path=str(SHOTS / f"{tag}-full.png"), full_page=True)

                    overflow = page.evaluate(
                        "Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - window.innerWidth")
                    check(overflow <= 1, f"{tag}: no horizontal overflow ({overflow}px)", problems)

                    broken = page.evaluate(
                        "Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.currentSrc||i.src)")
                    check(not broken, f"{tag}: all images load {broken}", problems)

                    if name in ("home", "post-gemini", "about", "privacy", "contact"):
                        empty_links = page.evaluate(
                            "Array.from(document.querySelectorAll('a[href]')).filter(a=>{const h=a.getAttribute('href');return !h||h==='#'}).length")
                        check(empty_links == 0, f"{tag}: no empty links ({empty_links})", problems)

                    font = page.evaluate("getComputedStyle(document.querySelector('body')).fontFamily")
                    check("Newsreader" in font, f"{tag}: serif font resolved", problems)

                # --- home interactions
                page.goto(base + "/", wait_until="networkidle")
                if theme == "dark":
                    page.evaluate("document.documentElement.setAttribute('data-theme','dark')")
                if page.locator("[data-filter='statistics']").count():
                    page.click("[data-filter='statistics']")
                    page.wait_for_timeout(250)
                    shown = page.evaluate(
                        "Array.from(document.querySelectorAll('#cards .card'))"
                        ".filter(c=>!c.classList.contains('is-hidden')).map(c=>c.dataset.cat)")
                    check(shown and all(k == "statistics" for k in shown),
                          f"{label}-{theme} home: Statistics filter shows only statistics ({shown})",
                          problems)
                    page.fill("#filter-q", "zzzznothing")
                    page.wait_for_timeout(250)
                    check(page.locator("#empty-state").is_visible(),
                          f"{label}-{theme} home: empty state visible", problems)
                    page.fill("#filter-q", "")
                    page.click("[data-filter='all']")
                    page.wait_for_timeout(200)
                    visible = page.evaluate(
                        "Array.from(document.querySelectorAll('#cards .card')).filter(c=>!c.classList.contains('is-hidden')).length")
                    check(visible >= 2, f"{label}-{theme} home: All restores cards ({visible})", problems)
                if page.locator("#filter-q").count():
                    page.fill("#filter-q", "banana")
                    page.wait_for_timeout(250)
                    visible = page.evaluate(
                        "Array.from(document.querySelectorAll('#cards .card')).filter(c=>!c.classList.contains('is-hidden')).length")
                    check(visible == 1, f"{label}-{theme} home: quick filter 'banana' -> 1 card (got {visible})", problems)
                    page.fill("#filter-q", "")

                page.click("[data-search-open]")
                page.wait_for_timeout(200)
                check(page.locator("#search").is_visible(), f"{label}-{theme}: search overlay opens", problems)
                page.fill("#search-input", "prompt")
                page.wait_for_timeout(200)
                rows = page.locator(".search-row").count()
                check(rows >= 1, f"{label}-{theme}: search finds results ({rows})", problems)
                page.screenshot(path=str(SHOTS / f"{label}-{theme}-search.png"))
                page.keyboard.press("Escape")
                page.wait_for_timeout(150)

                page.click("[data-theme-toggle]")
                page.wait_for_timeout(150)
                now = page.evaluate("document.documentElement.getAttribute('data-theme')")
                check(now == ("light" if theme == "dark" else "dark"),
                      f"{label}-{theme}: theme toggle flips to {now}", problems)
                page.click("[data-theme-toggle]")

                # --- article interactions
                page.goto(base + "/posts/gemini-notebook-5-prompts/", wait_until="networkidle")
                page.evaluate("window.scrollTo(0, 1400)")
                page.wait_for_timeout(350)
                if label == "desktop":
                    active = page.locator(".toc-rail .toc-list li.is-active").count()
                    check(active == 1, f"{label}: TOC scroll-spy highlights one section ({active})", problems)
                page.click(".code-block .copy")
                page.wait_for_timeout(250)
                state = page.get_attribute(".code-block .copy", "data-state")
                check(state == "copied", f"{label}: copy button marks copied ({state})", problems)
                clip = page.evaluate("navigator.clipboard.readText()")
                check(len(clip) > 10, f"{label}: clipboard holds the prompt ({len(clip)} chars)", problems)
                page.evaluate("window.scrollTo(0,0)")
                page.wait_for_timeout(300)
                prog = page.evaluate("document.getElementById('progress').style.width")
                check(prog.strip() in ("0%", "0.00%", ""), f"{label}: progress resets at top ({prog})", problems)

                page.screenshot(path=str(SHOTS / f"{label}-{theme}-post-top.png"))
                if label == "desktop":
                    page.evaluate("window.scrollTo(0, 1800)")
                    page.wait_for_timeout(300)
                    page.screenshot(path=str(SHOTS / f"{label}-{theme}-post-body.png"))

                check(not errors, f"{label}-{theme}: no console errors {errors[:3]}", problems)
                ctx.close()

        # mobile TOC + menu behaviour
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        page = ctx.new_page()
        page.goto(base + "/posts/nano-banana-3-prompt-formula/", wait_until="networkidle")
        check(page.locator(".toc-mobile").is_visible(), "mobile: collapsible TOC visible", problems)
        check(not page.locator(".toc-rail").is_visible(), "mobile: rail TOC hidden", problems)
        page.click(".toc-mobile summary")
        page.wait_for_timeout(200)
        page.screenshot(path=str(SHOTS / "mobile-toc-open.png"))
        check(page.locator(".toc-mobile[open]").count() == 1, "mobile: TOC opens", problems)
        ctx.close()
        browser.close()

    print()
    if problems:
        print(f"{len(problems)} problem(s):")
        for pr in problems:
            print(" -", pr)
        sys.exit(1)
    print("all checks passed; screenshots in", SHOTS)


if __name__ == "__main__":
    main()
