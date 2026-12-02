"""Points and assists were killed 2026-11-30 but kept posting until 2026-12-02. A market outside customer.markets must never become
a pick, a replay bet or an advertised market. Hand-built reads (no probe payloads)."""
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
import odds  # noqa: E402
import record  # noqa: E402
import replay  # noqa: E402
import run  # noqa: E402
import stats  # noqa: E402

KILLED = ("points", "assists")
SLATE = "2026-12-02"
GAME = {"id": "g1", "away": "AAA", "home": "BBB", "start": "2026-12-02T20:00:00-05:00", "state": "pre"}
PEOPLE = {"1": {"pid": "1", "name": "P One", "team": "AAA"}}
BOOKS = ["draftkings", "fanduel", "betmgm", "espnbet", "betrivers"]
READ_B = ("B", "2026-12-02T18:30:00-05:00", -105, -115)      # (read, time, Pinnacle over, under)
READ_C = ("C", "2026-12-02T19:15:00-05:00", -130, 110)       # Pinnacle moved the over
AFTER_C = "2026-12-02T19:16:00-05:00"
LINE = 7.5


def outcomes(over, under):
    return [{"name": "P One", "pid": "1", "team": "AAA", "side": side, "line": LINE, "price": price}
            for side, price in (("over", over), ("under", under))]


def fetch(markets, read, at, pin_over, pin_under, others=(-110, -110)):
    """One read carrying the same quotes in every market of `markets`; Hard Rock -110 / -110."""
    def book(over, under):
        return {m: {"last_update": at, "outcomes": outcomes(over, under)} for m in markets}
    quotes = {b: book(*others) for b in BOOKS}
    quotes["pinnacle"] = book(pin_over, pin_under)
    return {"game_id": "g1", "away": "AAA", "home": "BBB", "read": read, "at": at, "markets": book(-110, -110), "others": quotes}


def store():
    players, teams = [], []
    for day in range(1, 13):
        date, game = "2026-11-%02d" % day, "p%d" % day
        teams.append({"team": "AAA", "opp": "BBB", "date": date, "game": game})
        players.append({"pid": "1", "name": "P One", "team": "AAA", "date": date, "game": game, "min": 30, "dnp": False,
                        "reb": 8, "pts": 8, "ast": 8, "fg3m": 8})
    return stats.Store(players, teams)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pcnba_killed_")
        env = mock.patch.dict(os.environ, {"PC_DATA_DIR": self.tmp})
        env.start()
        self.addCleanup(env.stop)
        self.addCleanup(shutil.rmtree, self.tmp, True)
        with open(os.path.join(ROOT, "config", "rules.json"), encoding="utf-8") as f:
            self.cfg = json.load(f)

    def posted(self, reads):
        """Markets of the picks engine.step writes to the Record for these reads."""
        ctx = engine.Context(self.cfg, common.parse_iso(AFTER_C), SLATE, [GAME], store(), {}, {}, PEOPLE, run.SEASON_START)
        engine.step(ctx, {"fetches": reads})
        return sorted(e["pick"]["market"] for e in record.read_events() if e["t"] == "shown")


class TestKilledMarketsNeverPost(Base):
    def test_killed_markets_are_not_customer_markets(self):
        self.assertFalse(set(KILLED) & set(self.cfg["customer"]["markets"]))

    def test_pinnacle_move_on_a_killed_market_posts_nothing(self):
        self.assertEqual(self.posted([fetch(KILLED, *READ_B), fetch(KILLED, *READ_C)]), [])
        self.assertEqual(record.read_events(), [])

    def test_only_customer_markets_post_from_a_read_carrying_every_market(self):
        every = list(self.cfg["markets"])
        self.assertEqual(self.posted([fetch(every, *READ_B), fetch(every, *READ_C)]), sorted(self.cfg["customer"]["markets"]))

    def test_gap_guard_path_posts_customer_markets_only(self):
        self.cfg["gap_guard"].update(active=True, live_from=SLATE)
        self.cfg["pin_solo"]["active"] = False
        read = fetch(list(self.cfg["markets"]), *READ_C, others=(-160, 135))
        posted = self.posted([read])
        self.assertTrue(posted)
        self.assertLessEqual(set(posted), set(self.cfg["customer"]["markets"]))

    def test_replay_makes_no_killed_market_bet(self):
        common.write_json(odds.odds_path(SLATE), {"fetches": [fetch(KILLED, *READ_B), fetch(KILLED, *READ_C)]})
        self.assertEqual(replay.build(self.cfg, SLATE, SLATE, store()), [])


class TestAdvertisedMarkets(Base):
    def test_rules_sheet_lists_the_customer_markets(self):
        doc = run.rules_doc(self.cfg)
        self.assertEqual(doc["markets"], ["Rebounds", "3-pointers made"])
        self.assertEqual(doc["lines"][0], "Hard Rock (Florida) prices: player rebounds and 3-pointers made, the main line, over or "
                                          "under. No leg worse than -200.")
        self.assertNotIn("assists", " ".join(doc["lines"]))

    def test_rules_sheet_follows_the_config(self):
        for markets, words in ((["threes"], "player 3-pointers made,"),
                               (["rebounds", "points", "threes"], "player rebounds, points and 3-pointers made,")):
            self.cfg["customer"]["markets"] = markets
            self.assertIn(words, run.rules_doc(self.cfg)["lines"][0])


if __name__ == "__main__":
    unittest.main()
