"""Run 30 forward scorer (research/code/r30/score_r30.py): R30a, unders only, graded at the posted Hard Rock under price."""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
NHL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(NHL, "research", "code", "r30"))
import score_r30 as r30  # noqa: E402

NIGHT = "2026-12-23"


def row(fair_over=0.55, cons=0.48, books=6, under=100, result=None, pid=1, line=2.5):
    opened = {"at": NIGHT + "T13:00:00-05:00", "pull": "A", "over": -130, "under": under, "fair_over": fair_over,
              "cons_fair_over_med": cons, "cons_books": books}
    return {"game_id": 7, "market": "shots", "pid": pid, "line": line, "src": "live", "ctx": {"team": "AAA", "opp": "BBB"},
            "open": opened, "close": None, "result": result}


def final(actual):
    return {"actual": actual, "toi": "18:00"}


class TestGapUnder(unittest.TestCase):
    def test_bets_the_hard_rock_under_when_the_consensus_gap_is_five_points(self):
        b = r30.gap_under(NIGHT, row(result=final(2)))                 # gap .07; the under cleared 2.5
        self.assertEqual((b["side"], b["price"], b["pull"]), ("under", 100, "A"))
        self.assertAlmostEqual(b["pl"], 1.0)
        self.assertAlmostEqual(b["ev"], 0.04)                          # .52 fair under at +100

    def test_a_loss_is_graded_at_minus_one(self):
        self.assertEqual(r30.gap_under(NIGHT, row(result=final(3)))["pl"], -1.0)

    def test_gap_exactly_five_points_qualifies_and_just_under_does_not(self):
        self.assertIsNotNone(r30.gap_under(NIGHT, row(fair_over=0.53, cons=0.48)))
        self.assertIsNone(r30.gap_under(NIGHT, row(fair_over=0.5299, cons=0.48)))

    def test_four_books_or_a_price_worse_than_minus_200_is_no_bet(self):
        self.assertIsNone(r30.gap_under(NIGHT, row(books=4)))
        self.assertIsNotNone(r30.gap_under(NIGHT, row(books=5)))
        self.assertIsNone(r30.gap_under(NIGHT, row(under=-201)))
        self.assertIsNotNone(r30.gap_under(NIGHT, row(under=-200)))

    def test_hard_rock_cheaper_than_the_consensus_is_no_under(self):
        self.assertIsNone(r30.gap_under(NIGHT, row(fair_over=0.45, cons=0.55)))

    def test_missing_consensus_is_no_bet(self):
        self.assertIsNone(r30.gap_under(NIGHT, row(cons=None)))


class TestScore(unittest.TestCase):
    def test_only_nights_from_the_start_date_and_one_bet_per_line(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "data", "shadow"))
            for night, rows in (("2026-12-22", [row()]), (NIGHT, [row(), row(), row(pid=2), row(pid=3, books=3)])):
                with open(os.path.join(root, "data", "shadow", night + ".json"), "w") as fh:
                    json.dump({"date": night, "rows": rows}, fh)
            old = r30.R28.ROOT
            r30.R28.ROOT = root
            try:
                self.assertEqual([b["pid"] for b in r30.score()], [1, 2])
            finally:
                r30.R28.ROOT = old


if __name__ == "__main__":
    unittest.main()
