"""Games tab player drill-in game log: a table under the chart with the last ten games newest first, the selected stat beside today's line, and no sideways scroll at phone widths."""
import functools
import http.server
import json
import os
import re
import threading
import unittest

from browser_guard import launch_chromium, require_playwright

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PHONE_WIDTHS = (320, 380, 430)
RENDER_MS = 700
GAME_ROW = ".gl .gm"
LOG = "table.ph-log"
NBA_FIXTURE, NBA_PLAYER = "open-picks", "Kobe Brown"
NHL_FIXTURE, NHL_PLAYER = "games-nhl", "Tom Wilson"
OLD_GAMELOGS_DATE = "2026-12-06"
NHL_GOAL_LINE = 0.5
STALE_NOTE = "Lines update after the next run."
CHART_BAR = ".ph-col .ph-bar"
NBA_LINES = {"pts": 15.5, "reb": 4.5, "ast": 2.5, "fg3m": 0.5}  # the fixture's NBA player has no Hard Rock prices, so none are listed without these
NO_SIDEWAYS_SCROLL = "() => document.documentElement.scrollWidth <= window.innerWidth"
PNG_1X1 = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6300010000000500010d0a2db40000000049454e44ae426082")
GLYPH_OVER, GLYPH_UNDER = "▲", "▼"


def read_gamelogs(fixture):
    with open(os.path.join(ROOT, "fixtures", fixture, "gamelogs.json"), encoding="utf-8") as fh:
        return json.load(fh)


def with_nba_lines(doc):
    for player in doc["players"].values():
        player["lines"] = {"hardrock": dict(NBA_LINES)}


def with_old_date(doc):
    doc["date"] = OLD_GAMELOGS_DATE


def with_nhl_goal_line(doc):
    for player in doc["players"].values():
        player["lines"] = {"hardrock": dict(player.get("lines", {}).get("hardrock", {}), g=NHL_GOAL_LINE)}


def with_zero_threes(doc):
    """Every NBA player's 3PM is 0 in every game (a real case: a centre who never shoots them)."""
    for player in doc["players"].values():
        for log in player["logs"]:
            log["fg3m"] = 0


def with_null_newest_points(doc):
    for player in doc["players"].values():
        player["logs"][-1]["pts"] = None


def player_logs(fixture, name):
    for player in read_gamelogs(fixture)["players"].values():
        if player.get("name") == name:
            return player["logs"]
    raise AssertionError("%s is not in the %s fixture" % (name, fixture))


