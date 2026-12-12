"""Live check for the Google Maps embed in the place card.

Run:  python3 tools/verify_embed.py
Writes screenshots to downloads/blog/rully-embed-verify/ and prints a report.
"""
import pathlib
import sys
from playwright.sync_api import sync_playwright

URL = "https://kimhg0000.github.io/drkim-lab/posts/food-06-cafe-rully-organic-hwanggeum/?v=verify"
OUT = pathlib.Path(__file__).resolve().parent.parent.parent / "downloads/blog/rully-embed-verify"
OUT.mkdir(parents=True, exist_ok=True)

CASES = [
    ("desktop-light", {"width": 1280, "height": 900}, "light"),
    ("desktop-dark", {"width": 1280, "height": 900}, "dark"),
    ("mobile-light", {"width": 390, "height": 844}, "light"),
    ("mobile-dark", {"width": 390, "height": 844}, "dark"),
]


def run():
    report = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, viewport, theme in CASES:
            ctx = browser.new_context(viewport=viewport, device_scale_factor=2,
                                      color_scheme=theme,
                                      user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                                  "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
                                                  "Mobile/15E148 Safari/604.1") if viewport["width"] < 600 else None)
            page = ctx.new_page()
            errors, failed = [], []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))
            page.goto(URL, wait_until="load", timeout=60000)
            page.evaluate("t => document.documentElement.setAttribute('data-theme', t)", theme)
            card = page.locator(".naver-place")
            card.scroll_into_view_if_needed()
            page.wait_for_timeout(6000)  # lazy iframe + tiles
            frame = next((f for f in page.frames if "google.com/maps" in (f.url or "")), None)
            info = {"case": name, "theme": theme,
                    "viewport": f'{viewport["width"]}x{viewport["height"]}'}
            box = page.evaluate("""() => {
              const w = document.querySelector('.place-embed');
              const f = document.querySelector('.place-embed-frame');
              const r = f.getBoundingClientRect();
              return {wrapH: Math.round(w.getBoundingClientRect().height),
                      frameH: Math.round(r.height), frameW: Math.round(r.width),
                      docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth};
            }""")
            info.update(box)
            if frame:
                try:
                    info["frame_url"] = frame.url
                    info["tiles"] = frame.evaluate(
                        """() => {
                          const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth > 0).length;
                          const canvas = document.querySelectorAll('canvas').length;
                          const marker = document.querySelectorAll('[aria-label*="지도"], [title*="지도"]').length;
                          const name = document.body ? document.body.innerText.slice(0, 120) : '';
                          return {loadedImages: imgs, canvases: canvas, mapRegions: marker, text: name};
                        }""")
                except Exception as exc:  # noqa: BLE001
                    info["frame_error"] = repr(exc)
            else:
                info["frame_error"] = "no google maps frame"
            info["console_errors"] = errors[:5]
            info["failed_requests"] = failed[:5]
            shot = OUT / f"live-google-map-card-{name}.png"
            card.screenshot(path=str(shot))
            info["screenshot"] = str(shot)
            report.append(info)
            ctx.close()
        browser.close()
    for r in report:
        print(r)
    return report


if __name__ == "__main__":
    sys.exit(0 if run() else 1)
