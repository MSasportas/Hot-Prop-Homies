"""The Lab's Pipeline block and its rail tab, in the browser at phone widths, on the made-up fixtures/lab-cards (NBA flat, NHL in nhl/).
The page is served as the live site is: real sports/<sport>/ URLs, answered from the fixture folder. Acceptance tests A1-A14 of the UX spec
(A12, the Info link, lives in test_ux_review_fixes)."""
import functools
import http.server
import json
import os
import re
import threading
import unittest
from urllib.parse import urlparse

from browser_guard import launch_chromium, require_playwright
from test_pick_cards import PNG_1X1, ROOT

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

FIXTURE = os.path.join(ROOT, "fixtures", "lab-cards")
CHECK_JS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tile_check.js")
WIDTHS = tuple(int(w) for w in os.environ.get("PAGE_CHECK_WIDTHS", "").split(",") if w) or (320, 380, 430)
SPORTS = ("all", "nba", "nhl")
NOW = "2026-12-11T21:30:00-05:00"
RENDER_MS = 700
MIN_TAP_PX = 44
MIN_CONTRAST = 4.5
RAIL_ITEMS = 6
RAIL_TALL_PX = 568
FIRST_SCREEN = (380, 700)
SEEN_KEY = "hph.lab.seen"
STAGES = ("ideas", "testing", "ready", "trial", "done")
COUNTS = {"nba": (3, 6, 1, 1), "nhl": (1, 2, 0, 1)}  # ideas, testing, ready, trial; the Done line is checked in words
DONE_TEXT = {"nba": "1 went live · 3 dropped", "nhl": "1 went live · 2 dropped", "all": "2 went live · 5 dropped"}
CODES = re.compile(r"\b(NP\d|q\d{2}|fwd_|R\d+[a-z]?_|AH\d|LVA)\b")
JARGON = re.compile(r"\b(ROI|CLV|EV|z-score|Sharp books)\b")
EMPTY_COPY = {"ideas": "No ideas waiting.", "testing": "Nothing is being tracked on paper right now.", "ready": "Nothing waiting on the Sharp.",
              "trial": "Nothing on trial.", "done": "Nothing finished lately."}
EMPTY_LAB = {"tests": [], "queued": [], "retired_count": 0, "updated": "2026-12-11"}
EMPTY_LEASH = {"units": {"probation_bets": 50}, "scopes": []}
HELD_ONLY_LEASH = {"units": {"probation_bets": 50},
                   "scopes": [{"id": "zh2:*", "markets": "*", "rule": "zh2", "live_from": "2026-12-08", "probation": True}]}
LOCAL = "http://127.0.0.1"

