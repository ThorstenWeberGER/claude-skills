"""Render the plugin banners: docs/<plugin>-banner.html to docs/<plugin>-banner.png.

Run from the repo root or docs/, for all banners or one:

    python docs/render_banner.py
    python docs/render_banner.py linkedin-posts

Needs Playwright (`pip install playwright && playwright install chromium`);
falls back to the machine's own Chrome if the bundled Chromium is missing.
Set CHROMIUM_PATH to point it at any other Chromium binary.
Output is 2400x840 (1200x420 CSS px at 2x) - sharp at README width on a
high-DPI screen.
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

DOCS = Path(__file__).parent
WIDTH, HEIGHT, SCALE = 1200, 420, 2


PLUGINS = ["get-it-done", "linkedin-posts", "improve-skill-in-rounds"]


def main() -> None:
    import sys
    for name in sys.argv[1:] or PLUGINS:
        render(name)


def render(name: str) -> None:
    src = (DOCS / f"{name}-banner.html").resolve()
    out = DOCS / f"{name}-banner.png"
    with sync_playwright() as p:
        if os.environ.get("CHROMIUM_PATH"):
            browser = p.chromium.launch(executable_path=os.environ["CHROMIUM_PATH"])
        else:
            try:
                browser = p.chromium.launch()
            except Exception:
                browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(
            viewport={"width": WIDTH, "height": HEIGHT},
            device_scale_factor=SCALE,
        )
        page.goto(src.as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(800)
        page.screenshot(path=str(out))
        browser.close()
    print(f"Wrote {out} ({WIDTH * SCALE}x{HEIGHT * SCALE})")


if __name__ == "__main__":
    main()
