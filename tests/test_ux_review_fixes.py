"""Dec 10 phone review: the fixes that can be checked from the rendered page, at phone widths, on the frozen real snapshots."""
import functools
import http.server
import json
import os
import re
import threading
import unittest
from urllib.parse import urlparse

from browser_guard import launch_chromium, require_playwright
from test_pick_cards import PNG_1X1, ROOT, SNAPSHOT_FILES, now_param

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

PHONE_WIDTHS = (320, 380, 430)
WIDTHS = tuple(int(w) for w in os.environ.get("PAGE_CHECK_WIDTHS", "").split(",") if w) or PHONE_WIDTHS
SNAPSHOT = "real-snapshot-open"
GAMES_FIXTURE = "games-nhl"
RENDER_MS = 700
OLD_SLATE_WAIT_MS = 4500  # longer than the one-second live tick plus a feed round trip, so the line has been rewritten if it is going to be
MIN_TAP_PX = 44
MIN_CALENDAR_CELL_WIDTH_PX = 28
MIN_BADGE_GAP_PX = 6
MIN_CONTRAST = 4.5
DESKTOP_WIDTHS = (1024, 1440)
PICKS_COLUMN_MAX_PX = 640
TAB_VIEWS = ("picks", "live", "games", "record", "info", "lab", "hq")
SPORTS = ("all", "nba", "nhl")
# the type scale (D1) plus the 10px chart numerals and rail labels; radii in px, 50% for circles, 999 for pills
FONT_SIZES = {10, 11, 12, 13, 14, 16, 18, 20, 26, 38}
RADII = {0, 4, 8, 16, 999}
INTERNAL_CODES = re.compile(r"\b(NP1|np1|Q24|q24|Probation)\b")

TAP_TARGETS_JS = """() => [...document.querySelectorAll('#app button, #app a[href], #app [role=button], .tabs button, .tabs a')]
  .filter((e) => e.offsetParent !== null && !e.closest('.cal') && !e.closest('p') && !e.closest('.cd'))
  .map((e) => { const r = e.getBoundingClientRect(); return { label: (e.getAttribute('aria-label') || e.innerText || e.className).trim().slice(0, 40), h: Math.round(r.height) }; })
  .filter((x) => x.h < %d)""" % MIN_TAP_PX

TYPE_AUDIT_JS = """() => {
  const sizes = new Set(), radii = new Set(), orbitronDigits = [];
  for (const el of document.querySelectorAll('#app *')) {
    const cs = getComputedStyle(el);
    if (!el.offsetParent) continue;
    const own = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).map((n) => n.textContent).join('');
    if (own) {
      sizes.add(parseFloat(cs.fontSize));
      if (/orbitron/i.test(cs.fontFamily) && /\\d/.test(own)) orbitronDigits.push(own.trim().slice(0, 30));
    }
    for (const side of ['borderTopLeftRadius', 'borderTopRightRadius', 'borderBottomLeftRadius', 'borderBottomRightRadius']) {
      const v = cs[side];
      if (v.endsWith('%')) continue;
      radii.add(Math.min(parseFloat(v), 999));
    }
  }
  return { sizes: [...sizes], radii: [...radii], orbitronDigits };
}"""

