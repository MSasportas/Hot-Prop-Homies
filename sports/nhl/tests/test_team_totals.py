"""Team totals paper log (team_totals.py, Matt 2026-12-24): one per-game read, 1 credit, graded from the final boxscore."""
import os
import unittest

import helpers
from helpers import Sim
import common
import team_totals
import world

CAR, PHI = world.TEAMS["CAR"], world.TEAMS["PHI"]
HR_LINES = [("team_totals", CAR, 2.5, -120, 100), ("team_totals", CAR, 3.5, 170, -210),
            ("team_totals", PHI, 3.5, 110, -135)]
DK_LINES = [("team_totals", CAR, 2.5, -125, 105), ("team_totals", PHI, 3.5, 115, -140)]
GAME = "2026020901"


def prime(s):
    s.set_odds("CAR", "PHI", HR_LINES, "2026-10-11T17:00:00Z", others={"draftkings": DK_LINES, "pinnacle": []})
    s.set_odds("VAN", "NYR", [("team_totals", world.TEAMS["VAN"], 2.5, -110, -110)], "2026-10-11T17:00:00Z")


def log(s):
    return common.read_json(s.path("team_totals", "%s.json" % world.SLATE))


class TeamTotals(unittest.TestCase):
    def test_one_read_per_game_one_credit_hard_rock_and_other_books_logged_never_a_pick(self):
        s = Sim(pool=200)
        try:
            prime(s)
            s.at("09:00")
            self.assertIsNone(log(s), "waits for pull A")
            sl = s.at("13:02")
            st = log(s)
            self.assertEqual(st["done"], [GAME, "2026020902"])
            g = st["games"][GAME]
            self.assertEqual(g["cost"], 1)                                       # one market x one region
            self.assertEqual(sorted(g["books"]), ["draftkings", "hardrockbet"])  # pinnacle listed nothing
            self.assertEqual(g["books"]["hardrockbet"]["lines"][0], {"team": "away", "point": 2.5, "over": -120, "under": 100})
            self.assertEqual(g["books"]["draftkings"]["lines"][-1], {"team": "home", "point": 3.5, "over": 115, "under": -140})
            led = common.read_json(s.path("state", "credits.json"))
            self.assertEqual([e["cost"] for e in led["spent"] if e["pull"] == "T"], [1, 1])
            before = log(s)
            s.at("13:30")                                                        # asked once: no second read
            self.assertEqual(log(s), before)
            self.assertEqual([e["cost"] for e in common.read_json(s.path("state", "credits.json"))["spent"] if e["pull"] == "T"], [1, 1])
            self.assertNotIn("team_totals", str(sl.get("picks")))
            self.assertFalse(any(e.get("market") == "team_totals" for e in s.events()))   # never the Record
        finally:
            s.close()

    def test_grades_hard_rock_lines_from_the_final_boxscore_shootout_goal_left_out(self):
        s = Sim(pool=200)
        try:
            prime(s)
            s.at("13:02")
            s.set_box(int(GAME), "CAR", "PHI", {}, shootout=True)                # away 3 with the shootout winner = 2 goals, home 2
            s.at("19:30")
            self.assertNotIn("result", log(s)["games"][GAME], "too soon after puck for a boxscore call")
            s.set_states({int(GAME): "OFF"})
            s.at("22:30")
            g = log(s)["games"][GAME]
            self.assertEqual(g["result"]["goals"], {"away": 2, "home": 2})
            rows = {(r["team"], r["point"]): r["result"] for r in g["books"]["hardrockbet"]["lines"]}
            self.assertEqual(rows[("away", 2.5)], {"over": "L", "under": "W"})
            self.assertEqual(rows[("home", 3.5)], {"over": "L", "under": "W"})
            self.assertNotIn("result", g["books"]["draftkings"]["lines"][0])     # only Hard Rock lines are graded
        finally:
            s.close()

    def test_no_odds_fixture_means_no_spend_and_nothing_in_a_dry_run(self):
        s = Sim(pool=60)
        try:
            s.at("13:02")
            self.assertTrue(log(s) is None or log(s)["games"] == {})
            led = common.read_json(s.path("state", "credits.json")) or {}
            self.assertEqual([e for e in led.get("spent", []) if e["pull"] == "T"], [])
            games = list(s.inputs().games.values())
            res = team_totals.check(common.parse_iso("2026-10-11T13:05:00-04:00"), world.SLATE, games, {}, helpers.cfg(), dry_run=True)
            self.assertEqual(res["note"], "dry run")
        finally:
            s.close()

    def test_goals_of_waits_for_final_and_drops_the_shootout_goal(self):
        reg = world.boxscore(1, "CAR", "PHI", {})
        self.assertEqual(team_totals.goals_of(reg), {"away": 2, "home": 2})
        self.assertEqual(team_totals.goals_of(world.boxscore(1, "CAR", "PHI", {}, shootout=True)), {"away": 2, "home": 2})
        self.assertIsNone(team_totals.goals_of(world.boxscore(1, "CAR", "PHI", {}, state="LIVE")))
        self.assertIsNone(team_totals.goals_of({}))

    def test_push_and_void(self):
        entry = {"books": {"hardrockbet": {"lines": [{"team": "away", "point": 2.0, "over": -110, "under": -110}]}}}
        team_totals.settle(entry, {"away": 2, "home": 5}, common.parse_iso("2026-10-12T01:00:00-04:00"))
        self.assertEqual(entry["books"]["hardrockbet"]["lines"][0]["result"], {"over": "PUSH", "under": "PUSH"})
        team_totals.settle(entry, None, common.parse_iso("2026-10-12T01:00:00-04:00"))
        self.assertEqual(entry["books"]["hardrockbet"]["lines"][0]["result"], {"over": "VOID", "under": "VOID"})
        self.assertEqual(entry["result"]["void"], "game postponed")


if __name__ == "__main__":
    unittest.main()
