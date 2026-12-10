"""Render one frame per keyframe sample time, for visual checking."""
import os
import sys

TIMES = [3.125, 9.375, 15.625, 21.875, 28.125, 34.375, 40.625, 46.875]
OUT = "/tmp/shot_samples"
HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)), "animation.html")


def main():
    from playwright.sync_api import sync_playwright

    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell",
            args=["--no-sandbox", "--disable-gpu", "--hide-scrollbars"],
        )
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto("file://" + HTML)
        page.wait_for_timeout(800)
        for k, t in enumerate(TIMES):
            page.evaluate("window.render(%f)" % t)
            page.screenshot(path=os.path.join(OUT, "sample-%d.jpg" % k), type="jpeg", quality=88)
            print("sample %d t=%.3f" % (k, t), flush=True)
        browser.close()
    print("done")


if __name__ == "__main__":
    main()
