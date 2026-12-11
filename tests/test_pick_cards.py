"""Picks tab on a phone: every pick is a full-width stat card whose name, price and number read properly, in NBA, NHL and All."""
import functools
import http.server
import json
import os
import threading
import unittest
from datetime import datetime
from urllib.parse import urlparse

from browser_guard import launch_chromium, require_playwright

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CHECK_JS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tile_check.js")
PHONE_WIDTHS = (320, 380, 430)
SMALLEST_PHONE = 320
MIN_NAME_TO_NUMBER_GAP_PX = 6
RENDER_MS = 700
FULL_WIDTH_SHARE = 0.9  # a card spans at least this much of its list: one column, not two squeezed side by side
LOAD_ERROR_TEXTS = ("couldn't be read", "Can't load the picks")
HEADSHOT_HOSTS = ("**/assets.nhle.com/**", "**/a.espncdn.com/**")
PNG_1X1 = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6300010000000500010d0a2db40000000049454e44ae426082")
# Real bot data moves every ten minutes, so the real-data cases read frozen copies of it, served at the URLs the live page fetches, under a fixed clock.
# open: two NHL picks before their games (18:42 ET); locked: the same slate after puck drop, one pick locked and one pulled (20:13 ET).
SNAPSHOTS = ("real-snapshot-open", "real-snapshot-locked")
SNAPSHOT_FILES = ("slate.json", "headshots.json", "rules.json", "record.json")
# (fixture, sport): the frozen real data in each sport view, and the fixtures that hold the cases it may not (long names, no photo, no gamelogs)
CASES = (("real-snapshot-open", "nba"), ("real-snapshot-open", "nhl"), ("real-snapshot-open", "all"),
         ("real-snapshot-locked", "nhl"), ("real-snapshot-locked", "all"), ("open-picks", "nba"), ("open-picks-nhl", "nhl"))
SPORT_FILES = {"nba": ("nba",), "nhl": ("nhl",), "all": ("nba", "nhl")}


