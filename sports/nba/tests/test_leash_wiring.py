"""NBA wiring of the live leash (scripts/leash.py holds the logic; tests/test_leash.py covers it) and the page's confidence range."""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
NBA = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(NBA, "scripts"))
import kill_gate  # noqa: E402
import record  # noqa: E402


class LeashWiring(unittest.TestCase):
    def cfg(self):
        return json.load(open(os.path.join(NBA, "config", "leash.json")))

    def test_the_rule_and_the_four_markets_each_have_a_scope(self):
        self.assertEqual([s["id"] for s in self.cfg()["scopes"]],
                         ["pin_solo:*", "pin_solo:rebounds", "pin_solo:points", "pin_solo:assists", "pin_solo:threes"])

    def test_nba_leash_numbers_match_the_approved_proposal(self):
        u = self.cfg()["units"]
        self.assertEqual((u["r0"], u["r1"], u["probation_bets"]), (0.0, -0.20, 50))
        self.assertEqual((u["h_rule"], u["h_rule_probation"], u["h_market"], u["h_market_probation"]), (2.4, 1.4, 2.8, 1.8))
        self.assertEqual((u["min_bets"], u["min_bets_market"]), (10, 20))

    def test_nba_promotion_gate_numbers_match_the_approved_proposal(self):
        g = json.load(open(os.path.join(NBA, "config", "lab.json")))["gate"]
        self.assertEqual((g["min_k"], g["min_nights"], g["z_min"]), (40, 5, 1.28))
        self.assertNotIn("night_z_min", g)
        self.assertEqual((g["slow_z_min"], g["slow_roi_min"], g["max_pending"], g["retire_min_bets"]), (1.0, 0.05, 2, 20))

    def test_the_under_avg_skip_filter_is_live_and_has_its_pull_rule(self):
        rules = json.load(open(os.path.join(NBA, "config", "rules.json")))
        self.assertTrue(rules["pin_solo"]["under_avg_skip"]["active"])
        track = next(t for t in json.load(open(os.path.join(NBA, "config", "lab.json")))["tests"] if t["id"] == "under_avg_skip")
        self.assertEqual(track["filter_pull"], {"since": "2026-12-07", "n": 40, "rule_path": "/pin_solo/under_avg_skip"})
        self.assertTrue(track["no_auto_retire"])

    def test_the_wrapper_points_at_the_pin_solo_block(self):
        self.assertEqual((kill_gate.ENV["rule_path"], kill_gate.ENV["default_market"]), ("/pin_solo", "rebounds"))

    def test_the_global_safety_stop_is_still_ten_units(self):
        rules = json.load(open(os.path.join(NBA, "config", "rules.json")))
        self.assertEqual(rules["safety_pause"]["units"], -10)


class RecordIntervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        events = record.parse(open(os.path.join(NBA, "data", "record", "events.jsonl"), "rb").read())
        cls.rec, _ = record.build_views(events, json.load(open(os.path.join(NBA, "config", "rules.json"))))

    def test_headline_and_every_row_carry_a_range_and_a_close_block(self):
        for row in [self.rec["summary"]["headline"]] + self.rec["summary"]["rows"]:
            self.assertIn("ci", row)
            self.assertIn("clv", row)
            self.assertEqual(row["ci"]["shown"], row["n"] >= 30)

    def test_beating_break_even_is_never_said_under_fifty_bets(self):
        for row in [self.rec["summary"]["headline"]] + self.rec["summary"]["rows"]:
            if row["n"] < 50:
                self.assertNotEqual(row["ci"]["label_key"], "beating_breakeven")

    def test_cuts_get_no_label_and_are_flagged_exploratory(self):
        for cut in self.rec["summary"]["cuts"]:
            for row in cut["rows"]:
                self.assertTrue(row["exploratory"])
                self.assertNotIn("ci", row)

    def test_the_closing_line_number_stays_hidden_while_coverage_is_under_half(self):
        clv = self.rec["summary"]["headline"]["clv"]
        self.assertEqual(clv["shown"], clv["n"] >= 30 and clv["coverage"] >= 0.5)


if __name__ == "__main__":
    unittest.main()
