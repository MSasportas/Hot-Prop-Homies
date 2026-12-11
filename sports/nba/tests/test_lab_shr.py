"""SHR1 forward scorer (research/code/lab_forward.py, HYPOTHESES.md Run 46): assists overs at Hard Rock, season hit rate 55%+."""
import gzip
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
NBA = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(NBA, "research", "code"))
sys.path.insert(0, os.path.join(NBA, "scripts"))
import lab_forward as lf  # noqa: E402

PID, GID, DAY, LINE = "1", "g1", "2026-12-11", 4.5


def fetch(at, over, line=LINE, pid=PID):
    outcomes = [{"pid": pid, "name": "A", "team": "AAA", "side": "over", "line": line, "price": over},
                {"pid": pid, "name": "A", "team": "AAA", "side": "under", "line": line, "price": -110}]
    return {"game_id": GID, "at": at, "read": "A", "markets": {"assists": {"outcomes": outcomes}}, "others": {}}


def days(*fetches, day=DAY):
    return {day: {GID: list(fetches)}}


def history(assists, pid=PID, played=True):
    """Box rows on consecutive days before DAY, oldest first, `assists` per game."""
    rows = {}
    for i, a in enumerate(assists):
        gid = "h%d" % i
        rows[(gid, pid)] = {"pid": pid, "game": gid, "date": "2026-11-%02d" % (i + 1), "dnp": not played, "min": 30.0 if played else None, "ast": a}
    return rows


def with_game(box, ast, dnp=False):
    box[(GID, PID)] = {"pid": PID, "game": GID, "date": DAY, "dnp": dnp, "min": None if dnp else 30.0, "ast": ast}
    return box


def bets(day_map, box, key="SHR1_cap"):
    return lf.shr_bets(day_map, {}, box)[key]


class TestSeasonHitRate(unittest.TestCase):
    def test_exactly_55_percent_qualifies(self):
        box = with_game(history([5] * 11 + [4] * 9), 6)            # 11 of 20 = 0.55
        self.assertEqual([b["res"] for b in bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), box)], ["W"])

    def test_just_under_55_percent_is_out(self):
        box = with_game(history([5] * 10 + [4] * 9), 6)            # 10 of 19 = 0.526
        self.assertEqual(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), box), [])

    def test_push_counts_as_a_miss(self):
        self.assertEqual(lf.shr_qualifies([5] * 10 + [4] * 10, 4.0), (False, False))     # the 4s push the 4.0 line: 50%
        self.assertEqual(lf.shr_qualifies([5] * 11 + [4] * 9, 4.0)[0], True)             # 55% only once the 11th over lands

    def test_needs_ten_played_games(self):
        self.assertEqual(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), with_game(history([9] * 9), 6)), [])
        self.assertEqual(len(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), with_game(history([9] * 10), 6))), 1)

    def test_dnp_is_not_a_prior_game(self):
        box = history([9] * 9)
        box.update({("d%d" % i, PID): {"pid": PID, "game": "d%d" % i, "date": "2026-11-20", "dnp": True, "min": None, "ast": 9} for i in range(3)})
        self.assertEqual(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), with_game(box, 6)), [])

    def test_zero_minute_row_is_not_a_prior_game(self):
        box = history([9] * 9)
        box[("z", PID)] = {"pid": PID, "game": "z", "date": "2026-11-20", "dnp": False, "min": 0, "ast": 9}
        self.assertEqual(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), with_game(box, 6)), [])

    def test_the_game_itself_is_not_history(self):
        box = history([9] * 9)
        box[(GID, PID)] = {"pid": PID, "game": GID, "date": DAY, "dnp": False, "min": 30.0, "ast": 9}
        self.assertEqual(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), box), [])


class TestForwardWindow(unittest.TestCase):
    def test_slates_before_the_start_are_excluded(self):
        box = history([9] * 12)
        self.assertEqual(bets(days(fetch("2026-12-10T10:00:00-05:00", -120), day="2026-12-10"), box), [])
        self.assertEqual(len(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), box)), 1)


class TestPriceViews(unittest.TestCase):
    def views(self, price):
        box = with_game(history([9] * 12), 6)
        return lf.shr_bets(days(fetch("2026-12-11T10:00:00-05:00", price)), {}, box)

    def test_minus_200_is_kept_in_the_capped_view(self):
        out = self.views(-200)
        self.assertEqual((len(out["SHR1_cap"]), len(out["SHR1_all"])), (1, 1))

    def test_minus_205_is_dropped_from_capped_but_kept_in_all(self):
        out = self.views(-205)
        self.assertEqual((len(out["SHR1_cap"]), len(out["SHR1_all"])), (0, 1))


class TestFirstCapture(unittest.TestCase):
    def test_earliest_read_sets_line_and_price_whatever_the_list_order(self):
        late = fetch("2026-12-11T15:00:00-05:00", -150, line=5.5)
        early = fetch("2026-12-11T09:00:00-05:00", 110, line=4.5)
        box = with_game(history([9] * 12), 6)
        got = bets(days(late, early), box, "SHR1_all")
        self.assertEqual([(b["price"], b["res"]) for b in got], [(110, "W")])

    def test_the_first_read_decides_even_when_only_a_later_line_qualifies(self):
        early = fetch("2026-12-11T09:00:00-05:00", 110, line=10.5)      # 0% season hit rate over 10.5
        late = fetch("2026-12-11T15:00:00-05:00", -150, line=4.5)       # would qualify
        self.assertEqual(bets(days(early, late), with_game(history([9] * 12), 6), "SHR1_all"), [])


