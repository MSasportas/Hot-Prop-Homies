"""QA v2.0: pin_solo must match research F7 (run3_pin_alone.py): Hard Rock quotes the SAME line on both reads."""
import json
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import engine  # noqa: E402

CFG = json.load(open(os.path.join(ROOT, "config", "rules.json")))
BOOKS = ["draftkings", "fanduel", "betmgm", "espnbet", "betrivers"]


def outs(line, over, under):
    return [{"name": "P One", "pid": "1", "team": "AAA", "side": "over", "line": line, "price": over},
            {"name": "P One", "pid": "1", "team": "AAA", "side": "under", "line": line, "price": under}]


def fetch(read, at, hr_line, pin_over, pin_under):
    others = {b: {"rebounds": {"outcomes": outs(7.5, -110, -110)}} for b in BOOKS}
    others["pinnacle"] = {"rebounds": {"outcomes": outs(7.5, pin_over, pin_under)}}
    return {"game_id": "g1", "away": "AAA", "home": "BBB", "read": read, "at": at,
            "markets": {"rebounds": {"last_update": at, "outcomes": outs(hr_line, -110, -110)}}, "others": others}


class Ctx:
    cfg, people = CFG, {}
    games = {"g1": {"id": "g1", "home": "BBB", "away": "AAA"}}

    def eligible(self, *a):
        return None


class TestPinSoloMatchesResearch(unittest.TestCase):
    def test_qualifies_when_hard_rock_line_same_on_both_reads(self):
        a = fetch("A", "2026-10-28T11:00:00-04:00", 7.5, -105, -115)
        b = fetch("B", "2026-10-28T17:30:00-04:00", 7.5, -130, +110)
        rows = [r for r in engine.solo_moves(a, b, Ctx()) if r["why"] is None]
        self.assertEqual([(r["side"], r["line"]) for r in rows], [("over", 7.5)])

    def test_no_pick_when_hard_rock_moved_its_line_between_reads(self):
        # research: `if k not in ha: continue` -- HR's 7.5 is new on read B (was 6.5 on A), so it is not a "Pinnacle alone" row
        a = fetch("A", "2026-10-28T11:00:00-04:00", 6.5, -105, -115)
        b = fetch("B", "2026-10-28T17:30:00-04:00", 7.5, -130, +110)
        rows = [r for r in engine.solo_moves(a, b, Ctx()) if r["why"] is None]
        self.assertEqual(rows, [])


class TestUnderAvgSkipIsOff(unittest.TestCase):
    """CEO under Matt's removal order, 2026-12-08: the unders the filter skipped went 30-15 (+12.99u), so they post again."""
    A = fetch("A", "2026-10-28T11:00:00-04:00", 7.5, -115, -105)
    B = fetch("B", "2026-10-28T17:30:00-04:00", 7.5, +110, -130)
    LOW_LINE_AVG = 10.0                          # the 7.5 line is 25% below it: far past the 3% threshold

    def under_rows(self, cfg):
        ctx = Ctx()
        ctx.cfg, ctx.store, ctx.slate, ctx.season_start = cfg, None, "2026-10-28", "2026-10-01"
        with mock.patch.object(engine, "rolling_season_avg", return_value=self.LOW_LINE_AVG):
            return [r for r in engine.solo_moves(self.A, self.B, ctx) if r["side"] == "under" and r["book"] == "hardrock"]

    def test_the_shipped_rules_leave_the_filter_off(self):
        self.assertFalse(CFG["pin_solo"]["under_avg_skip"]["active"])

    def test_an_under_far_below_the_average_is_no_longer_skipped(self):
        rows = self.under_rows(CFG)
        self.assertEqual([(r["line"], r["why"]) for r in rows], [(7.5, None)])

    def test_the_same_under_is_skipped_when_the_filter_is_switched_on(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["pin_solo"]["under_avg_skip"]["active"] = True
        self.assertIn("under-avg-skip", self.under_rows(cfg)[0]["why"])


if __name__ == "__main__":
    unittest.main()
