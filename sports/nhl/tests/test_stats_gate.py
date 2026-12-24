"""The stale-stats gate is per game, not per slate: a team whose stats are behind blocks only the games it plays in (its own or
its opponent's team is enough). The whole slate is blocked only when stats are missing or every game is blocked. Offline (Sim)."""
import json
import os
import unittest
from unittest import mock

import helpers  # noqa: F401  (puts scripts/ on sys.path)
import notify
import paper
import run
import stats
import world
from helpers import Sim

THROUGH = "2026-10-10"
CAR_PHI, VAN_NYR = world.GAMES[0][0], world.GAMES[1][0]


def behind_for(*teams):
    return mock.patch.object(stats, "team_status", return_value=({t: "stats behind" for t in teams}, THROUGH, None))


def q24_on(cfg):
    cfg["ops"]["q24"]["active"] = True
    cfg["ops"]["q24"]["live_from"] = "2026-10-01"


class Gate(unittest.TestCase):
    def setUp(self):
        self.s = Sim(pool=12)
        self.s.at("09:00")                                        # builds the stats store the test's prices are made from

    def tearDown(self):
        self.s.close()

    def shown_players(self):
        return sorted(e["pick"]["player_id"] for e in self.s.events() if e["t"] == "shown")

    def game(self, slate, gid):
        return next(g for g in slate["games"] if g["id"] == gid)

    def b_read(self, cp=(), vn=()):
        self.s.read("13:02")
        self.s.clock("17:00")
        return self.s.read("18:31", cp=list(cp), vn=list(vn))

    def test_mixed_slate_blocks_only_the_behind_game(self):
        s = self.s
        with behind_for("CAR"):
            sl = self.b_read(cp=[s.gg_lines("CAR", 1)], vn=[s.gg_lines("VAN", 1)])
        self.assertEqual(self.shown_players(), [world.pid_of("VAN", 1)])
        self.assertEqual(s.slate()["status"]["stats_state"], "ok")
        self.assertEqual(self.game(sl, CAR_PHI)["excluded_reason"], "stats behind")
        self.assertIsNone(self.game(sl, VAN_NYR)["excluded_reason"])
        self.assertEqual(s.slate()["status"]["excluded_teams"], [{"team": "CAR", "reason": "stats behind"}])
        self.assertIn("Stats behind for 1 game; the rest are live.", [b["text"] for b in sl["banners"]])

    def test_the_opponent_being_behind_blocks_the_game_too(self):
        s = self.s
        with behind_for("PHI"):
            self.b_read(cp=[s.gg_lines("CAR", 1)], vn=[s.gg_lines("VAN", 1)])
        self.assertEqual(self.shown_players(), [world.pid_of("VAN", 1)])

    def test_every_game_blocked_is_a_slate_wide_stop(self):
        s = self.s
        with behind_for("CAR", "NYR"):
            sl = self.b_read(cp=[s.gg_lines("CAR", 1)], vn=[s.gg_lines("VAN", 1)])
        self.assertEqual(self.shown_players(), [])
        self.assertEqual(s.slate()["status"]["stats_state"], "behind")
        self.assertEqual(sl["empty"]["code"], "stats_behind")

    def test_no_team_behind_is_unchanged(self):
        s = self.s
        sl = self.b_read(cp=[s.gg_lines("CAR", 1)], vn=[s.gg_lines("VAN", 1)])
        self.assertEqual(self.shown_players(), sorted([world.pid_of("CAR", 1), world.pid_of("VAN", 1)]))
        self.assertEqual(s.slate()["status"]["stats_state"], "ok")
        self.assertEqual(s.slate()["status"]["excluded_teams"], [])
        self.assertFalse([b for b in sl["banners"] if "Stats behind" in b["text"]])

    def test_half_the_slate_behind_no_longer_stops_the_other_half(self):
        s = self.s
        with behind_for("VAN"):                                   # 1 of 2 games: the old half-the-slate trigger
            self.b_read(cp=[s.gg_lines("CAR", 1)], vn=[s.gg_lines("VAN", 1)])
        self.assertEqual(self.shown_players(), [world.pid_of("CAR", 1)])

    def test_a_shown_pick_is_not_pulled_when_its_team_falls_behind_later(self):
        s = self.s
        gg = s.gg_lines("CAR", 1)
        self.b_read(cp=[gg])
        with behind_for("CAR"):
            s.read("18:40", cp=[gg])
            sl = s.at("19:05")
        self.assertEqual(self.shown_players(), [world.pid_of("CAR", 1)])
        self.assertNotIn("pull", [e["t"] for e in s.events()])
        self.assertEqual(s.pick("CAR", 1, sl)["state"], "locked_unconfirmed")

    def test_q24_skips_a_behind_game(self):
        s = self.s
        path = os.environ["PC_CONFIG"]
        cfg = json.load(open(path))
        q24_on(cfg)
        json.dump(cfg, open(path, "w"))
        with behind_for("CAR"):
            s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05)], vn=[s.gg_lines("VAN", 1, ev=0.05)])
        self.assertEqual(self.shown_players(), [world.pid_of("VAN", 1)])

    def test_missing_stats_and_the_safety_pause_still_block_everything(self):
        s = self.s
        r = run.Run.__new__(run.Run)
        r.stats_missing, r.safety, r.behind, r.games = True, None, {}, []
        self.assertTrue(r.block_new())
        r.stats_missing, r.safety = False, {"text": "paused"}
        self.assertTrue(r.block_new())
        r.safety = None
        self.assertFalse(r.block_new())
        r.behind, r.games = {"CAR": "stats behind"}, [{"away": "CAR", "home": "PHI"}, {"away": "VAN", "home": "NYR"}]
        self.assertFalse(r.block_new())                           # one behind game never blocks the slate
        self.assertFalse(r.all_games_blocked())
        r.behind = {"CAR": "x", "NYR": "x"}
        self.assertTrue(r.all_games_blocked())

    def test_discord_outage_post_only_when_every_game_is_blocked(self):
        s = self.s
        with behind_for("CAR"):
            mixed = self.b_read()
        self.assertFalse(notify.stats_behind(mixed))
        with behind_for("CAR", "NYR"):
            s.read("18:41")
        self.assertTrue(notify.stats_behind(s.slate()))

    def test_game_blocked_needs_either_team(self):
        g = {"away": "CAR", "home": "PHI"}
        self.assertTrue(paper.game_blocked({"CAR": "x"}, g))
        self.assertTrue(paper.game_blocked({"PHI": "x"}, g))
        self.assertFalse(paper.game_blocked({"VAN": "x"}, g))


if __name__ == "__main__":
    unittest.main()
