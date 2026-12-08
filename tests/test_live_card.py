"""Live tab on a phone: every started pick is a live card (game status and score, his number so far, stamp), never a pre-game pick card."""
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
CHECK_JS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tile_check.js")
PHONE_WIDTHS = (320, 380, 430)
RENDER_MS = 800
PNG_1X1 = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6300010000000500010d0a2db40000000049454e44ae426082")
FIXTURES = {"nhl": "live-nhl", "nba": "live-nba"}
# the cases: (fixture the page is given or None for All, sport shown)
CASES = (("live-nhl", "nhl"), ("live-nba", "nba"), (None, "all"))
# what each fixture pick must show, by player: (status, stamp, number so far, helper, void text)
EXPECTED = {
    "nhl": {
        "T. Wilson": ("P2 12:34", None, "1 / 2.5", r"needs 2 more|2 to go", None),
        "Quinn Hughes": ("P2 12:34", "LOST", "2 / 1.5", None, None),
        "Jean-Sebastien Giguere-Montgomery": ("P2 12:34", None, "0 / 1.5", r"1 to spare|1 left", None),
        "Brad Marchand": ("Final (OT)", "WON", "2 / 2.5", None, None),
        "Jesper Boqvist": ("Final (OT)", "VOID", None, None, "Did not play"),
        "Alexander Wennberg-Karlsson Van Der Merwe": ("Final (OT)", "LOST", "2 / 3.5", None, None),
    },
    "nba": {
        "Kobe Brown": ("Q3 7:41", None, "17 / 24.5", r"needs 8 more|8 to go", None),
        "Johnny Furphy": ("Q3 7:41", "LOST", "7 / 5.5", None, None),
        "Shai Gilgeous-Alexander-Antetokounmpo Jr.": ("Q3 7:41", None, "3 / 7.5", r"needs 5 more|5 to go", None),
        "Tyler Herro": ("Final", "WON", "27 / 22.5", None, None),
        "Nikola Jovic": ("Final", "VOID", None, None, "Did not play"),
        "Josh Giddey": ("Final", "LOST", "6 / 8.5", None, None),
    },
}
TOO_LATE = {"nhl": "Jean-Sebastien Giguere-Montgomery", "nba": "Shai Gilgeous-Alexander-Antetokounmpo Jr."}
PROBATION = {"nhl": "T. Wilson", "nba": "Kobe Brown"}
SCORES = {"nhl": {"P2 12:34": "WSH 1 - 2 VAN", "Final (OT)": "BOS 3 - 2 NYR"}, "nba": {"Q3 7:41": "IND 71 - 78 BOS", "Final": "MIA 104 - 99 CHI"}}
FORBIDDEN_TEXT = ("Bet on Hard Rock", "Not available", "Our chance", "Add to Slip", "L10 hit rate")


