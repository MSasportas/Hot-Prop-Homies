"""clv.py: closing-line value of a Record pick from the stored close read (DS spec P1 section 4)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))

import clv  # noqa: E402


def outcomes(pid, line, over, under):
    return {"outcomes": [{"pid": pid, "line": line, "side": "over", "price": over},
                         {"pid": pid, "line": line, "side": "under", "price": under}]}


def fetch(at="2026-12-06T23:55:00-05:00", hr=None, pin=None, others=None):
    return {"game_id": "g1", "at": at, "markets": {"points": hr} if hr else {},
            "others": dict({"pinnacle": {"points": pin}} if pin else {}, **{b: {"points": m} for b, m in (others or {}).items()})}


def pick(side="over", line=20.5, price=110):
    return {"id": "2026-12-06:g1:p1:points:%s:%s" % (line, side), "kind": "single", "slate": "2026-12-06",
            "shown": {"pid": "p1", "market": "points", "side": side, "line": line, "game_id": "g1"},
            "prices": [{"at": "2026-12-06T18:00:00-05:00", "price": price}],
            "graded": {"result": "W", "price": price, "units": 1.1}}


class RowFor(unittest.TestCase):
    def test_pinnacle_close_gives_ev_and_the_hard_rock_move(self):
        f = fetch(hr=outcomes("p1", 20.5, -105, -115), pin=outcomes("p1", 20.5, -110, -110))
        row = clv.row_for(pick(), [f])
        self.assertEqual((row["status"], row["close_src"], row["fair_src"]), ("ok", "E", "pinnacle"))
        self.assertAlmostEqual(row["clv_ev_pin"], 0.5 * 2.1 - 1, places=5)
        self.assertGreater(row["clv_hr_move"], 0)                  # +110 posted, -105 at the close: our price was better
        self.assertEqual(row["line_move"], 0.0)

    def test_a_close_read_before_the_pick_is_not_a_close(self):
        f = fetch(at="2026-12-06T17:00:00-05:00", hr=outcomes("p1", 20.5, -105, -115))
        self.assertEqual(clv.row_for(pick(), [f])["status"], clv.MISSING)

    def test_no_close_read_for_the_game_is_a_missing_close(self):
        row = clv.row_for(pick(), [])
        self.assertEqual((row["status"], row["clv_ev_pin"]), (clv.MISSING, None))

    def test_a_moved_line_is_counted_and_never_priced(self):
        f = fetch(hr=outcomes("p1", 21.5, -110, -110), pin=outcomes("p1", 21.5, -110, -110))
        row = clv.row_for(pick("over", 20.5), [f])
        self.assertEqual((row["status"], row["clv_ev_pin"], row["line_move"]), (clv.LINE_MOVED, None, -1.0))
        under = clv.row_for(pick("under", 20.5), [f])
        self.assertEqual(under["line_move"], 1.0)

    def test_no_fair_source_keeps_the_hard_rock_move_but_no_ev(self):
        f = fetch(hr=outcomes("p1", 20.5, -105, -115))
        row = clv.row_for(pick(), [f])
        self.assertEqual((row["status"], row["clv_ev_pin"], row["fair_src"]), ("ok", None, None))
        self.assertIsNotNone(row["clv_hr_move"])

    def test_three_other_books_stand_in_for_a_missing_pinnacle(self):
        books = {b: outcomes("p1", 20.5, -110, -110) for b in ("fanduel", "betmgm", "novig")}
        row = clv.row_for(pick(), [fetch(hr=outcomes("p1", 20.5, -105, -115), others=books)])
        self.assertEqual((row["fair_src"], row["n_books"]), ("consensus", 3))
        two = {b: outcomes("p1", 20.5, -110, -110) for b in ("fanduel", "betmgm")}
        self.assertIsNone(clv.row_for(pick(), [fetch(hr=outcomes("p1", 20.5, -105, -115), others=two)])["clv_ev_pin"])

    def test_the_last_read_after_the_pick_is_the_close(self):
        early = fetch(at="2026-12-06T23:30:00-05:00", hr=outcomes("p1", 20.5, 100, -120), pin=outcomes("p1", 20.5, 100, -120))
        late = fetch(hr=outcomes("p1", 20.5, -105, -115), pin=outcomes("p1", 20.5, -110, -110))
        self.assertEqual(clv.row_for(pick(), [late, early])["hr_close_price"], -105)

    def test_power_devig_is_stored_beside_the_proportional_one(self):
        f = fetch(hr=outcomes("p1", 20.5, -105, -115), pin=outcomes("p1", 20.5, -500, 350))
        row = clv.row_for(pick(), [f])
        self.assertNotEqual(row["f_close_pin"], row["f_close_power"])


if __name__ == "__main__":
    unittest.main()