CONTRAST_JS = """(sel) => {
  const lum = (c) => { const [r, g, b] = c.match(/[\\d.]+/g).slice(0, 3).map(Number).map((v) => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
  const el = document.querySelector(sel), row = el.closest('.pipe-row, .pipe-open');
  const a = lum(getComputedStyle(el).color), b = lum(getComputedStyle(row).backgroundColor);
  return (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
}"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def fixture_path(sport, rel):
    """sports/<sport>/<rel> -> the fixture file; NHL lives in nhl/, and data/<name> may sit beside the config folder."""
    base = FIXTURE if sport == "nba" else os.path.join(FIXTURE, "nhl")
    for candidate in (rel, rel[len("data/"):] if rel.startswith("data/") else None):
        if candidate and os.path.isfile(os.path.join(base, candidate)):
            return os.path.join(base, candidate)
    return None


@require_playwright(sync_playwright)
class LabPipeline(unittest.TestCase):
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

    def open(self, sport="nba", width=380, height=700, view="lab", now=NOW, missing=(), abort=(), replace=None, hold=(), seen=None, reduced=False):
        """The Lab as the live site loads it. missing: URL parts answered 404; abort: URL parts whose request fails (self.blocked, edit it to
        let them through); replace: {URL part: body}, JSON or raw text; hold: URL parts left waiting (self.held collects them);
        seen: the saved last-visit stamp."""
        self.held, self.blocked, replace = [], set(abort), replace or {}
        ctx = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce" if reduced else "no-preference")
        self.addCleanup(ctx.close)

        def answer(route):
            url = route.request.url
            path = urlparse(url).path
            if not url.startswith(LOCAL):
                return route.abort()
            if route.request.resource_type == "image":
                return route.fulfill(status=200, content_type="image/png", body=PNG_1X1)
            parts = path.strip("/").split("/")
            if parts[0] != "sports":
                return route.continue_()
            if any(b in path for b in self.blocked):
                return route.abort()
            for part, body in replace.items():
                if part in path:
                    return route.fulfill(status=200, content_type="application/json", body=body if isinstance(body, str) else json.dumps(body))
            if any(m in path for m in missing):
                return route.fulfill(status=404, body="")
            if any(x in path for x in hold):
                return self.held.append(route)
            found = fixture_path(parts[1], "/".join(parts[2:]))
            if not found:
                return route.fulfill(status=404, body="")
            return route.fulfill(status=200, content_type="application/json", path=found)
        ctx.route("**/*", answer)
        page = ctx.new_page()
        page.problems = []
        page.on("pageerror", lambda err: page.problems.append(str(err)))
        page.on("console", lambda msg: page.problems.append(msg.text) if msg.type == "error" and "Failed to load resource" not in msg.text else None)
        init = "localStorage.setItem('pc_sport', '%s');" % sport
        if seen is not None:
            init += "localStorage.setItem('%s', '%s');" % (SEEN_KEY, seen)
        page.add_init_script(init)
        page.goto("http://127.0.0.1:%d/index.html?now=%s#%s" % (self.server.server_address[1], now, view))
        page.wait_for_timeout(RENDER_MS)
        return page

    def row(self, page, stage):
        return page.locator(".pipe-row").nth(STAGES.index(stage))

    def count_of(self, page, stage):
        return self.row(page, stage).locator(".pipe-n").inner_text()

    def done_line(self, page):
        return self.row(page, "done").inner_text().split("\n")[-1]

    def test_a1_the_lab_is_a_sixth_rail_tab_that_fits_and_opens_the_lab(self):
        for width in WIDTHS:
            page = self.open("nba", width, RAIL_TALL_PX, view="picks")
            tabs = page.locator(".tabs .tab")
            self.assertEqual(tabs.count(), RAIL_ITEMS, "%dpx" % width)
            for i in range(RAIL_ITEMS):
                box = tabs.nth(i).bounding_box()
                self.assertGreaterEqual(box["height"], MIN_TAP_PX)
                self.assertLessEqual(box["y"] + box["height"], RAIL_TALL_PX, "%dpx tab %d is clipped" % (width, i))
            lab = page.locator(".tab[data-view=lab]")
            self.assertIn("Lab", lab.get_attribute("aria-label"))
            lab.click()
            page.wait_for_timeout(300)
            self.assertTrue(page.url.endswith("#lab"))
            self.assertEqual(page.locator("h1").inner_text(), "Lab")
            self.assertEqual(self.open("nba", width, view="lab").locator("h1").inner_text(), "Lab")

    def test_a2_the_first_screen_shows_all_five_stages_without_sideways_scroll(self):
        width, height = FIRST_SCREEN
        for sport in ("nba", "nhl"):
            page = self.open(sport, width, height)
            self.assertEqual(page.locator(".pipe-row").count(), len(STAGES))
            last = page.locator(".pipe-row").last.bounding_box()
            self.assertLessEqual(last["y"] + last["height"], height, sport)
        for width in WIDTHS:
            for sport in SPORTS:
                page = self.open(sport, width)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "%dpx %s" % (width, sport))

    def test_a3_every_row_is_a_tappable_size_and_keeps_its_words_inside(self):
        for width in WIDTHS:
            page = self.open("all", width)
            for i in range(len(STAGES)):
                row = page.locator(".pipe-row").nth(i)
                box = row.bounding_box()
                self.assertGreaterEqual(box["height"], MIN_TAP_PX)
                self.assertGreaterEqual(box["width"], MIN_TAP_PX)
                inside = row.evaluate("(r) => [...r.querySelectorAll('.pipe-b *')].every((e) => e.getBoundingClientRect().right <= r.getBoundingClientRect().right + 1)")
                self.assertTrue(inside, "%dpx row %d" % (width, i))
            self.assertEqual(page.evaluate(self.check), [], "%dpx" % width)

    def test_a4_the_counts_match_the_fixture(self):
        for sport, want in COUNTS.items():
            page = self.open(sport)
            self.assertEqual(tuple(int(self.count_of(page, s)) for s in STAGES[:4]), want, sport)
            self.assertEqual(self.done_line(page), DONE_TEXT[sport])

    def test_a5_no_rule_codes_or_jargon_on_the_block(self):
        for sport in SPORTS:
            page = self.open(sport)
            for stage in ("ideas", "trial", "done"):
                self.row(page, stage).click()
                text = page.inner_text(".pipe")
                self.assertIsNone(CODES.search(text), "%s %s: %s" % (sport, stage, text))
                self.assertIsNone(JARGON.search(text), "%s %s: %s" % (sport, stage, text))

    def test_a6_testing_and_ready_filter_the_cards_and_tap_again_clears(self):
        page = self.open("nba")
        testing = self.row(page, "testing")
        testing.click()
        self.assertEqual(testing.get_attribute("aria-pressed"), "true")
        self.assertEqual(page.locator(".lc").count(), COUNTS["nba"][1])
        self.assertEqual(page.locator(".lc .lc-pill.ready").count(), 0)
        testing.click()
        self.assertEqual(testing.get_attribute("aria-pressed"), "false")
        self.assertEqual(page.locator(".lc").count(), 0)
        self.row(page, "ready").click()
        self.assertEqual(page.locator(".lc").count(), 1)
        self.assertEqual(page.locator(".lc .lc-pill.ready").count(), 1)
        self.assertIn("Pro books vs casual books", page.inner_text(".lc"))

    def test_a7_ideas_trial_and_done_open_inline_one_at_a_time(self):
        page = self.open("nba")
        for stage in ("ideas", "trial", "done"):
            self.assertEqual(self.row(page, stage).get_attribute("aria-expanded"), "false")
        self.row(page, "ideas").click()
        self.assertEqual(self.row(page, "ideas").get_attribute("aria-expanded"), "true")
        ideas = page.inner_text("#pipe-open-ideas")
        self.assertEqual(page.locator("#pipe-open-ideas .pipe-it").count(), COUNTS["nba"][0])
        self.assertIn("Waiting since Nov 22", ideas)
        self.assertIn("needs 150 bets to prove", ideas)
        self.row(page, "trial").click()
        self.assertEqual(self.row(page, "ideas").get_attribute("aria-expanded"), "false")
        self.assertEqual(self.row(page, "trial").get_attribute("aria-expanded"), "true")
        self.assertEqual(page.locator(".pipe-open").count(), 1)
        trial = page.inner_text("#pipe-open-trial")
        for words in ("1 of 50 bets", "Started Dec 8", "On hold, being tuned"):
            self.assertIn(words, trial)
        self.assertEqual(page.locator("#pipe-open-trial .lc-meter").count(), 1)
        self.row(page, "done").click()
        done = page.inner_text("#pipe-open-done")
        for words in ("Went live", "Dropped", "Early tip unders", "Total moved, props did not"):
            self.assertIn(words, done)

    def test_a8_all_adds_the_two_sports_and_only_all_wears_badges(self):
        pages = {sport: self.open(sport) for sport in SPORTS}
        for stage, want in zip(STAGES[:4], zip(*(COUNTS[sp] for sp in ("nba", "nhl")))):
            self.assertEqual(int(self.count_of(pages["all"], stage)), sum(want), stage)
        self.assertEqual(self.done_line(pages["all"]), DONE_TEXT["all"])
        self.assertGreater(pages["all"].locator(".pipe .sp-badge").count(), 0)
        for sport in ("nba", "nhl"):
            self.assertEqual(pages[sport].locator(".pipe .sp-badge").count(), 0, sport)

    def test_a9_empty_stages_say_so_and_a_failed_fetch_offers_try_again(self):
        page = self.open("nba", replace={"config/lab.json": EMPTY_LAB, "config/leash.json": EMPTY_LEASH, "lab_retired.jsonl": ""})
        for stage in STAGES:
            self.assertIn(EMPTY_COPY[stage], self.row(page, stage).inner_text())
        for stage in STAGES[:4]:
            self.assertEqual(self.count_of(page, stage), "0")
        page = self.open("nba", abort=("config/lab.json",))
        self.assertIn("Can't load the Lab right now.", page.inner_text("#app"))
        self.assertEqual(page.locator(".pipe-row").count(), 0)
        again = page.locator("button", has_text="Try again")
        self.assertGreaterEqual(again.bounding_box()["height"], MIN_TAP_PX)
        self.blocked.clear()
        again.click()
        page.wait_for_selector(".pipe-row")
        self.assertEqual(self.count_of(page, "ideas"), "3")

    def test_a10_a_skeleton_shows_while_loading_and_reduced_motion_stops_the_meter(self):
        page = self.open("nba", view="picks", hold=("slate.json",))
        page.locator(".tab[data-view=lab]").click()
        page.wait_for_timeout(300)
        self.assertEqual(page.locator(".pipe .skel").count(), len(STAGES))
        self.assertEqual(page.locator(".pipe-row").count(), 0)
        for route in self.held:
            route.fulfill(status=200, content_type="application/json", path=fixture_path("nba", "data/slate.json"))
        page.wait_for_selector(".pipe-row")
        for reduced in (False, True):
            page = self.open("nba", reduced=reduced)
            self.row(page, "trial").click()
            meter = page.locator("#pipe-open-trial .lc-meter i")
            self.assertEqual(meter.evaluate("(e) => getComputedStyle(e).animationName"), "none" if reduced else "lc-fill")
            self.assertEqual(page.locator(".pipe-chev").first.evaluate("(e) => getComputedStyle(e).transitionDuration"), "0s" if reduced else "0.15s")

    def test_a11_show_all_tests_reveals_the_chips_and_every_card(self):
        page = self.open("nba")
        self.assertEqual((page.locator(".lab-chips").count(), page.locator(".lc").count()), (0, 0))
        self.assertGreaterEqual(page.locator(".pipe-all").bounding_box()["height"], MIN_TAP_PX)
        page.locator(".pipe-all").click()
        self.assertEqual(page.locator(".lab-chips").count(), 1)
        with open(os.path.join(FIXTURE, "config", "lab.json"), encoding="utf-8") as fh:
            self.assertEqual(page.locator(".lc").count(), len(json.load(fh)["tests"]))
        page.locator(".pipe-all").click()
        self.assertEqual(page.locator(".lc").count(), 0)

    def test_a13_the_dot_shows_for_something_new_and_clears_when_the_lab_opens(self):
        page = self.open("nba", view="picks", seen="2000-01-01")
        dot = page.locator(".tab[data-view=lab] .dot")
        self.assertTrue(dot.is_visible())
        self.assertEqual(page.locator(".tab[data-view=lab]").get_attribute("aria-label"), "Lab, something new")
        page.locator(".tab[data-view=lab]").click()
        page.wait_for_selector(".pipe-row")
        self.assertFalse(dot.is_visible())
        self.assertGreater(page.evaluate("localStorage.getItem('%s')" % SEEN_KEY), "2000-01-01")
        page.locator(".tab[data-view=picks]").click()
        page.wait_for_timeout(300)
        self.assertFalse(dot.is_visible())
        self.assertEqual(page.locator(".tab[data-view=lab]").get_attribute("aria-label"), "Lab")
        self.assertFalse(self.open("nba", view="picks", seen="2999-01-01").locator(".tab[data-view=lab] .dot").is_visible())

    def test_a14_missing_leash_and_pending_files_break_nothing(self):
        page = self.open("nba", missing=("config/leash.json", "lab_promote_pending.json"))
        self.assertEqual(page.problems, [])
        self.assertEqual((self.count_of(page, "ideas"), self.count_of(page, "testing")), ("3", "6"))
        for stage in ("ready", "trial", "done"):
            self.assertIn("Not loaded", self.row(page, stage).inner_text(), stage)
            self.assertTrue(self.row(page, stage).is_disabled(), stage)

    def test_all_says_which_sport_did_not_load_and_counts_the_other(self):
        page = self.open("all", missing=("sports/nhl/config/leash.json",))
        self.assertEqual(page.problems, [])
        self.assertIn("NHL not loaded.", page.inner_text(".pipe-foot"))
        self.assertEqual((self.count_of(page, "ready"), self.count_of(page, "trial")), ("1", "1"))

    def test_a_published_count_is_shown_and_an_unpublished_one_says_on_trial(self):
        self.assertIn("1 of 50 bets", self.row(self.open("nba"), "trial").inner_text())
        trial = self.row(self.open("nhl"), "trial").inner_text()
        self.assertIn("On trial", trial)
        self.assertNotRegex(trial, r"\d+ of \d+ bets")

    def test_a_held_rule_is_on_hold_even_before_the_status_file_publishes_the_leash(self):
        """NHL's real shape: a probation scope, no kill_gate in status.json, and the rule switched off in config/rules.json."""
        page = self.open("nhl", replace={"config/rules.json": {"zn1": {"active": False}}})
        self.assertEqual(self.count_of(page, "trial"), "0")
        self.assertIn("On hold, being tuned", self.row(page, "trial").inner_text())
        self.assertIn("0 went live", self.row(page, "done").inner_text())
        page = self.open("all", replace={"sports/nhl/config/rules.json": {"zn1": {"active": False}}})
        self.assertEqual(self.count_of(page, "trial"), "1")
        self.assertIn("1 went live", self.row(page, "done").inner_text())

    def test_a_test_past_its_bar_but_still_testing_reads_as_waiting_not_as_a_contradiction(self):
        with open(os.path.join(FIXTURE, "research", "summary.json"), encoding="utf-8") as fh:
            summary = json.load(fh)
        summary["FXS"] = {"w": 100, "l": 60, "units": 9.0}
        row = self.row(self.open("nba", replace={"research/summary.json": summary}), "testing").inner_text()
        self.assertIn("150 of 150 \u00b7 waiting for review", row)
        self.assertNotIn("160 of 150", row)

    def test_a_test_with_a_leash_scope_is_not_waiting_for_review(self):
        page = self.open("nba")
        self.row(page, "ready").click()
        self.assertNotIn("Soft books lag the pros", page.inner_text("#lab-all"))

    def test_a_stale_lab_file_dates_the_subtitle(self):
        self.assertNotIn("Updated", self.open("nba").inner_text(".lab-lede"))
        self.assertIn("Updated Dec 11.", self.open("nba", now="2026-12-20T12:00:00-05:00").inner_text(".lab-lede"))

    def test_names_read_clearly_on_the_card(self):
        page = self.open("nba")
        for sel in (".pipe-nm", ".pipe-t"):
            self.assertGreaterEqual(page.evaluate(CONTRAST_JS, sel), MIN_CONTRAST, sel)
        self.row(page, "ideas").click()
        self.assertGreaterEqual(page.evaluate(CONTRAST_JS, ".pipe-it-m"), MIN_CONTRAST)

    def test_every_state_fits_at_phone_widths(self):
        problems = []
        for width in WIDTHS:
            for sport in SPORTS:
                page = self.open(sport, width)
                for stage in ("ideas", "trial", "done"):
                    self.row(page, stage).click()
                    problems += ["%dpx %s %s: %s %s" % (width, sport, stage, p["kind"], p["where"]) for p in page.evaluate(self.check)]
                page.locator(".pipe-all").click()
                problems += ["%dpx %s all tests: %s %s" % (width, sport, p["kind"], p["where"]) for p in page.evaluate(self.check)]
        self.assertEqual(sorted(set(problems)), [])


if __name__ == "__main__":
    unittest.main()
