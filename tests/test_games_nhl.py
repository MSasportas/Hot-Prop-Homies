"""Games tab player stats for NHL (same view as NBA): the game strip, stat tabs, player cards, the player drill-in with the add-to-slip buttons, the
last-10 chart on an NHL pick card, All holding both sports, and no sideways scroll at phone widths. NBA's view must stay as it was."""
import functools
import http.server
import json
import os
import threading
import unittest
from urllib.parse import urlparse

from browser_guard import launch_chromium, require_playwright

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PHONE_WIDTHS = (320, 380, 430)
RENDER_MS = 700
NHL_FIXTURE = "games-nhl"
NBA_FIXTURE = "open-picks"
NHL_STAT_TABS = ["SOG", "PTS", "GOALS"]
NHL_GAME_CHIP = "WSH · VAN"
GAME_ROW = ".gl .gm"
NHL_PLAYERS = {"WSH": 4, "VAN": 4}
SLIP_BAR = ".ph-slip-bar.show"
PNG_1X1 = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6300010000000500010d0a2db40000000049454e44ae426082")
OLD_GAMELOGS_DATE = "2026-12-06"
STOPPED_NOW = "2026-12-07T23:45:00-05:00".replace("+", "%2B")  # four hours after the fixture slate, inside the 10 AM to 1 AM update window
STALE_NOTE = "Lines update after the next run"
NBA_PLAYER = "Kobe Brown"
NHL_PLAYER = "Tom Wilson"
NO_SIDEWAYS_SCROLL = "() => document.documentElement.scrollWidth <= window.innerWidth"


def read_fixture(fixture, name):
    with open(os.path.join(ROOT, "fixtures", fixture, name), encoding="utf-8") as fh:
        return json.load(fh)