def read_json(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return json.load(fh)


def serve_json(body):
    return lambda route: route.fulfill(status=200, content_type="application/json", body=body)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@require_playwright(sync_playwright)
class LiveCards(unittest.TestCase):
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

    def test_the_fixtures_exist(self):
        for sport, folder in FIXTURES.items():
            for name in ("slate.json", "headshots.json", "record.json", "rules.json"):
                path = os.path.join(ROOT, "fixtures", folder, name)
                self.assertTrue(os.path.exists(path), "missing " + path)
            self.assertEqual(sorted(p["player"] for p in read_json("fixtures", folder, "slate.json")["picks"]), sorted(EXPECTED[sport]))

    def open_live(self, fixture, sport, width):
        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", lambda route: route.fulfill(status=200, content_type="image/png", body=PNG_1X1) if route.request.resource_type == "image" else route.continue_())
        if not fixture:  # All reads each sport's real data paths: serve the fixtures there
            for sport_name, folder in FIXTURES.items():
                for name in ("slate.json", "headshots.json", "record.json"):
                    with open(os.path.join(ROOT, "fixtures", folder, name), "rb") as fh:
                        body = fh.read()
                    ctx.route("**/sports/%s/data/%s*" % (sport_name, name), serve_json(body))
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        query = "?fixture=" + fixture if fixture else "?now=2026-12-07T21:30:00-05:00"
        page.goto("http://127.0.0.1:%d/index.html%s#live" % (self.server.server_address[1], query))
        page.wait_for_selector(".live-card")
        page.wait_for_timeout(RENDER_MS)
        return ctx, page

    def each_case(self, widths=(380,)):
        for fixture, sport in CASES:
            for width in widths:
                ctx, page = self.open_live(fixture, sport, width)
                try:
                    yield "%s %dpx" % (sport, width), sport, page
                finally:
                    ctx.close()

    def sports_on_screen(self, sport):
        return ("nba", "nhl") if sport == "all" else (sport,)

    def expected(self, sport):
        out = {}
        for sp in self.sports_on_screen(sport):
            for name, want in EXPECTED[sp].items():
                out[(sp, name)] = want
        return out

    def cards_by_name(self, page):
        return {card.locator(".sp-player").inner_text(): card for card in page.locator(".live-card").all()}

    def test_live_shows_a_live_card_per_started_pick_and_no_pre_game_card(self):
        for label, sport, page in self.each_case():
            self.assertEqual(page.locator(".live-card").count(), len(self.expected(sport)), label)
            self.assertEqual(page.locator(".stat-pick:not(.live-card)").count(), 0, label)
            for text in FORBIDDEN_TEXT:
                self.assertNotIn(text, page.inner_text("#app"), "%s: %r on the Live tab" % (label, text))
            for sel in (".sp-cta", ".sp-cta-bet", ".sp-cta-add", ".sp-conf", ".sp-chart", ".sp-books", ".ck", "[role=checkbox]"):
                self.assertEqual(page.locator("#app " + sel).count(), 0, "%s: %s on the Live tab" % (label, sel))

    def test_each_card_shows_the_game_status_and_score(self):
        for label, sport, page in self.each_case():
            by_name = self.cards_by_name(page)
            for sp in self.sports_on_screen(sport):
                for name, (status, *_rest) in EXPECTED[sp].items():
                    card = by_name[name]
                    self.assertEqual(card.locator(".lvg1").inner_text(), status, "%s %s" % (label, name))
                    self.assertEqual(re.sub(r"\s+", " ", card.locator(".lvg2 [data-k=one]").inner_text()).strip(), SCORES[sp][status], "%s %s" % (label, name))

    def test_each_card_shows_his_number_the_helper_and_the_stamp(self):
        for label, sport, page in self.each_case():
            by_name = self.cards_by_name(page)
            for sp in self.sports_on_screen(sport):
                for name, (_status, stamp, number, helper, void_text) in EXPECTED[sp].items():
                    card = by_name[name]
                    where = "%s %s" % (label, name)
                    stamps = card.locator(".stmp").all_inner_texts()
                    self.assertEqual(stamps, [stamp] if stamp else [], where)
                    if number:
                        self.assertTrue(card.locator(".lvn").inner_text().startswith(number), where)
                        self.assertEqual(card.locator(".pips, .meter").count(), 1, where)
                    if helper:
                        self.assertRegex(card.locator(".lvh").inner_text(), helper, where)
                    else:
                        self.assertEqual(card.locator(".lvh").count(), 0, where)
                    if void_text:
                        self.assertEqual(card.locator(".lvn").inner_text(), void_text, where)

    def test_finished_cards_are_settled_and_live_ones_are_not(self):
        for label, sport, page in self.each_case():
            by_name = self.cards_by_name(page)
            for sp in self.sports_on_screen(sport):
                for name, (status, *_rest) in EXPECTED[sp].items():
                    classes = by_name[name].get_attribute("class").split()
                    self.assertEqual("fin" in classes, status.startswith("Final"), "%s %s" % (label, name))

    def test_too_late_probation_and_sport_tags(self):
        for label, sport, page in self.each_case():
            by_name = self.cards_by_name(page)
            for sp in self.sports_on_screen(sport):
                for name in EXPECTED[sp]:
                    card = by_name[name]
                    self.assertEqual(card.locator(".lvtl").count(), 1 if name == TOO_LATE[sp] else 0, "%s %s" % (label, name))
                    self.assertEqual(card.locator(".sp-rule").count(), 1 if name == PROBATION[sp] else 0, "%s %s" % (label, name))
                    badge = card.locator(".sp-badge")
                    self.assertEqual(badge.all_inner_texts(), [sp.upper()] if sport == "all" else [], "%s %s" % (label, name))

    def test_the_price_shows_once_and_the_card_has_a_photo_only_when_there_is_one(self):
        for label, sport, page in self.each_case():
            for card in page.locator(".live-card").all():
                self.assertEqual(len(re.findall(r"[+-]\d{3}\b", card.inner_text())), 1, label)
                self.assertEqual(card.locator(".sp-hs").count(), card.locator(".sp-hs img").count(), "%s: an empty photo circle" % label)

    def test_names_are_whole_and_nothing_clips_at_phone_widths(self):
        for label, sport, page in self.each_case(PHONE_WIDTHS):
            for name, card in self.cards_by_name(page).items():
                fit = card.locator(".sp-player").evaluate("(el) => ({ clipped: el.scrollWidth > el.clientWidth, ellipsis: getComputedStyle(el).textOverflow === 'ellipsis' })")
                self.assertEqual(fit, {"clipped": False, "ellipsis": False}, "%s %s" % (label, name))
            self.assertEqual(page.evaluate(self.check), [], label)

    def test_a_tap_on_a_live_card_does_nothing(self):
        ctx, page = self.open_live("live-nhl", "nhl", 380)
        page.locator(".live-card").first.click()
        self.assertEqual(page.locator(".slipbar.show").count(), 0)
        self.assertEqual(page.locator(".live-card.sel").count(), 0)
        ctx.close()


if __name__ == "__main__":
    unittest.main()
