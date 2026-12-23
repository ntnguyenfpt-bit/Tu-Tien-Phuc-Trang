"""Local measurement only. Run with the same browser, screen size and hardware for both files."""

import argparse
import json
import os
import statistics
from pathlib import Path

from playwright.sync_api import sync_playwright

DEFAULT = Path(__file__).resolve().parents[1] / "index.html"


def measure(browser, path):
    page = browser.new_page(offline=True, viewport={"width": 1440, "height": 900})
    try:
        page.goto(path.resolve().as_uri() + "#M")
        page.locator("#cM001").wait_for()
        return page.evaluate("""async () => {
            const twoFrames = () => new Promise(resolve =>
                requestAnimationFrame(() => requestAnimationFrame(resolve)));
            const tab = key => document.querySelector('#tabs [data-v="' + key + '"]').click();
            const samples = [];
            for (let run = 0; run < 9; run++) {
                tab('M');
                await twoFrames();
                const start = performance.now();
                tab('U');
                const handler = performance.now() - start;
                await twoFrames();
                if (run >= 2) samples.push([handler, performance.now() - start]);
            }
            return {
                count: document.getElementById('count').textContent,
                cards: document.querySelectorAll('#grid .card').length,
                elements: document.querySelectorAll('#grid *').length,
                samples_ms: samples
            };
        }""")
    finally:
        page.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", nargs="*", type=Path, default=[DEFAULT])
    args = parser.parse_args()
    with sync_playwright() as driver:
        channel = os.getenv("BROWSER_CHANNEL")
        browser = (
            driver.firefox.launch()
            if channel == "firefox"
            else driver.chromium.launch(channel=channel or None)
        )
        for path in args.pages:
            stats = measure(browser, path)
            handler, two_frames = zip(*stats["samples_ms"])
            print(
                json.dumps(
                    {
                        "file": str(path),
                        "browser": browser.version,
                        "median_handler_ms": round(statistics.median(handler), 2),
                        "median_two_frames_ms": round(statistics.median(two_frames), 2),
                        **stats,
                    },
                    ensure_ascii=True,
                )
            )
        browser.close()


if __name__ == "__main__":
    main()
