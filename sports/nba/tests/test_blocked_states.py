"""Matt, 2026-12-02: no new pick goes out while its settled state is in eligibility.blocked_states ("early" = injury news still
open). Hand-built context (no probe payloads): player 1 is the pick, teammate 2 carries the injury news."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import common  # noqa: E402
import engine  # noqa: E402
import record  # noqa: E402
import run  # noqa: E402
import stats  # noqa: E402

SLATE = "2026-12-02"
GAME = {"id": "g1", "away": "AAA", "home": "BBB", "start": "2026-12-02T20:00:00-05:00", "state": "pre"}
PEOPLE = {"1": {"pid": "1", "name": "P One", "team": "AAA"}, "2": {"pid": "2", "name": "Mate Two", "team": "AAA"}}
OPEN_NEWS = {"2": {"status": "questionable"}}
CONFIRMED = {code: {"state": "confirmed", "starters": [], "status": {}} for code in ("AAA", "BBB")}
BOOKS = ["draftkings", "fanduel", "betmgm", "espnbet", "betrivers"]
# (read, time, Pinnacle over, under): the over is moved toward on every step
READ_B = ("B", "2026-12-02T18:30:00-05:00", -105, -115)
READ_C = ("C", "2026-12-02T19:15:00-05:00", -130, 110)
READ_D = ("D", "2026-12-02T19:40:00-05:00", -160, 135)
AFTER_C = "2026-12-02T19:16:00-05:00"
LATER_SAME_READ = "2026-12-02T19:25:00-05:00"
AFTER_D = "2026-12-02T19:41:00-05:00"


def outcomes(over, under):
    return [{"name": "P One", "pid": "1", "team": "AAA", "side": side, "line": 7.5, "price": price}
            for side, price in (("over", over), ("under", under))]


def fetch(read, at, pin_over, pin_under, others=(-110, -110)):
    books = {b: {"rebounds": {"last_update": at, "outcomes": outcomes(*others)}} for b in BOOKS}
    books["pinnacle"] = {"rebounds": {"last_update": at, "outcomes": outcomes(pin_over, pin_under)}}
    return {"game_id": "g1", "away": "AAA", "home": "BBB", "read": read, "at": at,
            "markets": {"rebounds": {"last_update": at, "outcomes": outcomes(-110, -110)}}, "others": books}


def store():
    players, teams = [], []
    for day in range(1, 13):
        date, game = "2026-11-%02d" % day, "p%d" % day
        teams.append({"team": "AAA", "opp": "BBB", "date": date, "game": game})
        players += [{"pid": pid, "name": p["name"], "team": "AAA", "date": date, "game": game, "min": 30, "dnp": False, "reb": 8}
                    for pid, p in PEOPLE.items()]
    return stats.Store(players, teams)


class TestBlockedStates(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pcnba_blocked_")
        env = mock.patch.dict(os.environ, {"PC_DATA_DIR": self.tmp})
        env.start()
        self.addCleanup(env.stop)
        self.addCleanup(shutil.rmtree, self.tmp, True)
        with open(os.path.join(ROOT, "config", "rules.json"), encoding="utf-8") as f:
            self.cfg = json.load(f)

    def step(self, now, reads, injuries=None, lineups=None):
        ctx = engine.Context(self.cfg, common.parse_iso(now), SLATE, [GAME], store(), injuries, lineups, PEOPLE, run.SEASON_START)
        return engine.step(ctx, {"fetches": [fetch(*r) for r in reads]})

    def shown(self):
        return [e for e in record.read_events() if e["t"] == "shown"]

    def test_config_blocks_early_only(self):
        self.assertEqual(self.cfg["eligibility"]["blocked_states"], ["early"])

    def test_early_pick_does_not_go_out(self):
        _, items, summary = self.step(AFTER_C, [READ_B, READ_C], injuries=OPEN_NEWS)
        self.assertEqual((record.read_events(), items, summary["new"]), ([], {}, []))
        record.write_views(self.cfg)
        self.assertEqual(common.read_json(common.dpath("record.json"))["nights"], [])
        # it is the state that holds it, not the rule or his eligibility
        self.assertEqual([r["why"] for r in summary["solo_rows"]["g1"] if r["book"] == "hardrock"], [None])

    def test_clear_pick_goes_out(self):
        self.step(AFTER_C, [READ_B, READ_C])
        self.assertEqual([e["pick"]["state"] for e in self.shown()], ["clear"])

    def test_starters_pick_goes_out_with_a_teammate_still_listed(self):
        self.step(AFTER_C, [READ_B, READ_C], injuries=OPEN_NEWS, lineups=CONFIRMED)
        self.assertEqual([e["pick"]["state"] for e in self.shown()], ["starters"])

    def test_not_blacklisted_same_read_after_the_news_clears(self):
        self.step(AFTER_C, [READ_B, READ_C], injuries=OPEN_NEWS)
        self.step(LATER_SAME_READ, [READ_B, READ_C], lineups=None)
        self.assertEqual([(e["pick"]["read"], e["pick"]["state"]) for e in self.shown()], [("C", "clear")])

    def test_not_blacklisted_later_read_after_the_news_clears(self):
        self.step(AFTER_C, [READ_B, READ_C], injuries=OPEN_NEWS)
        self.step(AFTER_D, [READ_B, READ_C, READ_D], injuries=OPEN_NEWS)
        self.assertEqual(self.shown(), [])
        self.step(AFTER_D, [READ_B, READ_C, READ_D])
        self.assertEqual([(e["pick"]["read"], e["pick"]["state"]) for e in self.shown()], [("D", "clear")])

    def test_posted_pick_that_drops_back_to_early_stays(self):
        self.step(AFTER_C, [READ_B, READ_C])
        before = record.read_raw()
        _, items, summary = self.step(LATER_SAME_READ, [READ_B, READ_C], injuries=OPEN_NEWS)
        self.assertTrue(record.read_raw().startswith(before))
        self.assertEqual([e["t"] for e in record.read_events()], ["shown", "state"])
        self.assertEqual([(it["state"], it["pulled"]) for it in items.values()], [("early", None)])
        self.assertEqual(summary["pulled"], [])

    def test_empty_list_lets_early_through(self):
        self.cfg["eligibility"]["blocked_states"] = []
        self.step(AFTER_C, [READ_B, READ_C], injuries=OPEN_NEWS)
        self.assertEqual([e["pick"]["state"] for e in self.shown()], ["early"])

    def test_gap_guard_path_is_gated_too(self):
        self.cfg["gap_guard"].update(active=True, live_from=SLATE)
        self.cfg["pin_solo"]["active"] = False
        read = READ_C + ((-160, 135),)                       # every other book says the over is well above Hard Rock's price
        self.step(AFTER_C, [read], injuries=OPEN_NEWS)
        self.assertEqual(self.shown(), [])
        self.step(LATER_SAME_READ, [read])
        self.assertEqual([e["pick"]["state"] for e in self.shown()], ["clear"])

    def test_rules_sheet_says_early_is_not_posted(self):
        text = " ".join(run.rules_doc(self.cfg)["lines"])
        self.assertIn("No new pick is posted while it is Early", text)
        self.cfg["eligibility"]["blocked_states"] = []
        self.assertNotIn("No new pick is posted while it is Early", " ".join(run.rules_doc(self.cfg)["lines"]))


if __name__ == "__main__":
    unittest.main()
