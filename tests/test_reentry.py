"""reentry: the way back for a pulled leash scope (scripts/reentry.py), end to end through the Lab's nightly pass."""
import datetime
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import lab_retire as lr  # noqa: E402
import reentry  # noqa: E402

PULLED = "2026-12-08"
GATE = {"min_k": 40, "min_nights": 5, "z_min": 1.28, "fast_looks": {"from": 40, "to": 100, "step": 5},
        "slow_looks": {"from": 150, "step": 50}, "slow_z_min": 1.0, "slow_roi_min": 0.05, "max_pending": 2,
        "clv_veto_min_m": 35, "clv_veto_mean": -0.01, "retire_min_bets": 20,
        "reentry": {"min_days": 7, "z_min": 1.28, "z_min_repeat": 1.65}}
UNITS = {"r0": 0.0, "r1": -0.2, "h_rule_probation": 1.4}


def paper_bets(wins, losses, nights=10, price=100):
    """Paper bets over `nights` nights from the pull date, wins and losses evenly mixed (a long losing run would trip the CUSUM)."""
    n = wins + losses
    results = [-1.0 if (i * losses) // n != ((i + 1) * losses) // n else 1.0 for i in range(n)]
    return [{"date": "2026-12-%02d" % (8 + i % nights), "price": price, "pl": r} for i, r in enumerate(results)]


class SummaryBlock(unittest.TestCase):
    def test_tallies_variance_and_listed_bets(self):
        b = reentry.summary_block([{"date": "d1", "price": 100, "pl": 1.0}, {"date": "d1", "price": -110, "pl": -1.0},
                                   {"date": "d2", "price": 100, "pl": 0}, {"date": "d2", "price": 100, "pl": None}])
        self.assertEqual((b["w"], b["l"], b["push"], b["pending"], b["units"]), (1, 1, 1, 1, 0.0))
        self.assertAlmostEqual(b["var0"], 1.0 + 100 / 110, places=3)
        self.assertEqual(len(b["bets"]), 2)

    def test_the_summary_is_a_block_the_lab_can_read(self):
        with tempfile.TemporaryDirectory() as d:
            reentry.write_summary(d, "pin_solo:points", paper_bets(3, 1), "2026-12-09T00:00:00-05:00")
            doc = lr.read_json(os.path.join(d, "research", "reentry_pin_solo_points.json"))
        self.assertEqual((doc[reentry.STATS_KEY]["w"], doc["updated_at"]), (3, "2026-12-09T00:00:00-05:00"))


class Retest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.cfg = os.path.join(self.root, "sports", "nba", "config")
        os.makedirs(self.cfg)
        lr.write_json(os.path.join(self.cfg, "lab.json"), {"gate": GATE, "tests": [], "updated": "2026-12-01"})
        lr.write_json(os.path.join(self.cfg, "leash.json"), {"units": UNITS})
        reentry.add_track(self.cfg, "pin_solo:points", "nba", PULLED, 1)

    def tearDown(self):
        self.tmp.cleanup()

    def night(self, bets, day_offset):
        reentry.write_summary(os.path.join(self.root, "sports", "nba", "data"), "pin_solo:points", bets, "2026-12-%02dT03:00:00+00:00" % (8 + day_offset))
        now = datetime.datetime(2026, 12, 8 + day_offset, 5, 0, tzinfo=datetime.timezone.utc)
        return lr.run("nba", self.root, now)

    def lab(self):
        return lr.read_json(os.path.join(self.cfg, "lab.json"))["tests"]

    def test_the_track_is_added_once_and_reset_by_a_second_pull(self):
        reentry.add_track(self.cfg, "pin_solo:points", "nba", "2026-12-20", 2)
        (t,) = self.lab()
        self.assertEqual((t["id"], t["first_seen"], t["reentry"]["pulls"]), ("re_pin_solo_points", "2026-12-20", 2))

    def test_a_good_retest_waits_seven_days_then_goes_to_the_sharp(self):
        good = paper_bets(30, 14)                                     # 44 bets at +100, 10 nights: z = 16 / sqrt(44) = 2.4
        self.assertEqual(self.night(good, 6), [])                     # day 6 since the pull: too soon
        self.assertNotIn("status", self.lab()[0])
        events = self.night(good, 7)
        self.assertEqual([e["event"] for e in events], ["ready"])
        self.assertEqual(self.lab()[0]["status"], lr.READY)
        self.assertEqual(lr.read_json(os.path.join(self.cfg, lr.PENDING_FILE))[0]["id"], "re_pin_solo_points")

    def test_a_second_pull_needs_a_higher_z(self):
        reentry.add_track(self.cfg, "pin_solo:points", "nba", PULLED, 2)
        self.night(paper_bets(27, 17), 9)                             # z = 10 / sqrt(44) = 1.51: enough for a first pull, not a second
        self.assertNotIn("status", self.lab()[0])
        self.assertEqual(self.night(paper_bets(29, 16), 9)[0]["event"], "ready")      # 45 bets, a new look: z = 13 / sqrt(45) = 1.94

    def test_drop_track_is_what_a_restore_does(self):
        self.assertTrue(reentry.drop_track(self.cfg, "pin_solo:points"))
        self.assertEqual(self.lab(), [])
        self.assertFalse(reentry.drop_track(self.cfg, "pin_solo:points"))

    def test_a_retest_that_keeps_losing_is_retired_by_the_lab(self):
        events = self.night(paper_bets(2, 22)[::-1] and [{"date": "2026-12-09", "price": 100, "pl": -1.0}] * 22, 3)
        self.assertEqual([(e["event"], e["reason"]) for e in events], [("retired", lr.FAIL_EARLY)])


if __name__ == "__main__":
    unittest.main()
