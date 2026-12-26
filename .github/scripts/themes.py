"""Smoke-test the built invitation on a phone and a desktop viewport."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright


def verify(page, url):
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(url) else r.abort())
    for theme in ("paper-letter", "garden-film", "midnight-ceremony",
                  "rose-atelier", "coastal-postcard", "modern-vow"):
        page.goto(url + "?theme=" + theme)
        page.locator("main." + theme.split("-")[0] + "-body").wait_for()
        page.wait_for_function("id => document.documentElement.dataset.theme === id", arg=theme)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), theme
    page.goto(url + "?theme=not-a-theme")
    page.locator("main.modern-body").wait_for()
    page.locator(".wedding-theme-trigger").click()
    cards = page.locator(".wedding-theme-card")
    cards.first.wait_for()
    assert cards.count() == 6
    cards.first.click()
    page.locator("main.paper-body").wait_for()
    page.goto(url)
    page.locator("main.paper-body").wait_for()
    assert not errors, errors


def main():
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="dist")) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(channel="chrome")
                for width in (360, 1366):
                    page = browser.new_page(viewport={"width": width, "height": 850}, reduced_motion="reduce")
                    verify(page, f"http://127.0.0.1:{server.server_port}/")
                    page.close()
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