def read_json(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return json.load(fh)


def data_dirs(fixture, sport):
    """Where this case's slate and headshot files live, for the sports on screen."""
    if fixture in SNAPSHOTS:
        return [os.path.join("fixtures", fixture, sp) for sp in SPORT_FILES[sport]]
    return [os.path.join("fixtures", fixture)]


def page_clock(fixture, sport):
    """The moment the page is told it is: the snapshot's NHL slate write time (the same for every sport view), none for a ?fixture page."""
    if fixture not in SNAPSHOTS:
        return None
    return read_json("fixtures", fixture, "nhl", "slate.json")["generated_at"]


def is_started(pick, now):
    """The page's own rule: a locked or graded pick is started whatever the clock says, otherwise its start has passed."""
    if str(pick.get("state")).startswith("locked") or pick.get("result") or pick.get("graded"):
        return True
    return bool(now and pick.get("start") and datetime.fromisoformat(pick["start"]) <= now)


def expected_picks(fixture, sport):
    """pick id -> (pick, headshots of its sport) for every pick the case should show: not pulled, and its game not yet started at the page's clock."""
    clock = page_clock(fixture, sport)
    now = datetime.fromisoformat(clock) if clock else None
    out = {}
    for folder in data_dirs(fixture, sport):
        heads = read_json(folder, "headshots.json")
        for pick in read_json(folder, "slate.json")["picks"]:
            if not pick.get("pulled") and not is_started(pick, now):
                out[str(pick["id"])] = (pick, heads)
    return out


def now_param(fixture, sport):
    """The page is told it is the moment the frozen slate was written, so the snapshot never goes stale."""
    clock = page_clock(fixture, sport)
    return "&now=" + clock.replace("+", "%2B") if clock else ""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@require_playwright(sync_playwright)
class PickCards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(QuietHandler, directory=ROOT)
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.play = sync_playwright().start()
        cls.browser = launch_chromium(cls.play, cls.server)
        with open(CHECK_JS, encoding="utf-8") as fh:
            cls.check = fh.read()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.play.stop()
        cls.server.shutdown()

    def serve_snapshot(self, ctx, fixture):
        """Answer the live page's sports/<sport>/data requests from the frozen copy; every other sports/ file is absent, as for a page that has none."""
        def answer(route):
            parts = urlparse(route.request.url).path.strip("/").split("/")
            path = os.path.join(ROOT, "fixtures", fixture, parts[1], parts[-1]) if parts[2] == "data" and parts[-1] in SNAPSHOT_FILES else None
            if path and os.path.exists(path):
                route.fulfill(status=200, content_type="application/json", path=path)
            else:
                route.fulfill(status=404, body="")
        ctx.route("**/sports/**", answer)

    def open_picks(self, fixture, sport, width):
        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", lambda route: route.fulfill(status=200, content_type="image/png", body=PNG_1X1) if route.request.resource_type == "image" else route.continue_())
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        if fixture in SNAPSHOTS:
            self.serve_snapshot(ctx, fixture)
        query = ("?" if fixture in SNAPSHOTS else "?fixture=" + fixture) + now_param(fixture, sport)
        page.goto("http://127.0.0.1:%d/index.html%s#picks" % (self.server.server_address[1], query))
        page.wait_for_timeout(RENDER_MS)
        app_text = page.inner_text("#app")
        for text in LOAD_ERROR_TEXTS:
            self.assertNotIn(text, app_text, "%s %s %dpx landed on the load-error screen" % (fixture, sport, width))
        return ctx, page

    def each_case(self, widths=(380,)):
        for fixture, sport in CASES:
            for width in widths:
                ctx, page = self.open_picks(fixture, sport, width)
                try:
                    yield "%s %s %dpx" % (fixture, sport, width), fixture, sport, page
                finally:
                    ctx.close()

    def test_every_case_shows_the_picks_it_is_given(self):
        for label, fixture, sport, page in self.each_case():
            want = expected_picks(fixture, sport)
            shown = page.locator(".stat-pick").evaluate_all("(els) => els.map((e) => e.getAttribute('data-id'))")
            if fixture not in SNAPSHOTS:
                self.assertTrue(want, "%s: the fixture has no picks" % label)
            self.assertCountEqual(shown, list(want), label)

    def test_each_card_spans_the_list_one_column_at_phone_widths(self):
        for label, fixture, sport, page in self.each_case(PHONE_WIDTHS):
            list_width = page.locator(".picks-list").evaluate("(el) => el.getBoundingClientRect().width") if page.locator(".stat-pick").count() else 0
            widths = page.locator(".stat-pick").evaluate_all("(els) => els.map((e) => e.getBoundingClientRect().width)")
            for w in widths:
                self.assertGreaterEqual(w, list_width * FULL_WIDTH_SHARE, label)

    def test_full_name_and_team_are_whole_on_screen(self):
        for label, fixture, sport, page in self.each_case(PHONE_WIDTHS):
            want = expected_picks(fixture, sport)
            for card in page.locator(".stat-pick").all():
                pick = want[card.get_attribute("data-id")][0]
                name = card.locator(".sp-player")
                self.assertEqual(name.inner_text(), pick["player"], label)
                fit = name.evaluate("""(el) => ({ clipped: el.scrollWidth > el.clientWidth, ellipsis: getComputedStyle(el).textOverflow === 'ellipsis' })""")
                self.assertEqual(fit, {"clipped": False, "ellipsis": False}, "%s %s" % (label, pick["player"]))
                team = card.locator(".sp-team").inner_text()
                self.assertTrue(team.startswith(pick["team"]), "%s: team %r" % (label, team))
            self.assertEqual(page.evaluate(self.check), [], label)

    def test_the_hard_rock_price_shows_once_per_card(self):
        for label, fixture, sport, page in self.each_case():
            for card in page.locator(".stat-pick").all():
                self.assertEqual(card.locator(".sp-bet small").count(), 0, label)
                self.assertNotRegex(card.locator(".sp-bet").inner_text(), r"[+-]\d{3}", label)
                self.assertEqual(card.locator(".sp-books-lbl", has_text="Hard Rock").count(), 1, label)
                self.assertEqual(card.locator(".px").count(), 1, label)

    def test_no_card_shows_a_bare_dash_for_its_hit_rate(self):
        for label, fixture, sport, page in self.each_case():
            for card in page.locator(".stat-pick").all():
                self.assertEqual(card.locator(".sp-conf-pct", has_text="—").count(), 0, label)
                self.assertNotIn("—", " ".join(card.locator(".sp-conf").all_inner_texts()), label)
                pct = card.locator(".sp-conf-pct")
                if pct.count():
                    self.assertRegex(pct.inner_text(), r"^\d+%$", label)

    def test_without_gamelogs_the_card_shows_our_chance_and_what_the_price_needs(self):
        ctx, page = self.open_picks("open-picks-nhl", "nhl", 380)
        want = expected_picks("open-picks-nhl", "nhl")
        for card in page.locator(".stat-pick").all():
            pick = want[card.get_attribute("data-id")][0]
            self.assertEqual(card.locator(".sp-conf-pct").inner_text(), "%d%%" % pick["p_pct"])
            self.assertEqual(card.locator(".sp-conf-lbl").inner_text(), "Our chance")
            self.assertEqual(card.locator(".sp-conf-need").inner_text(), "needs %d%%" % pick["breakeven_pct"])
        ctx.close()

    def test_nba_cards_with_gamelogs_show_the_last_ten_and_those_without_fall_back(self):
        ctx, page = self.open_picks("open-picks", "nba", 380)
        labels = {}
        for card in page.locator(".stat-pick").all():
            labels[card.get_attribute("data-id")] = card.locator(".sp-conf-lbl").inner_text()
        self.assertEqual(sorted(labels.values()), ["Our chance"] * 3)
        ctx.close()

    def test_a_card_has_a_photo_exactly_when_headshots_lists_its_player(self):
        for label, fixture, sport, page in self.each_case():
            want = expected_picks(fixture, sport)
            for card in page.locator(".stat-pick").all():
                pick, heads = want[card.get_attribute("data-id")]
                pid = str(pick["pid"] if pick.get("pid") is not None else pick.get("player_id"))
                self.assertEqual(card.locator(".avatar img").count(), 1 if pid in heads else 0, "%s %s" % (label, pick["player"]))
                self.assertEqual(card.locator(".avatar").count(), 1, "%s %s: the circle is always drawn" % (label, pick["player"]))

    def test_a_photo_that_fails_to_load_shows_initials(self):
        ctx = self.browser.new_context(viewport={"width": 380, "height": 900})
        ctx.route("**/*", lambda route: route.abort() if route.request.resource_type == "image" else route.continue_())
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'nhl')")
        page.goto("http://127.0.0.1:%d/index.html?fixture=open-picks-nhl#picks" % self.server.server_address[1])
        page.wait_for_selector(".stat-pick")
        page.wait_for_timeout(RENDER_MS)
        self.assertEqual(page.locator(".avatar img").count(), 0)
        for avatar in page.locator(".stat-pick .avatar").all():
            self.assertRegex(avatar.inner_text(), r"^[A-Z]{1,2}$")
        ctx.close()

    def test_select_mode_makes_each_card_a_checkbox_that_toggles(self):
        ctx, page = self.open_picks("open-picks-nhl", "nhl", 380)
        total = page.locator(".stat-pick").count()
        page.click(".selbtn")
        cards = page.locator(".stat-pick")
        self.assertEqual(cards.evaluate_all("(els) => els.map((e) => e.getAttribute('role'))"), ["checkbox"] * total)
        self.assertEqual(page.locator(".stat-pick.nosel").count(), 0)
        self.assertEqual(page.locator(".stat-pick .sp-cta").count(), 0)
        cards.nth(0).click()
        self.assertEqual(cards.nth(0).get_attribute("aria-checked"), "true")
        self.assertIn("sel", cards.nth(0).get_attribute("class").split())
        self.assertTrue(cards.nth(0).locator(".ck").is_visible())
        self.assertTrue(page.locator(".slipbar.show").count() == 1)
        cards.nth(0).click()
        self.assertEqual(cards.nth(0).get_attribute("aria-checked"), "false")
        ctx.close()

    def test_select_mode_keeps_the_name_clear_of_the_number_on_the_smallest_phone(self):
        ctx, page = self.open_picks("open-picks-nhl", "nhl", SMALLEST_PHONE)
        page.click(".selbtn")
        page.wait_for_timeout(RENDER_MS)
        self.assertEqual(page.locator(".stat-pick .ck").count(), page.locator(".stat-pick").count())
        for card in page.locator(".stat-pick").all():
            name = card.locator(".sp-player").bounding_box()
            number = card.locator(".sp-conf").bounding_box()
            gap = number["x"] - (name["x"] + name["width"])
            self.assertGreaterEqual(gap, MIN_NAME_TO_NUMBER_GAP_PX, "%s: %.1fpx between name and number" % (card.locator(".sp-player").inner_text(), gap))
        ctx.close()

    def test_nhl_cards_name_the_opponent_from_the_pick_when_the_slate_has_no_game_teams(self):
        ctx, page = self.open_picks("open-picks-nhl", "nhl", 380)
        want = expected_picks("open-picks-nhl", "nhl")
        for card in page.locator(".stat-pick").all():
            pick = want[card.get_attribute("data-id")][0]
            self.assertTrue(card.locator(".sp-team").inner_text().upper().endswith("VS " + pick["opp"]), pick["player"])
        ctx.close()


if __name__ == "__main__":
    unittest.main()
