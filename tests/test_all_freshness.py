"""All view: each pick's freshness comes from its own sport's slate. A quiet NBA slate with an old generated_at must not hide the NHL pick's Hard Rock link,
and an expired slate shows no picks and no links. A single-sport slip bar keeps its "Picks are old" warning with nothing selected."""
import functools
import http.server
import json
import os
import threading
import unittest
from datetime import datetime, timedelta
from urllib.parse import urlparse

from browser_guard import launch_chromium, require_playwright

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PHONE_WIDTHS = (320, 380, 430)
RENDER_MS = 700
NHL_FIXTURE = "open-picks-nhl"
NBA_FIXTURE = "open-picks"
NHL_STALE_AFTER_MIN = 75  # UI_DEFS.nhl in the page
BET_LINK = "a.sp-cta-bet"
BET_TEXT = "Bet on Hard Rock"
FRESH_MIN = 1
OLD_GENERATED_HOURS = 14
PAST_NHL_LIMIT_MIN = NHL_STALE_AFTER_MIN + 60
EXPIRED_BANNER = "This slate is old"
SPORT_EXPIRED_BANNER = "The NHL slate is old."
NBA_VALID_HOURS = 6
SLIP_OLD_TEXT = "Picks are old. Refresh before betting."


def read_fixture(name):
    with open(os.path.join(ROOT, "fixtures", name, "slate.json"), encoding="utf-8") as fh:
        return json.load(fh)


def iso(moment):
    return moment.isoformat()


@require_playwright(sync_playwright)
class AllFreshness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(type("Quiet", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=ROOT)
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.play = sync_playwright().start()
        cls.browser = launch_chromium(cls.play, cls.server)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.play.stop()
        cls.server.shutdown()

    def open_all(self, width, nba_status_age_min, nhl_status_age_min, nhl_expired=False, nba_has_picks=False):
        """All view at the NHL fixture's own clock; NBA has no picks and an old generated_at, each slate's status_at is as old as asked."""
        nhl, nba = read_fixture(NHL_FIXTURE), read_fixture(NBA_FIXTURE)
        now = datetime.fromisoformat(nhl["fixture_now"])
        nhl.update(fixture=False, status_at=iso(now - timedelta(minutes=nhl_status_age_min)))
        if nhl_expired:
            nhl["valid_until"] = iso(now - timedelta(minutes=FRESH_MIN))
        nba.update(fixture=False, picks=[], games=[], generated_at=iso(now - timedelta(hours=OLD_GENERATED_HOURS)),
                   status_at=iso(now - timedelta(minutes=nba_status_age_min)), valid_until=nhl["valid_until"])
        if nba_has_picks:
            nba.update(picks=nhl["picks"], games=nhl["games"], valid_until=iso(now + timedelta(hours=NBA_VALID_HOURS)))
        bodies = {"sports/nhl/data/slate.json": nhl, "sports/nba/data/slate.json": nba}

        def serve(route):
            path = urlparse(route.request.url).path.lstrip("/")
            if path in bodies:
                route.fulfill(status=200, content_type="application/json", body=json.dumps(bodies[path]))
            elif route.request.resource_type == "image":
                route.abort()
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'all')")
        stamp = nhl["fixture_now"].replace("+", "%2B")
        page.goto("http://127.0.0.1:%d/index.html?now=%s#picks" % (self.server.server_address[1], stamp))
        page.wait_for_selector(".stat-pick, .banner")
        page.wait_for_timeout(RENDER_MS)
        return ctx, page

    def open_nhl(self, width):
        """The NHL view alone, fresh, at the fixture's own clock. Returns the slate body the page is served so a test can age it before the next load."""
        nhl = read_fixture(NHL_FIXTURE)
        nhl["fixture"] = False
        now = datetime.fromisoformat(nhl["fixture_now"])
        nhl["status_at"] = iso(now - timedelta(minutes=FRESH_MIN))

        def serve(route):
            if urlparse(route.request.url).path.lstrip("/") == "sports/nhl/data/slate.json":
                route.fulfill(status=200, content_type="application/json", body=json.dumps(nhl))
            elif route.request.resource_type == "image":
                route.abort()
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'nhl')")
        stamp = nhl["fixture_now"].replace("+", "%2B")
        page.goto("http://127.0.0.1:%d/index.html?now=%s#picks" % (self.server.server_address[1], stamp))
        page.wait_for_selector(".stat-pick")
        page.wait_for_timeout(RENDER_MS)
        return ctx, page, nhl

    def test_a_quiet_sport_with_an_old_generated_at_does_not_hide_the_other_sports_link(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width, FRESH_MIN, FRESH_MIN)
            self.assertGreater(page.locator(".stat-pick").count(), 0)
            for card in page.locator(".stat-pick").all():
                link = card.locator(BET_LINK)
                self.assertEqual(link.count(), 1, "%dpx" % width)
                self.assertEqual(link.inner_text(), BET_TEXT)
                self.assertIn("hardrock", link.get_attribute("href"))
            ctx.close()

    def test_a_sport_past_its_own_limit_still_hides_its_links(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width, FRESH_MIN, PAST_NHL_LIMIT_MIN)
            self.assertGreater(page.locator(".stat-pick").count(), 0)
            self.assertEqual(page.locator(BET_LINK).count(), 0, "%dpx" % width)
            ctx.close()

    def test_an_expired_slate_in_all_shows_no_picks_no_links_and_the_old_slate_notice(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width, FRESH_MIN, FRESH_MIN, nhl_expired=True)
            self.assertEqual(page.locator(".stat-pick").count(), 0, "%dpx" % width)
            self.assertEqual(page.locator(BET_LINK).count(), 0, "%dpx" % width)
            self.assertIn(EXPIRED_BANNER, page.locator("#app").inner_text(), "%dpx" % width)
            ctx.close()

    def test_one_expired_sport_in_all_is_flagged_and_its_picks_dropped_while_the_other_keeps_its_links(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width, FRESH_MIN, FRESH_MIN, nhl_expired=True, nba_has_picks=True)
            self.assertIn(SPORT_EXPIRED_BANNER, page.locator("#app").inner_text(), "%dpx" % width)
            self.assertGreater(page.locator(".stat-pick").count(), 0)
            self.assertEqual(page.locator(BET_LINK).count(), page.locator(".stat-pick").count(), "%dpx" % width)
            self.assertEqual(page.locator(".stat-pick .sp-badge.nhl").count(), 0)
            ctx.close()

    def test_a_single_sport_slip_bar_warns_when_it_goes_stale_with_nothing_selected(self):
        for width in PHONE_WIDTHS:
            ctx, page, nhl = self.open_nhl(width)
            page.click(".selbtn")
            nhl["status_at"] = iso(datetime.fromisoformat(nhl["fixture_now"]) - timedelta(minutes=PAST_NHL_LIMIT_MIN))
            page.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
            page.wait_for_timeout(RENDER_MS)
            self.assertEqual(page.locator(".slipbar.show .cnt").inner_text(), SLIP_OLD_TEXT, "%dpx" % width)
            ctx.close()


if __name__ == "__main__":
    unittest.main()
