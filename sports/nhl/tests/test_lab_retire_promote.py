"""NHL wiring of the live leash (scripts/leash.py holds the logic; tests/test_leash.py covers it) and the page's confidence range."""
import json
import os
import sys
import unittest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
NHL = os.path.join(REPO, "sports", "nhl")
sys.path.insert(0, os.path.join(NHL, "scripts"))
import common  # noqa: E402
import kill_gate  # noqa: E402
import record  # noqa: E402


class LeashWiring(unittest.TestCase):
    def cfg(self):
        return json.load(open(os.path.join(NHL, "config", "leash.json")))

    def test_the_rule_its_two_live_markets_and_q24_each_have_a_scope(self):
        ids = [s["id"] for s in self.cfg()["scopes"]]
        self.assertEqual(ids, ["gap_guard:*", "gap_guard:shots", "gap_guard:points", "q24:*"])

    def test_nhl_leash_numbers_match_the_approved_proposal(self):
        u = self.cfg()["units"]
        self.assertEqual((u["r0"], u["r1"], u["probation_bets"]), (0.0, -0.20, 50))
        self.assertEqual((u["h_rule"], u["h_rule_probation"], u["h_market"], u["h_market_probation"]), (2.4, 1.4, 2.8, 1.8))
        self.assertEqual((u["min_bets"], u["min_bets_market"]), (10, 20))

    def test_nhl_promotion_gate_numbers_match_the_approved_proposal(self):
        g = json.load(open(os.path.join(NHL, "config", "lab.json")))["gate"]
        self.assertEqual((g["min_k"], g["min_nights"], g["z_min"], g["night_z_min"]), (40, 7, 1.28, 1.0))
        self.assertEqual((g["fast_looks"], g["slow_looks"]), ({"from": 40, "to": 100, "step": 5}, {"from": 150, "step": 50}))
        self.assertEqual((g["slow_z_min"], g["slow_roi_min"], g["max_pending"]), (1.0, 0.05, 2))
        self.assertEqual((g["clv_veto_min_m"], g["clv_veto_mean"], g["retire_min_bets"]), (35, -0.01, 20))
        self.assertEqual(g["reentry"], {"min_days": 7, "z_min": 1.28, "z_min_repeat": 1.65})

    def test_the_wrapper_points_at_the_gap_guard_block(self):
        self.assertEqual(kill_gate.ENV["rule_path"], "/ops/gap_guard")

    def test_suspended_markets_are_read_from_the_rule_block(self):
        self.assertEqual(common.suspended_markets({"ops": {"gap_guard": {"suspended_markets": ["points"]}}}), {"points"})
        self.assertEqual(common.suspended_markets({"ops": {"gap_guard": {}}}), set())

    def test_the_global_safety_stop_is_still_ten_units(self):
        rules = json.load(open(os.path.join(NHL, "config", "rules.json")))
        self.assertEqual(rules["ops"]["safety_pause"]["units"], -10)

    def test_a_suspended_rule_is_still_honoured_by_the_old_flag(self):
        self.assertFalse(common.gap_guard_active({"ops": {"gap_guard": {"active": True, "suspended": True, "live_from": "2026-10-20"}}}, "2026-12-01"))


class RecordIntervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        events = record.parse(open(os.path.join(NHL, "data", "record", "events.jsonl"), "rb").read())
        cls.rec, _ = record.build_views(events, json.load(open(os.path.join(NHL, "config", "rules.json"))))

    def test_headline_and_every_market_row_carry_a_range_and_a_close_block(self):
        for row in [self.rec["summary"]["headline"]] + self.rec["summary"]["rows"]:
            self.assertIn("ci", row)
            self.assertIn("clv", row)
            self.assertEqual(row["ci"]["shown"], row["n"] >= 30)

    def test_a_row_under_thirty_bets_shows_no_range(self):
        small = [r for r in self.rec["summary"]["rows"] if r["n"] < 30]
        for row in small:
            self.assertEqual((row["ci"]["range_text"], row["ci"]["label_key"]), (None, "too_few"))

    def test_cuts_get_no_label_and_are_flagged_exploratory(self):
        for cut in self.rec["summary"]["cuts"]:
            for row in cut["rows"]:
                self.assertTrue(row["exploratory"])
                self.assertNotIn("ci", row)

    def test_nhl_shows_no_closing_line_number_until_closes_exist(self):
        self.assertFalse(self.rec["summary"]["headline"]["clv"]["shown"])
        self.assertIsNone(self.rec["summary"]["headline"]["clv"]["text"])


if __name__ == "__main__":
    unittest.main()