class TestStreakSubCut(unittest.TestCase):
    def test_last_five_all_over_and_eight_of_ten(self):
        self.assertEqual(lf.shr_qualifies([1] * 8 + [9] * 12, 4.5), (True, True))
        self.assertEqual(lf.shr_qualifies([1] * 8 + [9] * 11 + [1], 4.5), (True, False))             # a miss in the last five
        self.assertEqual(lf.shr_qualifies([9] * 10 + [1] * 3 + [9] * 7, 4.5), (True, False))             # 7 of the last 10

    def test_streak_bets_are_a_subset_of_both_views(self):
        out = lf.shr_bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), {}, with_game(history([9] * 12), 6))
        self.assertEqual({k: len(v) for k, v in out.items()}, {"SHR1_cap": 1, "SHR1_all": 1, "SHR1s_cap": 1, "SHR1s_all": 1})


class TestBlock(unittest.TestCase):
    def test_graded_bets_carry_day_price_res_pl_and_close_is_omitted_without_one(self):
        box = with_game(history([9] * 12), 3)                           # 3 assists: the over loses
        block = lf.shr_block(bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), box))
        self.assertEqual(block["bets"], [{"day": DAY, "price": -120, "res": "L", "pl": -1.0}])
        self.assertEqual((block["w"], block["l"], block["units"]), (0, 1, -1.0))
        self.assertNotIn("clv_close", block)

    def test_close_clv_comes_only_from_a_later_pinnacle_close(self):
        first = fetch("2026-12-11T10:00:00-05:00", -110)
        close = {"game_id": GID, "at": "2026-12-11T19:20:00-05:00", "read": "E", "markets": {}, "others": {"pinnacle": {"assists": {
            "last_update": "2026-12-11T19:19:00-05:00", "outcomes": fetch("x", -110)["markets"]["assists"]["outcomes"]}}}}
        box = with_game(history([9] * 12), 6)
        block = lf.shr_block(lf.shr_bets(days(first), {DAY: {GID: close}}, box)["SHR1_cap"])
        self.assertEqual((block["clv_close"]["n"], block["clv_close"]["src"]), (1, "pinnacle"))


class TestHistorySource(unittest.TestCase):
    """The rule's history is the full 2026-27 season: seed games (before the state file starts) count as prior games."""

    def write_box(self, root, rel, rows):
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with gzip.open(path, "wt") as fh:
            json.dump(rows, fh)

    def test_a_seed_only_game_counts_as_a_prior_game(self):
        seed = list(history([9] * 5).values())                       # 5 games only in the seed
        state = list(history([9] * 5).values())
        for i, row in enumerate(state):                              # 5 different games only in the state file
            row.update(game="s%d" % i, date="2026-11-%02d" % (i + 10))
        state.append(with_game({}, 6)[(GID, PID)])
        with tempfile.TemporaryDirectory() as root:
            self.write_box(root, "data/seed/players_2026-27.json.gz", seed)
            self.write_box(root, "data/state/box/players_2026-27.json.gz", state)
            with mock.patch.object(lf.np_disc, "R", root + os.sep):
                box = lf.np_disc._load_box()
        out = lf.shr_bets(days(fetch("2026-12-11T10:00:00-05:00", -120)), {}, box)["SHR1_cap"]
        self.assertEqual([b["res"] for b in out], ["W"])             # 10 prior games only with the seed's 5


class TestExport(unittest.TestCase):
    def test_export_writes_the_summary_with_all_four_blocks(self):
        box = with_game(history([9] * 12), 6)
        with tempfile.TemporaryDirectory() as root:
            with mock.patch.object(lf, "R", root + os.sep), mock.patch.object(lf, "retired", return_value=set()):
                doc = lf.export_shr(days(fetch("2026-12-11T10:00:00-05:00", -120)), box)
            with open(os.path.join(root, "data", "research", "lab_shr.json"), encoding="utf-8") as fh:
                written = json.load(fh)
        self.assertEqual(written, doc)
        self.assertEqual(sorted(k for k in written if k != "updated_at"), ["SHR1_all", "SHR1_cap", "SHR1s_all", "SHR1s_cap"])
        self.assertEqual((written["SHR1_cap"]["w"], written["SHR1_cap"]["l"]), (1, 0))

    def test_a_retired_block_is_not_written(self):
        box = with_game(history([9] * 12), 6)
        with tempfile.TemporaryDirectory() as root:
            with mock.patch.object(lf, "R", root + os.sep), mock.patch.object(lf, "retired", return_value={"SHR1_cap"}):
                doc = lf.export_shr(days(fetch("2026-12-11T10:00:00-05:00", -120)), box)
        self.assertNotIn("SHR1_cap", doc)


if __name__ == "__main__":
    unittest.main()
