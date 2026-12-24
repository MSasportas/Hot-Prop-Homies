"""v2.0 live rule: Pinnacle moves alone (config pin_solo), and the behind-the-scenes Pinnacle price judge (watch.pin_judge)."""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
sys.path.insert(0, HERE)
import notify  # noqa: E402
from world import World, book  # noqa: E402

OTHERS = ["draftkings", "fanduel", "betmgm", "betonlineag", "novig", "betrivers"]
LUKA = "Luka Doncic"


def write(w, at, hr, pin, others, n_others=6, dk=None, dk_link=True):
    """hr / pin / others: (over, under) for Luka rebounds 7.5. dk: DraftKings' prices (default: same as the other books)."""
    bms = [book("hardrockbet", [(LUKA, 7.5) + hr], at, link=True), book("pinnacle", [(LUKA, 7.5) + pin], at)]
    bms += [book(b, [(LUKA, 7.5) + (dk if (b == "draftkings" and dk) else others)], at, link=(b == "draftkings" and dk_link))
            for b in OTHERS[:n_others]]
    w.write_odds("odds_lal_utah.json", {"id": "ev401909861", "bookmakers": bms})


class TestPinSolo(unittest.TestCase):
    def setUp(self):
        self.w = World(rule="pin_solo")

    def tearDown(self):
        self.w.close()

    def shown(self):
        return [e for e in self.w.events() if e["t"] == "shown"]

    def test_pinnacle_moves_alone_makes_a_pick(self):
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")                         # B read: nothing to compare yet
        self.assertEqual(self.shown(), [])
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115))
        self.w.run("2026-10-25T16:16:00-04:00")                         # C read: Pinnacle moved the under alone
        sh = self.shown()
        # v2.6 (Matt): one Hard Rock pick (graded at -120); DraftKings -115 passed the same check, so it adds a DraftKings button
        self.assertEqual(len(sh), 1)
        p = sh[0]["pick"]
        self.assertEqual((p["rule"], p["side"], p["price"], p["read"], p["book"]), ("pin_solo", "under", -120, "C", "hardrock"))
        self.assertEqual({k: v["price"] for k, v in p["books"].items()}, {"hardrock": -120, "draftkings": -115})
        self.assertGreater(p["pin_after"], p["pin_before"] + 0.02)
        self.assertIn("Pinnacle moved the under", p["reason"])
        self.assertEqual(p["window"], "90 → 45 min")                    # B read -> C read
        self.assertGreaterEqual(p["ev_vs_pin"], 0.0)                      # HR -120 vs Pinnacle's fair price (Pinnacle -149)
        s = self.w.read("slate.json")
        sp = s["picks"][0]
        txt = notify.pick_line(sp)
        self.assertIn("Pinnacle moved", txt)
        self.assertIn("Hard Rock -120", txt)
        self.assertIn("DraftKings -115", txt)
        self.assertEqual((sp["links"]["hardrock"]["price"], sp["links"]["draftkings"]["price"]), (-120, -115))
        # a later read with Pinnacle back where it was does not pull it (a pick is a signal, frozen)
        write(self.w, "2026-10-25T20:40:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T16:41:00-04:00")
        self.assertFalse([e for e in self.w.events() if e["t"] == "pulled"])

    def set_suspended_sides(self, sides):
        cfg = json.load(open(self.w.config))
        cfg["pin_solo"]["suspended_sides"] = sides
        json.dump(cfg, open(self.w.config, "w"))

    def run_under_move(self):
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115))
        self.w.run("2026-10-25T16:16:00-04:00")

    def test_suspended_side_makes_no_pick_for_that_market_and_side(self):
        self.set_suspended_sides({"rebounds": ["under"]})
        self.run_under_move()
        self.assertEqual(self.shown(), [])

    def test_suspended_side_leaves_the_other_side_and_other_markets_live(self):
        self.set_suspended_sides({"rebounds": ["over"], "threes": ["under"]})
        self.run_under_move()
        self.assertEqual([e["pick"]["side"] for e in self.shown()], ["under"])

    def test_live_config_pulls_threes_unders_only(self):
        cfg = json.load(open(os.path.join(os.path.dirname(HERE), "config", "rules.json")))
        self.assertEqual(cfg["pin_solo"]["suspended_sides"], {"threes": ["under"]})
        self.assertFalse(cfg["pin_solo"].get("suspended_markets"))

    def test_others_moving_no_longer_matters(self):
        # v2.5 (Matt): the other books moved with Pinnacle; only Pinnacle and the pick book's same line matter now.
        # DraftKings moved to -135 (worse than Pinnacle's fair price): Hard Rock alone, with only a Hard Rock button
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (105, -135))
        self.w.run("2026-10-25T16:16:00-04:00")
        sh = self.shown()
        self.assertEqual(len(sh), 1)
        p = sh[0]["pick"]
        self.assertEqual((p["price"], p["book"], list(p["books"])), (-120, "hardrock", ["hardrock"]))
        lk = self.w.read("slate.json")["picks"][0]["links"]
        self.assertIsNotNone(lk["hardrock"])
        self.assertTrue(lk["draftkings"]["url"].startswith("https://sportsbook.draftkings.com/"))   # same line: link kept for the page
        self.assertIs(lk["draftkings"]["qualifies"], False)                                          # but its price did not pass
        self.assertNotIn("DraftKings", notify.pick_line(self.w.read("slate.json")["picks"][0]))     # Discord: only a book that passed

    def test_draftkings_link_changes_nothing_but_the_link(self):
        # Matt, 2026-11-20: a DraftKings link for every same-line pick is a convenience only. Same inputs with and without
        # DraftKings' link in the feed (its price passing, and not passing): the Record, the events and every pick field
        # except `links` come out the same.
        for dk, qualifies in ((None, True), ((105, -135), False)):
            out = []
            for dk_link in (True, False):
                w = World(rule="pin_solo")
                try:
                    write(w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115), dk=dk, dk_link=dk_link)
                    w.run("2026-10-25T15:31:00-04:00")
                    write(w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115), dk=dk, dk_link=dk_link)
                    w.run("2026-10-25T16:16:00-04:00")
                    slate = w.read("slate.json")
                    links = [p.pop("links") for p in slate["picks"]]
                    out.append((slate["picks"], w.read("record.json"), w.events(), links))
                finally:
                    w.close()
            with_link, without_link = out
            self.assertEqual(len(with_link[0]), 1)
            self.assertEqual(with_link[:3], without_link[:3])
            self.assertIs(with_link[3][0]["draftkings"]["qualifies"], qualifies)
            self.assertIsNone(without_link[3][0]["draftkings"])

    def test_draftkings_alone_makes_no_pick(self):
        # v2.6 (Matt): Hard Rock -150 is worse than fair; DraftKings -110 passing alone is not a pick (DraftKings only adds a button)
        write(self.w, "2026-10-25T19:30:00Z", (115, -150), (-102, -118), (-105, -115), dk=(-110, -110))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (115, -150), (112, -149), (-105, -115), dk=(-110, -110))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(self.shown(), [])

    def test_better_than_pinnacle_posted_but_under_fair_no_pick(self):
        # v2.3 (Matt): HR -135 beats Pinnacle's posted -149 by 2+ pts, but Pinnacle's FAIR price on the under is about -127
        # (its margin removed), so HR is still worse than fair -> no pick
        write(self.w, "2026-10-25T19:30:00Z", (105, -135), (-102, -118), (-105, -115), dk=(105, -135))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (105, -135), (112, -149), (-105, -115), dk=(105, -135))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(self.shown(), [])

    def test_hard_rock_worse_than_pinnacle_no_pick(self):
        # Pinnacle moved the under to -149 alone, but Hard Rock's under is -150 (worse than Pinnacle) -> no pick
        write(self.w, "2026-10-25T19:30:00Z", (115, -150), (-102, -118), (-105, -115), dk=(115, -155))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (115, -150), (112, -149), (-105, -115), dk=(115, -155))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(self.shown(), [])

    def test_rule_change_takes_down_open_pick(self):
        # a pick shown under v2.1 (no gap gate) that fails the 2-pt gap is pulled (rule_change) and leaves the Tonight list
        cfg = json.load(open(self.w.config))
        cfg["pin_solo"].pop("min_gap_vs_pin", None)
        cfg["pin_solo"].pop("min_ev_vs_pin", None)
        json.dump(cfg, open(self.w.config, "w"))
        write(self.w, "2026-10-25T19:30:00Z", (115, -150), (-102, -118), (-105, -115), dk=(115, -150))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (115, -150), (112, -149), (-105, -115), dk=(115, -150))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(len(self.shown()), 1)
        cfg["pin_solo"]["min_gap_vs_pin"] = 0.02
        json.dump(cfg, open(self.w.config, "w"))
        self.w.run("2026-10-25T16:20:00-04:00")
        pulled = [e for e in self.w.events() if e["t"] == "pulled"]
        self.assertEqual([e["code"] for e in pulled], ["rule_change"])
        # 2026-11-04 (Matt): a pulled pick stays listed, marked pulled, on the slate and in the Record (never deleted)
        self.assertEqual([p["pulled"]["code"] for p in self.w.read("slate.json")["picks"]], ["rule_change"])
        entries = [e for n in self.w.read("record.json")["nights"] for e in n["entries"]]
        self.assertEqual([bool(e.get("pulled")) for e in entries], [True])

    def test_game_checks_and_final(self):
        # Matt 2026-11-02: each game says when it was checked and when no more checks can make a pick
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        g = [x for x in self.w.read("slate.json")["games"] if x["id"] == "401909861"][0]
        self.assertEqual(([c["read"] for c in g["checks"]], g["final"]), (["B"], False))
        self.assertIsNotNone(g["next_check_at"])
        write(self.w, "2026-10-25T20:40:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T16:41:00-04:00")                         # the 20-minute (last) check
        g = [x for x in self.w.read("slate.json")["games"] if x["id"] == "401909861"][0]
        self.assertEqual((g["final"], g["picks"], g["next_check_at"]), (True, 0, None))
        self.assertEqual(g["last_check_at"], "2026-10-25T16:41:00-04:00")

    def test_few_other_books_still_a_pick(self):
        # v2.5: how many other books quote the line no longer matters (was: at least 4)
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115), n_others=1)
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115), n_others=1)
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual([e["pick"]["book"] for e in self.shown()], ["hardrock"])

    def test_small_move_no_pick(self):
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (-100, -120), (-105, -115))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(self.shown(), [])

    def test_line_removed_pulls(self):
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115))
        self.w.run("2026-10-25T16:16:00-04:00")
        at = "2026-10-25T20:40:00Z"
        bms = [book("hardrockbet", [("Lauri Markkanen", 6.5, -110, -110)], at), book("pinnacle", [(LUKA, 7.5, 112, -149)], at)]
        self.w.write_odds("odds_lal_utah.json", {"id": "ev401909861", "bookmakers": bms})
        self.w.run("2026-10-25T16:41:00-04:00")
        pulled = [e for e in self.w.events() if e["t"] == "pulled"]
        self.assertEqual([e["code"] for e in pulled], ["line_gone"])

    def test_draftkings_keeping_the_line_does_not_save_a_hard_rock_pick(self):
        # v2.6: the pick is a Hard Rock pick; Hard Rock takes the line down -> pulled, even if DraftKings still has it
        write(self.w, "2026-10-25T19:30:00Z", (-110, -120), (-102, -118), (-105, -115))
        self.w.run("2026-10-25T15:31:00-04:00")
        write(self.w, "2026-10-25T20:15:00Z", (-110, -120), (112, -149), (-105, -115))
        self.w.run("2026-10-25T16:16:00-04:00")
        self.assertEqual(len(self.shown()), 1)
        at = "2026-10-25T20:40:00Z"
        bms = [book("hardrockbet", [("Lauri Markkanen", 6.5, -110, -110)], at), book("pinnacle", [(LUKA, 7.5, 112, -149)], at),
               book("draftkings", [(LUKA, 7.5, -105, -115)], at)]
        self.w.write_odds("odds_lal_utah.json", {"id": "ev401909861", "bookmakers": bms})
        self.w.run("2026-10-25T16:41:00-04:00")
        self.assertEqual([e["code"] for e in self.w.events() if e["t"] == "pulled"], ["line_gone"])

    def test_price_judge_is_behind_the_scenes_only(self):
        # Hard Rock under +105 vs Pinnacle fair under ~55%: +13% vs Pinnacle; no move between reads -> no live pick
        write(self.w, "2026-10-25T19:30:00Z", (-135, 105), (110, -130), (-110, -110))
        self.w.run("2026-10-25T15:31:00-04:00")
        self.assertEqual(self.shown(), [])
        flags = [json.loads(l) for l in open(os.path.join(self.w.data, "watch", "pin_judge", "flags.jsonl"))]
        self.assertEqual([(f["player"], f["side"], f["price"]) for f in flags], [(LUKA, "under", 105)])
        summ = self.w.read("watch", "pin_judge", "summary.json")
        t = summ["total"]
        self.assertEqual(t["w"] + t["l"] + t["push"] + t["void"] + t["pending"], 1)   # Oct 25 is in the seed, so it may grade
        self.assertFalse(os.path.exists(os.path.join(self.w.data, "record", "events.jsonl")) and self.w.events())
        self.w.run("2026-10-25T15:41:00-04:00")                         # same night: flagged once
        self.assertEqual(len(open(os.path.join(self.w.data, "watch", "pin_judge", "flags.jsonl")).readlines()), 1)

    def test_rules_sheet(self):
        self.w.run("2026-10-25T09:31:00-04:00")
        lines = " ".join(self.w.read("rules.json")["lines"])
        self.assertIn("Pinnacle", lines)
        self.assertIn("-200", lines)


if __name__ == "__main__":
    unittest.main()
