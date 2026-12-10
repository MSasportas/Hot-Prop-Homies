"""Screenshot-backed check that the "Probation · <rule>" tag renders on a pick card at phone widths."""
import functools
import http.server
import os
import threading
import unittest

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FIXTURE = os.path.join(ROOT, "sports", "nba", "tests", "fixtures", "probation_slate.json")
SHOT_DIR = os.environ.get("PROBATION_SHOT_DIR")
PHONE_WIDTHS = (380, 320)
PAGE_OVERFLOW_WIDTH = 380
PHONE_HEIGHT = 900
SHOWN_TAG = "on trial"
TAGS = ("NP1", "q24")
SLATE_URL_GLOB = "**/sports/nba/data/slate.json*"
SPORT_KEY = "pc_sport"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@unittest.skipUnless(sync_playwright, "playwright not installed")
class ProbationTag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(QuietHandler, directory=ROOT)
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = "http://127.0.0.1:%d/index.html" % cls.server.server_address[1]
        cls.pw = sync_playwright().start()
        try:
            cls.browser = cls.pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        except Exception as exc:
            cls.pw.stop()
            cls.server.shutdown()
            raise unittest.SkipTest("chromium not available: %s" % exc)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown()

    def check_width(self, width):
        page = self.browser.new_page(viewport={"width": width, "height": PHONE_HEIGHT})
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.add_init_script("localStorage.setItem('%s', 'nba')" % SPORT_KEY)
        page.route(SLATE_URL_GLOB, lambda route: route.fulfill(path=FIXTURE, content_type="application/json"))
        page.goto(self.url)
        page.wait_for_selector(".sp-rule")
        shown = [t.strip().lower() for t in page.locator(".sp-rule").all_inner_texts()]
        self.assertEqual(shown, [SHOWN_TAG] * len(TAGS), "tag text at %dpx" % width)
        codes = page.locator(".sp-rule").evaluate_all("(els) => els.map((e) => e.getAttribute('data-rule'))")
        self.assertEqual(sorted(codes), sorted(TAGS), "rule codes at %dpx" % width)
        self.assertNotRegex(page.inner_text("#app"), r"NP1|q24|Probation", "an internal code is on screen at %dpx" % width)
        for el in page.locator(".sp-rule").all():
            self.assertTrue(el.is_visible())
            self.assertLessEqual(el.bounding_box()["x"] + el.bounding_box()["width"], width, "tag clipped at %dpx" % width)
        if width >= PAGE_OVERFLOW_WIDTH:
            overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            self.assertLessEqual(overflow, 0, "horizontal overflow at %dpx" % width)
        if SHOT_DIR:
            page.screenshot(path=os.path.join(SHOT_DIR, "probation_%d.png" % width))
        page.close()
        real_errors = [e for e in errors if "Failed to load resource" not in e]
        self.assertEqual(real_errors, [], "console errors at %dpx" % width)

    def test_tag_renders_for_np1_and_q24_at_phone_widths(self):
        for width in PHONE_WIDTHS:
            with self.subTest(width=width):
                self.check_width(width)


if __name__ == "__main__":
    unittest.main()
