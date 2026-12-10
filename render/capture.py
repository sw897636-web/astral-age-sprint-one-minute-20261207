"""Capture frames for Astral Age Sprint by driving render/animation.html
in headless Chromium via Playwright, one deterministic screenshot per frame.
Usage: python3 capture.py [fps] [duration] [out_dir]
"""
import os
import sys

FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 24
DURATION = float(sys.argv[2]) if len(sys.argv) > 2 else 50.0
OUT = sys.argv[3] if len(sys.argv) > 3 else "frames_tmp"

HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)), "animation.html")
N = int(FPS * DURATION)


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
        for i in range(N):
            t = i / FPS
            page.evaluate("window.render(%f)" % t)
            page.screenshot(
                path=os.path.join(OUT, "frame-%04d.jpg" % i),
                type="jpeg",
                quality=92,
            )
            if i % 100 == 0:
                print("frame %d/%d t=%.2f" % (i, N, t), flush=True)
        browser.close()
    print("done: %d frames in %s" % (N, OUT))


if __name__ == "__main__":
    main()