@require_playwright(sync_playwright)
class GameLog(unittest.TestCase):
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

    def open_player(self, fixture, sport, player, width, mutate=None):
        """The player's drill-in, opened as a person would: Games, the first game, All players, the player. mutate edits the gamelogs first."""
        doc = read_gamelogs(fixture)
        if mutate:
            mutate(doc)

        def serve(route):
            if route.request.url.split("?")[0].endswith("/%s/gamelogs.json" % fixture):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(doc))
            elif route.request.resource_type == "image":
                route.fulfill(status=200, content_type="image/png", body=PNG_1X1)
            else:
                route.continue_()

        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", serve)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#games" % (self.server.server_address[1], fixture))
        page.wait_for_timeout(RENDER_MS)
        page.locator(GAME_ROW).first.click()
        page.wait_for_selector(".ph-game-chip")
        for _ in range(page.locator(".ph-edge-chip", has_text="All").count()):
            page.locator(".ph-edge-chip:not(.active)", has_text="All").first.click()
        page.locator(".ph-pcard", has_text=player).first.click()
        page.wait_for_selector(".ph-chart")
        return ctx, page

    def sel_value(self, row):
        """The selected stat's number in a row, without the over/under glyph."""
        return re.match(r"\d+", row.locator("td.sel").inner_text()).group()

    def headers(self, page):
        return [t.upper() for t in page.locator(LOG + " thead th").all_inner_texts()]

    def pick_tab(self, page, label):
        page.locator(".ph-stat-tab", has_text=label).first.click()
        page.wait_for_selector(LOG)

    def test_the_table_sits_under_the_chart_with_a_real_table_structure(self):
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        self.assertEqual(page.locator(".ph-chart-wrap + " + LOG).count(), 1)
        self.assertEqual(page.locator(LOG + " > caption").count(), 1)
        self.assertEqual(page.locator(LOG + " thead th[scope=col]").count(), 7)
        self.assertEqual(page.locator(LOG + " tbody th[scope=row]").count(), 10)
        ctx.close()

    def test_rows_are_the_last_ten_games_newest_first_and_match_the_chart(self):
        logs = player_logs(NBA_FIXTURE, NBA_PLAYER)[-10:]
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        rows = page.locator(LOG + " tbody tr")
        self.assertEqual(rows.count(), len(logs))
        self.assertIn("Last %d games" % len(logs), page.locator(LOG + " caption").inner_text())
        first = rows.first.inner_text().split()
        newest = logs[-1]
        self.assertEqual(first[0], "%d/%d" % (int(newest["date"][5:7]), int(newest["date"][8:])))
        self.assertEqual(self.sel_value(rows.first), str(int(newest["pts"])))
        self.assertEqual(page.locator(".ph-col .ph-val").last.inner_text(), str(int(newest["pts"])))
        ctx.close()

    def test_nba_columns_follow_the_selected_stat_without_repeating_it(self):
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        self.assertEqual(self.headers(page), ["DATE", "OPP", "PTS", "MIN", "REB", "AST", "3PM"])
        self.pick_tab(page, "PRA")
        self.assertEqual(self.headers(page), ["DATE", "OPP", "PRA", "MIN", "PTS", "REB", "AST", "3PM"])
        newest = player_logs(NBA_FIXTURE, NBA_PLAYER)[-1]
        self.assertEqual(self.sel_value(page.locator(LOG + " tbody tr").first), str(int(newest["pts"] + newest["reb"] + newest["ast"])))
        self.pick_tab(page, "3PM")
        self.assertEqual(self.headers(page), ["DATE", "OPP", "3PM", "MIN", "PTS", "REB", "AST"])
        ctx.close()

    def test_nhl_columns_follow_the_selected_stat_and_have_no_minutes(self):
        ctx, page = self.open_player(NHL_FIXTURE, "nhl", NHL_PLAYER, 380)
        self.assertEqual(self.headers(page), ["DATE", "OPP", "SOG", "G", "A", "PTS"])
        self.assertEqual(page.locator(LOG + " tbody tr").count(), len(player_logs(NHL_FIXTURE, NHL_PLAYER)[-10:]))
        self.pick_tab(page, "Goals")
        self.assertEqual(self.headers(page), ["DATE", "OPP", "G", "SOG", "A", "PTS"])
        ctx.close()

    def test_away_rows_say_at_and_home_rows_say_vs(self):
        logs = player_logs(NBA_FIXTURE, NBA_PLAYER)[-10:][::-1]
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        opps = page.locator(LOG + " tbody td.opp").all_inner_texts()
        self.assertEqual([o.split()[0] for o in opps], ["vs" if l["home"] else "@" for l in logs])
        self.assertEqual([o.split()[1] for o in opps], [l["opp"] for l in logs])
        ctx.close()

    def test_selected_cells_match_the_chart_against_the_line(self):
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        line = float(page.locator(".ph-tline-lbl").inner_text())
        self.assertIn("Line %s" % page.locator(".ph-tline-lbl").inner_text(), page.locator(LOG + " caption").inner_text())
        logs = player_logs(NBA_FIXTURE, NBA_PLAYER)[-10:][::-1]
        cells = page.locator(LOG + " tbody td.sel")
        for i, log in enumerate(logs):
            cell = cells.nth(i)
            text = cell.inner_text()
            if log["pts"] > line:
                self.assertIn("hit", cell.get_attribute("class"))
                self.assertIn(GLYPH_OVER, text)
            elif log["pts"] < line:
                self.assertIn("miss", cell.get_attribute("class"))
                self.assertIn(GLYPH_UNDER, text)
            else:
                self.assertNotIn("hit", cell.get_attribute("class"))
                self.assertNotIn("miss", cell.get_attribute("class"))
        self.assertGreater(page.locator(LOG + " td.sel.hit").count() + page.locator(LOG + " td.sel.miss").count(), 0)
        ctx.close()

    def test_old_gamelogs_have_no_line_so_no_colors_glyphs_or_line_in_the_caption(self):
        ctx, page = self.open_player(NHL_FIXTURE, "nhl", NHL_PLAYER, 380, with_old_date)
        self.assertEqual(page.locator(".ph-tline").count(), 0)
        self.assertEqual(page.locator(LOG + " .hit, " + LOG + " .miss, " + LOG + " .glyph").count(), 0)
        self.assertNotIn("Line", page.locator(LOG + " caption").inner_text())
        ctx.close()

    def test_a_stat_that_is_all_zeros_still_draws_the_chart_and_the_table(self):
        for width in PHONE_WIDTHS:
            ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, width, lambda d: (with_nba_lines(d), with_zero_threes(d)))
            self.pick_tab(page, "3PM")
            games = len(player_logs(NBA_FIXTURE, NBA_PLAYER)[-10:])
            self.assertEqual(page.locator(CHART_BAR).count(), games, width)
            self.assertEqual(page.locator(".ph-col .ph-val").all_inner_texts(), ["0"] * games, width)
            self.assertEqual(page.locator(".ph-empty", has_text="data yet").count(), 0, width)
            self.assertEqual([t.split()[0] for t in page.locator(LOG + " tbody td.sel").all_inner_texts()], ["0\u25BC"] * games, width)
            self.assertTrue(page.evaluate(NO_SIDEWAYS_SCROLL), width)
            ctx.close()

    def test_a_stat_with_no_values_says_so_in_its_label_and_not_its_key(self):
        def no_threes(doc):
            with_nba_lines(doc)
            for player in doc["players"].values():
                for log in player["logs"]:
                    log["fg3m"] = None
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, no_threes)
        page.locator(".ph-stat-tab", has_text="3PM").first.click()
        page.wait_for_selector(".ph-empty")
        self.assertEqual(page.locator(".ph-empty", has_text="data yet").inner_text(), "No 3PM data yet.")
        ctx.close()

    def test_a_null_newest_game_shows_a_dash_with_no_color_and_the_chart_skips_it(self):
        logs = player_logs(NBA_FIXTURE, NBA_PLAYER)[-10:]
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, lambda d: (with_nba_lines(d), with_null_newest_points(d)))
        top = page.locator(LOG + " tbody td.sel").first
        self.assertEqual(top.inner_text(), "\u2014")
        self.assertNotIn("hit", top.get_attribute("class"))
        self.assertNotIn("miss", top.get_attribute("class"))
        self.assertEqual(page.locator(CHART_BAR).count(), len(logs) - 1)
        ctx.close()

    def test_a_live_line_shows_in_the_caption_and_a_stale_page_says_lines_update_later(self):
        ctx, page = self.open_player(NBA_FIXTURE, "nba", NBA_PLAYER, 380, with_nba_lines)
        self.assertEqual(page.locator(".ph-lines-note").count(), 0)
        self.assertIn("Line", page.locator(LOG + " caption").inner_text())
        ctx.close()
        ctx, page = self.open_player(NHL_FIXTURE, "nhl", NHL_PLAYER, 380, with_old_date)
        self.assertEqual(page.locator(".ph-lines-note").inner_text(), STALE_NOTE)
        ctx.close()

    def test_nhl_goals_with_a_line_colors_each_row_against_it(self):
        logs = player_logs(NHL_FIXTURE, NHL_PLAYER)[-10:][::-1]
        ctx, page = self.open_player(NHL_FIXTURE, "nhl", NHL_PLAYER, 380, with_nhl_goal_line)
        self.pick_tab(page, "Goals")
        self.assertIn("Line %s" % NHL_GOAL_LINE, page.locator(LOG + " caption").inner_text())
        cells = page.locator(LOG + " tbody td.sel")
        for i, log in enumerate(logs):
            self.assertIn("hit" if log["g"] > NHL_GOAL_LINE else "miss", cells.nth(i).get_attribute("class"), i)
        ctx.close()

    def test_every_phone_width_fits_and_3pm_drops_only_at_320(self):
        for sport, fixture, player in (("nba", NBA_FIXTURE, NBA_PLAYER), ("nhl", NHL_FIXTURE, NHL_PLAYER)):
            for width in PHONE_WIDTHS:
                label = "%s %dpx" % (sport, width)
                ctx, page = self.open_player(fixture, sport, player, width, with_nba_lines if sport == "nba" else None)
                self.assertTrue(page.evaluate(NO_SIDEWAYS_SCROLL), label)
                if sport == "nba":
                    shown = page.locator(LOG + " thead th", has_text="3PM").first.is_visible()
                    self.assertEqual(shown, width >= 340, label)
                    self.pick_tab(page, "PRA")
                    self.assertTrue(page.evaluate(NO_SIDEWAYS_SCROLL), label + " PRA")
                    self.pick_tab(page, "3PM")
                    self.assertTrue(page.locator(LOG + " thead th", has_text="3PM").first.is_visible(), label + " 3PM selected")
                    self.assertTrue(page.evaluate(NO_SIDEWAYS_SCROLL), label + " 3PM tab")
                ctx.close()


if __name__ == "__main__":
    unittest.main()