CONTRAST_JS = """(sel) => {
  const lum = (c) => { const [r, g, b] = c.match(/[\\d.]+/g).slice(0, 3).map(Number).map((v) => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
  const el = document.querySelector(sel);
  if (!el) return null;
  const cs = getComputedStyle(el), a = lum(cs.color), b = lum(cs.backgroundColor);
  return (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
}"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@require_playwright(sync_playwright)
class UxReviewFixes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(QuietHandler, directory=ROOT)
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.play = sync_playwright().start()
        cls.browser = launch_chromium(cls.play, cls.server)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.play.stop()
        cls.server.shutdown()

    def open(self, view="picks", sport="all", width=380, down=(), bad_json=(), now=None, height=900):
        """The frozen snapshot, served as the live page fetches it; `down` sports answer 404, `bad_json` sports answer unparseable text."""
        ctx = self.browser.new_context(viewport={"width": width, "height": height})
        ctx.route("**/*", lambda route: route.fulfill(status=200, content_type="image/png", body=PNG_1X1) if route.request.resource_type == "image" else route.continue_())

        def answer(route):
            parts = urlparse(route.request.url).path.strip("/").split("/")
            sp = parts[1]
            if sp in down:
                return route.fulfill(status=404, body="")
            if sp in bad_json:
                return route.fulfill(status=200, content_type="application/json", body="{not json")
            path = os.path.join(ROOT, "fixtures", SNAPSHOT, sp, parts[-1]) if parts[2] == "data" and parts[-1] in SNAPSHOT_FILES else None
            if path and os.path.exists(path):
                return route.fulfill(status=200, content_type="application/json", path=path)
            return route.fulfill(status=404, body="")
        ctx.route("**/sports/**", answer)
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
        clock = now or now_param(SNAPSHOT, sport).replace("&now=", "")
        page.goto("http://127.0.0.1:%d/index.html?now=%s#%s" % (self.server.server_address[1], clock, view))
        page.wait_for_timeout(RENDER_MS)
        self.addCleanup(ctx.close)
        return page

    def test_no_tab_scrolls_sideways_in_any_sport(self):
        for width in WIDTHS:
            for sport in SPORTS:
                for view in TAB_VIEWS:
                    page = self.open(view, sport, width)
                    overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    self.assertLessEqual(overflow, 0, "%s %s at %dpx" % (view, sport, width))

    def test_one_feed_down_in_all_says_so_and_retry_reloads(self):
        for width in WIDTHS:
            for view, body in (("picks", "Showing NBA only."), ("live", "Showing NBA only."), ("games", "Showing NBA games only."), ("record", "These totals are NBA only.")):
                page = self.open(view, "all", width, down=("nhl",))
                banner = page.locator(".banner[role=status]", has_text="didn't load")
                self.assertEqual(banner.count(), 1, "%s %dpx" % (view, width))
                text = banner.inner_text()
                self.assertIn("NHL didn't load.", text)
                self.assertIn(body, text)
                self.assertGreaterEqual(banner.locator("button", has_text="Retry").bounding_box()["height"], MIN_TAP_PX)
        page = self.open("picks", "nba", WIDTHS[0], down=("nhl",))
        self.assertEqual(page.locator(".banner", has_text="didn't load").count(), 0)

    def test_error_copy_never_says_file(self):
        for width in WIDTHS:
            for kind in ({"down": ("nba", "nhl")}, {"bad_json": ("nba", "nhl")}):
                page = self.open("picks", "all", width, **kind)
                self.assertNotRegex(page.inner_text("#app"), r"\bfile\b", "%s %dpx" % (kind, width))
            page = self.open("record", "all", width, down=("nba", "nhl"))
            self.assertNotRegex(page.inner_text("#app"), r"\bfile\b")
            page = self.open("info", "all", width, down=("nba", "nhl"))
            info = page.inner_text("#app")
            self.assertNotRegex(info, r"\bfile\b")
            self.assertNotIn("not on file", info)
            self.assertRegex(info, r"(Couldn't load picks\. Trying again\.|Can't load the picks\. Check your connection\.)")

    def test_the_record_header_is_one_short_word_and_graded_matches_the_wl(self):
        for width in WIDTHS:
            page = self.open("record", "all", width)
            h1 = page.locator(".hdr h1")
            self.assertEqual(h1.inner_text().strip(), "Record")
            self.assertLessEqual(h1.bounding_box()["height"], 30, "heading wraps at %dpx" % width)
            text = page.inner_text("#app")
            match = re.search(r"(\d+)-(\d+)\s*\n?.*?(\d+) graded", text, re.S)
            if match:
                self.assertEqual(int(match.group(1)) + int(match.group(2)), int(match.group(3)))

    def test_calendar_text_is_legible_and_cells_are_tappable(self):
        for width in WIDTHS:
            page = self.open("record", "all", width)
            cells = page.locator(".cd")
            self.assertGreater(cells.count(), 0)
            floor = 11 if width >= 360 else 10
            for cell in cells.all():
                box = cell.bounding_box()
                self.assertGreaterEqual(box["height"], MIN_TAP_PX, "%dpx cell height" % width)
                self.assertGreaterEqual(box["width"], MIN_CALENDAR_CELL_WIDTH_PX, "%dpx cell width" % width)
                sizes = cell.evaluate("(el) => [...el.querySelectorAll('*')].filter((e) => e.textContent.trim() && !e.children.length).map((e) => parseFloat(getComputedStyle(e).fontSize))")
                self.assertTrue(all(s >= floor for s in sizes), "%dpx calendar text %s" % (width, sizes))
            for sel in (".rf-btn", ".cswb", ".mnav"):
                for el in page.locator(sel).all():
                    self.assertGreaterEqual(el.bounding_box()["height"], MIN_TAP_PX, "%s at %dpx" % (sel, width))

    def test_every_control_is_at_least_44px_tall(self):
        for width in WIDTHS:
            for view in ("picks", "live", "games", "record", "info"):
                page = self.open(view, "all", width)
                self.assertEqual(page.evaluate(TAP_TARGETS_JS), [], "%s at %dpx" % (view, width))

    def test_type_sizes_and_radii_stay_on_the_scale_and_orbitron_draws_no_digits(self):
        for view in ("picks", "live", "record", "info"):
            page = self.open(view, "all", 380)
            audit = page.evaluate(TYPE_AUDIT_JS)
            self.assertEqual(sorted(set(audit["sizes"]) - FONT_SIZES), [], "%s font sizes" % view)
            self.assertEqual(sorted(set(audit["radii"]) - RADII), [], "%s radii" % view)
            self.assertEqual(audit["orbitronDigits"], [], "%s Orbitron digits" % view)

    def test_record_breakdown_rows_are_tappable_at_every_phone_width(self):
        for sport in SPORTS:
            for width in PHONE_WIDTHS:
                ctx = self.browser.new_context(viewport={"width": width, "height": 900})
                self.addCleanup(ctx.close)
                page = ctx.new_page()
                page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
                page.goto("http://127.0.0.1:%d/index.html#record" % self.server.server_address[1])
                page.wait_for_timeout(RENDER_MS)
                for i in range(page.locator(".cswb").count() or 1):
                    if page.locator(".cswb").count():
                        page.locator(".cswb").nth(i).click()
                        page.wait_for_timeout(RENDER_MS // 2)
                    rows = page.locator("button.tr.tap")
                    for j in range(rows.count()):
                        self.assertGreaterEqual(rows.nth(j).bounding_box()["height"], MIN_TAP_PX, "%s %dpx row %d" % (sport, width, j))

    def test_lab_card_names_with_digits_do_not_use_orbitron(self):
        for sport in SPORTS:
            for width in WIDTHS:
                ctx = self.browser.new_context(viewport={"width": width, "height": 900})
                self.addCleanup(ctx.close)
                page = ctx.new_page()
                page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
                page.goto("http://127.0.0.1:%d/index.html#lab" % self.server.server_address[1])
                page.wait_for_timeout(RENDER_MS)
                page.locator(".pipe-all").click()
                names = page.locator(".lc-nm")
                self.assertGreater(names.count(), 0, "%s lab has cards" % sport)
                self.assertEqual(page.evaluate(TYPE_AUDIT_JS)["orbitronDigits"], [], "%s %dpx" % (sport, width))

    def test_literal_scrim_and_deep_surface_colours_live_only_in_root(self):
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as fh:
            html = fh.read()
        root_end = html.index("}", html.index(":root{"))
        for literal in ("#110f1f", "rgba(5,4,12"):
            self.assertEqual([m.start() for m in re.finditer(re.escape(literal), html, re.I) if m.start() > root_end], [], literal)

    def test_the_pink_button_and_count_badges_clear_contrast(self):
        for width in WIDTHS:
            page = self.open("picks", "all", width)
            for sel in (".btn.primary", ".tab .cnt"):
                ratio = page.evaluate(CONTRAST_JS, sel)
                if ratio is not None:
                    self.assertGreaterEqual(ratio, MIN_CONTRAST, "%s at %dpx" % (sel, width))

    def test_the_sport_tag_never_touches_the_name_beside_it(self):
        page = self.open("picks", "all", 380)
        badges = page.locator(".sp-badge")
        self.assertGreater(badges.count(), 0)
        for badge in badges.all():
            gap = badge.evaluate("""(el) => { const n = el.nextSibling || el.nextElementSibling; if (!n) return 99;
              const r = document.createRange(); r.selectNodeContents(n); const a = el.getBoundingClientRect(), b = r.getBoundingClientRect();
              return b.width ? b.left - a.right : 99; }""")
            self.assertGreaterEqual(gap, MIN_BADGE_GAP_PX)

    def test_cards_show_direction_as_a_word_and_never_an_internal_code(self):
        for width in WIDTHS:
            page = self.open("picks", "all", width)
            text = page.inner_text("#app")
            self.assertNotRegex(text, INTERNAL_CODES)
            self.assertNotRegex(text, r"\b[OU] \d+(\.\d+)?\b")
            self.assertEqual(page.locator(".stat-pick .sp-line-row .dir").count(), page.locator(".stat-pick").count())

    def test_no_view_shows_an_internal_rule_code_on_the_committed_data(self):
        """The Record's by-rule rows carry the rule name from the data file; every tab, every sport, breakdown rows opened."""
        for sport in SPORTS:
            for view in TAB_VIEWS:
                ctx = self.browser.new_context(viewport={"width": 380, "height": 900})
                self.addCleanup(ctx.close)
                page = ctx.new_page()
                page.add_init_script("localStorage.setItem('pc_sport', '%s')" % sport)
                page.goto("http://127.0.0.1:%d/index.html#%s" % (self.server.server_address[1], view))
                page.wait_for_timeout(RENDER_MS)
                for i in range(page.locator(".cswb").count() or 1):
                    if page.locator(".cswb").count():
                        page.locator(".cswb").nth(i).click()
                        page.wait_for_timeout(RENDER_MS // 2)
                    self.assertNotRegex(page.inner_text("#app"), INTERNAL_CODES, "%s %s" % (view, sport))

    def test_phone_actions_stack_at_320_and_share_a_row_above_it(self):
        for width in WIDTHS:
            page = self.open("picks", "nhl", width)
            card = page.locator(".stat-pick").first
            bet, add = card.locator(".sp-cta-bet").bounding_box(), card.locator(".sp-cta-add").bounding_box()
            self.assertGreaterEqual(bet["height"], MIN_TAP_PX)
            self.assertGreaterEqual(add["height"], MIN_TAP_PX)
            stacked = add["y"] >= bet["y"] + bet["height"] - 1
            self.assertEqual(stacked, width < 360, "%dpx" % width)

    def test_escape_closes_the_slip_sheet_and_gives_focus_back(self):
        page = self.open("picks", "nhl", 380)
        page.locator(".stat-pick .sp-cta-add").first.click()
        page.locator(".ph-slip-open").first.click()
        self.assertGreater(page.locator(".ph-slip-sheet").count(), 0)
        page.keyboard.press("Escape")
        page.wait_for_selector(".ph-slip-sheet", state="detached")
        self.assertEqual(page.evaluate("document.activeElement.className"), "btn primary ph-slip-open")

    def test_info_links_to_lab_and_hq_and_hq_has_a_way_back(self):
        for width in WIDTHS:
            page = self.open("info", "all", width)
            row = page.locator(".more-row")
            self.assertEqual(row.count(), 1)
            for name, hash_ in (("Lab", "#lab"), ("HQ", "#hq")):
                page = self.open("info", "all", width)
                link = page.locator(".more-row button", has_text=name)
                self.assertGreaterEqual(link.bounding_box()["height"], MIN_TAP_PX)
                link.click()
                page.wait_for_timeout(300)
                self.assertTrue(page.url.endswith(hash_))
                if name == "Lab":
                    self.assertEqual(page.locator(".back-info").count(), 0, "Lab is a rail tab: it has no Back to Info")
                    self.assertEqual(page.locator(".tab[data-view=lab]").get_attribute("aria-current"), "page")
                    continue
                page.locator(".back-info").click()
                page.wait_for_timeout(300)
                self.assertTrue(page.url.endswith("#info"))

    def test_an_old_slate_on_live_is_dated_not_called_today(self):
        for width in WIDTHS:
            page = self.open("live", "all", width, now="2026-12-20T12:00:00-05:00")
            head = page.locator(".tonight-t").first.inner_text()
            self.assertNotIn("Today", head)
            self.assertNotIn("Tonight", head)
            self.assertRegex(head, r"^[A-Z][a-z]{2} \d+")

    def test_an_old_slate_on_live_keeps_not_updating_and_no_live_dot_after_the_live_tick_runs(self):
        for width in WIDTHS:
            page = self.open("live", "all", width, now="2026-12-20T12:00:00-05:00")
            page.wait_for_timeout(OLD_SLATE_WAIT_MS)
            self.assertEqual(page.locator("#lvupd").inner_text(), "Not updating", "%dpx" % width)
            self.assertEqual(page.locator("#app").inner_text().count("Getting live scores"), 0)
            self.assertGreaterEqual(page.locator(".tab .dot.ok").count(), 1, "the Live dot is in the rail, hidden")
            self.assertTrue(page.locator(".tab .dot.ok").evaluate_all("(els) => els.every((e) => e.hidden || e.offsetParent === null)"), "%dpx live dot" % width)

    def test_hq_has_no_pink_status_dot_and_no_empty_dash_rows(self):
        page = self.open("hq", "all", 380)
        self.assertEqual(page.locator("#app .live.bad").evaluate_all("(els) => els.map((e) => getComputedStyle(e).backgroundColor)").count("rgb(214, 19, 111)"), 0)
        self.assertNotRegex(page.inner_text("#app"), r":\s*—")

    def test_the_picks_column_stays_narrow_on_desktop(self):
        for width in DESKTOP_WIDTHS:
            page = self.open("picks", "nhl", width, height=900)
            card = page.locator(".stat-pick").first.bounding_box()
            self.assertLessEqual(card["width"], PICKS_COLUMN_MAX_PX, "%dpx" % width)
            self.assertLessEqual(page.locator(".stat-pick .sp-cta-bet").first.bounding_box()["width"], PICKS_COLUMN_MAX_PX)

    def open_games_fixture(self, width):
        ctx = self.browser.new_context(viewport={"width": width, "height": 900})
        ctx.route("**/*", lambda route: route.fulfill(status=200, content_type="image/png", body=PNG_1X1) if route.request.resource_type == "image" else route.continue_())
        page = ctx.new_page()
        page.add_init_script("localStorage.setItem('pc_sport', 'nhl')")
        page.goto("http://127.0.0.1:%d/index.html?fixture=%s#games" % (self.server.server_address[1], GAMES_FIXTURE))
        page.wait_for_timeout(RENDER_MS)
        self.addCleanup(ctx.close)
        return page

    def test_phone_back_walks_player_then_game_then_list_on_games(self):
        for width in WIDTHS:
            page = self.open_games_fixture(width)
            page.locator(".gl .gm").first.click()
            page.wait_for_selector(".ph-game-chip")
            page.locator(".ph-pcard").first.click()
            page.wait_for_selector(".ph-back")
            page.go_back()
            page.wait_for_selector(".ph-game-chip")
            self.assertEqual(page.locator(".ph-pcard").count() > 0, True, "back from the player lands on the game at %dpx" % width)
            page.go_back()
            page.wait_for_selector(".gl .gm")
            self.assertTrue(page.url.endswith("#games"))

    def test_the_under_button_reads_the_word_and_the_bare_line(self):
        for width in WIDTHS:
            page = self.open_games_fixture(width)
            page.locator(".gl .gm").first.click()
            page.wait_for_selector(".ph-game-chip")
            page.locator(".ph-pcard").first.click()
            page.wait_for_selector(".ph-ou-btn")
            texts = page.locator(".ph-ou-btn").all_inner_texts()
            self.assertTrue(any("UNDER" in t.upper() for t in texts), texts)
            for text in texts:
                self.assertNotRegex(text, r"\bo\d", "%dpx" % width)

    def test_scrolling_chip_rows_fade_at_the_right_edge_until_the_end(self):
        page = self.open_games_fixture(320)
        page.locator(".gl .gm").first.click()
        page.wait_for_selector(".ph-stat-tabs")
        row = page.locator(".ph-stat-tabs")
        scrolls = row.evaluate("(el) => el.scrollWidth > el.clientWidth + 1")
        if scrolls:
            self.assertIn("fade-r", row.get_attribute("class"))
            row.evaluate("(el) => { el.scrollLeft = el.scrollWidth; el.dispatchEvent(new Event('scroll')); }")
            page.wait_for_timeout(100)
            self.assertNotIn("fade-r", row.get_attribute("class"))


if __name__ == "__main__":
    unittest.main()
