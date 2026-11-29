
from __future__ import annotations

import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parents[1]
OUT = Path("/tmp/qa-co2atlas")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8601
BASE = f"http://localhost:{PORT}"

PAGES = [
    ("overview", "/", 5200),
    ("map", "/map", 5600),
    ("emitters", "/emitters", 4600),
    ("per_capita", "/per_capita", 4600),
    ("mix", "/mix", 4600),
    ("climate", "/climate", 4600),
    ("country", "/country", 4600),
]


def shot(page, url: str, wait_ms: int) -> Path:
    page.goto(BASE + url, wait_until="networkidle")
    time.sleep(wait_ms / 1000)
    name = url.strip("/").replace("/", "_") or "overview"
    path = OUT / f"{name}.png"
    page.screenshot(path=str(path), full_page=False)
    return path


def main() -> None:
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900},
                                color_scheme="dark")
        for name, url, wait in PAGES:
            path = shot(page, url, wait)
            print(f"capture {name}: {path}")

        
        page.goto(BASE + "/", wait_until="networkidle")
        time.sleep(5.2)
        page.screenshot(path=str(REPO / "docs" / "screenshot.png"), full_page=True)
        print("docs/screenshot.png remplacé (pleine page)")
        browser.close()


if __name__ == "__main__":
    main()