@require_playwright(sync_playwright)
class GamesNhl(unittest.TestCase):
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

    def open_page(self, fixture, sport, view, width, open_game=True):
        """The fixture page. On Games it lands on the list of games; open_game taps the first one, as a person would."""
        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", lambda route: route.fulfill(status=200, content_type="image/png", body=PNG_1X1) if route.request.resource_type == "image" else route.continue_())
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#%s" % (self.server.server_address[1], fixture, view))
        page.wait_for_timeout(RENDER_MS)
        if view == "games" and open_game:
            page.locator(GAME_ROW).first.click()
            page.wait_for_selector(".ph-game-chip")
        return ctx, page

    def open_old_gamelogs(self, fixture, sport, width):
        """The fixture page with its gamelogs.json dated before the slate day, as after a failed run."""
        old = read_fixture(fixture, "gamelogs.json")
        old["date"] = OLD_GAMELOGS_DATE

        def serve(route):
            if urlparse(route.request.url).path.endswith("/%s/gamelogs.json" % fixture):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(old))
            elif route.request.resource_type == "image":
                route.fulfill(status=200, content_type="image/png", body=PNG_1X1)
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#games" % (self.server.server_address[1], fixture))
        page.locator(GAME_ROW).first.click()
        page.wait_for_selector(".ph-game-chip")
        page.wait_for_timeout(RENDER_MS)
        return ctx, page

    def open_with_slate(self, fixture, sport, width, mutate):
        """The fixture's picks page with its slate.json changed by mutate (a pick flipped to the under, say)."""
        slate = read_fixture(fixture, "slate.json")
        mutate(slate)

        def serve(route):
            if urlparse(route.request.url).path.endswith("/%s/slate.json" % fixture):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(slate))
            elif route.request.resource_type == "image":
                route.fulfill(status=200, content_type="image/png", body=PNG_1X1)
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#picks" % (self.server.server_address[1], fixture))
        page.wait_for_selector(".stat-pick")
        page.wait_for_timeout(RENDER_MS)
        return ctx, page

    def assert_lines_hidden(self, page, label):
        self.assertIn(STALE_NOTE, page.inner_text("#app"), label)
        self.assertEqual(page.locator(".ph-pcard-line-hero, .ph-pcard-btn, .ph-ou-btn, .ph-tline, .ph-books, .ph-move-wrap").count(), 0, label)
        self.assert_fits(page, label)

    def test_old_gamelogs_keep_the_logs_and_hide_lines_and_bet_buttons(self):
        for fixture, sport, player in ((NHL_FIXTURE, "nhl", "Tom Wilson"), (NBA_FIXTURE, "nba", NBA_PLAYER)):
            for width in PHONE_WIDTHS:
                label = "%s %dpx" % (sport, width)
                ctx, page = self.open_old_gamelogs(fixture, sport, width)
                self.assertGreater(page.locator(".ph-pcard").count(), 0, label)
                self.assertGreater(page.locator(".ph-pcard .ph-mini-col").count(), 0, "%s: the charts stay" % label)
                self.assert_lines_hidden(page, label)
                page.locator(".ph-pcard", has_text=player).first.click()
                page.wait_for_selector(".ph-chart")
                self.assertEqual(page.locator(".ph-col").count(), 10, label)
                self.assert_lines_hidden(page, "%s player view" % label)
                ctx.close()

    def test_a_slate_that_stopped_updating_hides_lines_like_the_pick_cards_do(self):
        for width in PHONE_WIDTHS:
            ctx = self.browser.new_context(viewport={"width": width, "height": 900})
            page = ctx.new_page()
            page.add_init_script("localStorage.setItem('pc_sport', 'nhl')")
            page.goto("http://127.0.0.1:%d/index.html?fixture=%s&now=%s#games" % (self.server.server_address[1], NHL_FIXTURE, STOPPED_NOW))
            page.locator(GAME_ROW).first.click()
            page.wait_for_selector(".ph-game-chip")
            page.wait_for_timeout(RENDER_MS)
            self.assert_lines_hidden(page, "%dpx" % width)
            ctx.close()

    def test_current_gamelogs_show_no_stale_note(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        self.assertNotIn(STALE_NOTE, page.inner_text("#app"))
        self.assertGreater(page.locator(".ph-pcard-btn").count(), 0)
        ctx.close()

    def open_all(self, width, open_game=True):
        """All view: the NHL fixture and the NBA fixture routed in as the two sports, at the NHL fixture's clock (the NBA game has tipped, the NHL one has not)."""
        nhl, nba = read_fixture(NHL_FIXTURE, "slate.json"), read_fixture(NBA_FIXTURE, "slate.json")
        nhl["fixture"] = nba["fixture"] = False
        bodies = {"sports/nhl/data/slate.json": nhl, "sports/nba/data/slate.json": nba,
                  "sports/nhl/data/gamelogs.json": read_fixture(NHL_FIXTURE, "gamelogs.json"),
                  "sports/nba/data/gamelogs.json": read_fixture(NBA_FIXTURE, "gamelogs.json")}

        def serve(route):
            path = urlparse(route.request.url).path.lstrip("/")
            if path in bodies:
                route.fulfill(status=200, content_type="application/json", body=json.dumps(bodies[path]))
            elif route.request.resource_type == "image":
                route.fulfill(status=200, content_type="image/png", body=PNG_1X1)
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'all')")
        stamp = nhl["fixture_now"].replace("+", "%2B")
        page.goto("http://127.0.0.1:%d/index.html?now=%s#games" % (self.server.server_address[1], stamp))
        page.wait_for_selector(GAME_ROW)
        page.wait_for_timeout(RENDER_MS)
        if open_game:
            page.locator(GAME_ROW, has_text="NHL").click()
            page.wait_for_selector(".ph-game-chip")
        return ctx, page

    def show_every_player(self, page):
        """Each team opens on its edge plays only; the All toggle lists everyone."""
        for _ in range(page.locator(".ph-edge-chip", has_text="All").count()):
            page.locator(".ph-edge-chip:not(.active)", has_text="All").first.click()

    def assert_fits(self, page, label):
        self.assertTrue(page.evaluate(NO_SIDEWAYS_SCROLL), label)

    def test_tapping_the_nhl_game_opens_its_stat_tabs_and_both_teams(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", width)
            label = "%dpx" % width
            self.assertEqual(page.locator(".ph-game-chip.active").inner_text(), NHL_GAME_CHIP, label)
            self.assertEqual([t.upper() for t in page.locator(".ph-stat-tab").all_inner_texts()], NHL_STAT_TABS, label)
            self.assertEqual(page.locator(".ph-book-sel").count(), 0, "%s: Hard Rock is the only book" % label)
            self.assertEqual(page.locator(".ph-team-hdr").all_inner_texts(), ["WSH", "VAN"], label)
            self.show_every_player(page)
            self.assertEqual(page.locator(".ph-pcard").count(), sum(NHL_PLAYERS.values()), label)
            self.assertNotIn("NBA-only", page.inner_text("#app"), label)
            self.assert_fits(page, label)
            ctx.close()

    def test_games_opens_on_the_list_and_a_game_tap_opens_that_games_sport(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width, open_game=False)
            label = "%dpx" % width
            self.assertEqual(page.locator(GAME_ROW).count(), 2, label)
            self.assertEqual(page.locator(".ph-stat-tab, .ph-game-chip").count(), 0, "%s: list first, no stats" % label)
            self.assert_fits(page, "%s list" % label)
            page.locator(GAME_ROW, has_text="NHL").click()
            page.wait_for_selector(".ph-stat-tab")
            self.assertEqual([t.upper() for t in page.locator(".ph-stat-tab").all_inner_texts()], NHL_STAT_TABS, label)
            self.assertEqual(page.locator(".ph-edge-chip, .ph-pcard").count() > 0, True, label)
            page.locator(".ph-back", has_text="All games").click()
            self.assertEqual(page.locator(GAME_ROW).count(), 2, "%s: back lands on the list" % label)
            self.assertEqual(page.locator(".ph-stat-tab").count(), 0, label)
            ctx.close()

    def test_back_steps_player_to_game_to_list_without_bouncing(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        self.show_every_player(page)
        page.locator(".ph-pcard", has_text=NHL_PLAYER).first.click()
        page.wait_for_selector(".ph-chart")
        page.locator(".ph-back").click()
        self.assertGreater(page.locator(".ph-pcard").count(), 0)
        page.locator(".ph-back", has_text="All games").click()
        self.assertEqual(page.locator(GAME_ROW).count(), 1)
        self.assertEqual(page.locator(".ph-stat-tab").count(), 0)
        ctx.close()

    def test_single_sport_games_open_on_the_list(self):
        for fixture, sport in ((NHL_FIXTURE, "nhl"), (NBA_FIXTURE, "nba")):
            ctx, page = self.open_page(fixture, sport, "games", 380, open_game=False)
            self.assertGreater(page.locator(GAME_ROW).count(), 0, sport)
            self.assertEqual(page.locator(".ph-stat-tab").count(), 0, sport)
            ctx.close()

    def test_tapping_the_games_tab_again_returns_to_the_list(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        page.locator("#tabs button[aria-label=Games]").click()
        self.assertEqual(page.locator(".ph-stat-tab").count(), 0)
        self.assertEqual(page.locator(GAME_ROW).count(), 1)
        ctx.close()

    def test_switching_the_sport_chip_lands_on_the_list(self):
        ctx, page = self.open_all(380)
        page.locator(".sport-sw button", has_text="NHL").click()
        page.wait_for_timeout(RENDER_MS)
        self.assertEqual(page.locator(".ph-stat-tab").count(), 0)
        self.assertGreater(page.locator(GAME_ROW).count(), 0)
        ctx.close()

    def test_every_phone_width_fits_on_every_stat_tab_and_the_player_view(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", width)
            self.show_every_player(page)
            for tab in NHL_STAT_TABS:
                page.locator(".ph-stat-tab", has_text=tab).first.click()
                page.wait_for_timeout(150)
                self.assert_fits(page, "%dpx %s" % (width, tab))
                self.assertGreater(page.locator(".ph-pcard, .ph-empty").count(), 0, "%dpx %s" % (width, tab))
            page.locator(".ph-stat-tab", has_text="SOG").first.click()
            page.locator(".ph-pcard", has_text="Jean-Gabriel Pageau-Lindholm").first.click()
            page.wait_for_selector(".ph-chart")
            self.assert_fits(page, "%dpx player view" % width)
            ctx.close()

    def test_the_goals_tab_lists_only_players_hard_rock_prices_for_goals(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        self.show_every_player(page)
        page.locator(".ph-stat-tab", has_text="Goals").click()
        priced = [p for p in read_fixture(NHL_FIXTURE, "gamelogs.json")["players"].values() if "g" in p["lines"]["hardrock"]]
        self.assertEqual(page.locator(".ph-pcard").count(), len(priced))
        ctx.close()

    def test_the_player_view_has_the_chart_the_line_and_add_to_slip(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        self.show_every_player(page)
        page.locator(".ph-pcard", has_text="Tom Wilson").first.click()
        page.wait_for_selector(".ph-chart")
        self.assertEqual(page.locator(".ph-ou-btn").count(), 2)
        self.assertEqual(page.locator(".ph-col").count(), 10)
        page.locator(".ph-ou-btn.over").click()
        page.wait_for_selector(SLIP_BAR)
        page.locator(".ph-slip-open").click()
        self.assertIn("Shots on goal", page.locator(".ph-slip-sheet").inner_text())
        self.assertIn("hardrock://betslip/", page.locator("a.ph-slip-build-hr").get_attribute("href"))
        page.locator(".ph-slip-sheet-close").click()
        page.locator(".ph-back").click()
        self.assertGreater(page.locator(".ph-pcard").count(), 0)
        ctx.close()

    def test_a_card_adds_a_leg_to_the_slip(self):
        ctx, page = self.open_page(NHL_FIXTURE, "nhl", "games", 380)
        self.show_every_player(page)
        page.locator(".ph-pcard-btn.under").first.click()
        page.wait_for_selector(SLIP_BAR)
        self.assertIn("Slip (1)", page.locator(".ph-slip-bar").inner_text())
        ctx.close()

    def test_an_nhl_pick_card_shows_the_last_ten_chart_for_a_player_with_logs(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_page(NHL_FIXTURE, "nhl", "picks", width)
            card = page.locator(".stat-pick", has_text="Wilson")
            self.assertEqual(card.locator(".ph-mini-col").count(), 10, "%dpx" % width)
            self.assertIn("LAST 10", card.locator(".sp-chart-label").inner_text().upper())
            self.assertIn("SHOTS VS 1.5", card.locator(".sp-chart-label").inner_text().upper())
            self.assertEqual(card.locator(".sp-conf").inner_text().split(), ["Our", "chance", "45%", "needs", "43%"])
            self.assert_fits(page, "%dpx picks" % width)
            ctx.close()

    def test_an_under_pick_shows_the_under_rate_and_leaves_pushes_out(self):
        """Last 10 shots [1,2,3,1,0,2,2,1,3,1] against 2: 5 under, 2 over, 3 pushes, so 5/7 under in the chart header, not the over rate. The corner shows our chance (the pick's own p), never the L10 rate."""
        def under_two(slate):
            wilson = [p for p in slate["picks"] if p["player"] == "T. Wilson"][0]
            wilson["line"], wilson["side"] = 2, "under"
        ctx, page = self.open_with_slate(NHL_FIXTURE, "nhl", 380, under_two)
        card = page.locator(".stat-pick", has_text="Wilson")
        self.assertEqual(card.locator(".sp-conf").inner_text().split(), ["Our", "chance", "45%", "needs", "43%"])
        self.assertIn("5/7 UNDER", card.locator(".sp-chart-label").inner_text().upper())
        self.assert_fits(page, "nhl under pick")
        ctx.close()

    def test_an_nba_under_pick_shows_the_under_rate(self):
        """Last 10 points [20,0,0,9,3,16,0,0,0,4] against 15.5: 8/10 under in the chart header, where the over rate is 2/10. The corner shows our chance (the pick's own p)."""
        def under(slate):
            brown = [p for p in slate["picks"] if p["player"] == NBA_PLAYER][0]
            brown["side"] = "under"
        ctx, page = self.open_with_slate(NBA_FIXTURE, "nba", 380, under)
        card = page.locator(".stat-pick", has_text=NBA_PLAYER)
        self.assertEqual(card.locator(".sp-conf").inner_text().split(), ["Our", "chance", "57%", "needs", "52%"])
        self.assertIn("8/10 UNDER", card.locator(".sp-chart-label").inner_text().upper())
        self.assert_fits(page, "nba under pick")
        ctx.close()

    def test_all_games_each_game_drives_its_own_sports_stats_and_players(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width)
            label = "%dpx" % width
            page.locator(".ph-game-chip", has_text="NBA").click()
            page.wait_for_timeout(150)
            page.locator(".ph-stat-tab", has_text="Pts+Reb").click()
            self.show_every_player(page)
            self.assertIn(NBA_PLAYER, page.inner_text("#app"), label)
            self.assertNotIn(NHL_PLAYER, page.inner_text("#app"), label)
            page.locator(".ph-game-chip", has_text="NHL").click()
            page.wait_for_timeout(150)
            self.assertEqual([t.upper() for t in page.locator(".ph-stat-tab").all_inner_texts()], NHL_STAT_TABS, label)
            self.assertEqual(page.locator(".ph-stat-tab.active").inner_text().upper(), NHL_STAT_TABS[0], label)
            self.show_every_player(page)
            self.assertIn(NHL_PLAYER, page.inner_text("#app"), label)
            self.assertNotIn(NBA_PLAYER, page.inner_text("#app"), label)
            page.locator(".ph-pcard", has_text=NHL_PLAYER).first.click()
            page.wait_for_selector(".ph-chart")
            self.assertIn(NHL_PLAYER, page.inner_text("#app"), label)
            self.assertEqual(page.locator(".ph-stat-tab", has_text="SOG").count(), 1, label)
            self.assert_fits(page, label)
            ctx.close()

    def test_the_goals_tab_is_hidden_when_no_goals_lines_are_posted(self):
        no_goals = read_fixture(NHL_FIXTURE, "gamelogs.json")
        for player in no_goals["players"].values():
            player["lines"]["hardrock"].pop("g", None)

        def serve(route):
            if urlparse(route.request.url).path.endswith("/%s/gamelogs.json" % NHL_FIXTURE):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(no_goals))
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": 380, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'nhl')")
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#games" % (self.server.server_address[1], NHL_FIXTURE))
        page.locator(GAME_ROW).first.click()
        page.wait_for_selector(".ph-stat-tab")
        self.assertEqual([t.upper() for t in page.locator(".ph-stat-tab").all_inner_texts()], NHL_STAT_TABS[:2])
        ctx.close()

    def test_all_opens_the_tapped_game_and_each_chip_shows_its_own_players(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_all(width)
            label = "%dpx" % width
            self.assertEqual(page.locator(".ph-game-chip").all_inner_texts(), ["NBA IND · BOS", "NHL WSH · VAN"], label)
            self.assertEqual(page.locator(".ph-game-chip.active").inner_text(), "NHL " + NHL_GAME_CHIP, label)
            self.assertEqual([t.upper() for t in page.locator(".ph-stat-tab").all_inner_texts()], NHL_STAT_TABS, label)
            page.locator(".ph-game-chip", has_text="NBA").click()
            page.wait_for_timeout(150)
            self.assertIn("Pts+Reb", page.locator(".ph-stat-tab").all_inner_texts(), label)
            self.assertEqual(page.locator(".ph-book-sel").count(), 1, label)
            self.assert_fits(page, label)
            ctx.close()

    def test_nba_keeps_its_tabs_and_three_books(self):
        ctx, page = self.open_page(NBA_FIXTURE, "nba", "games", 380)
        self.assertEqual(page.locator(".ph-stat-tab").count(), 8)
        self.assertEqual(page.locator(".ph-book-tab").count(), 3)
        self.assertEqual(page.locator(".ph-game-chip.active").inner_text(), "IND · BOS")
        ctx.close()


if __name__ == "__main__":
    unittest.main()
