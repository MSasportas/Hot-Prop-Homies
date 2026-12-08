"""NP1 parity: the live rule (np1.signals) makes the same bets as the Lab's scorer (research/code/np1_np2_np3_discovery.py run_np1)
on every stored odds night, for the markets the live rule runs. Nights are loaded one at a time (each file is large)."""
import collections
import glob
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "research", "code"))
import np1  # noqa: E402
import np1_np2_np3_discovery as lab  # noqa: E402

CFG = json.load(open(os.path.join(ROOT, "config", "rules.json")))
LIVE_MARKETS = CFG["customer"]["markets"]
ODDS_NIGHTS = sorted(glob.glob(os.path.join(ROOT, "data", "odds", "2*.json")))


def bet_key(day, gid, pid, market, line, side, price):
    return (day, gid, pid, market, line, side, price)


def lab_bets(day, by_game):
    """What the Lab's scorer bets that night, limited to the live markets (the Lab also scored points and assists)."""
    return {bet_key(b["day"], b["gid"], b["pid"], b["m"], b["line"], b["side"], b["price"])
            for b in lab.run_np1({day: by_game}, {}) if b["m"] in LIVE_MARKETS}


def live_bets(day, by_game):
    """What the live rule bets that night: every B or C read in the Lab's order, first per player and market."""
    seen, out = set(), set()
    for gid, fs in by_game.items():
        for f in fs:
            for r in np1.signals(f, LIVE_MARKETS, CFG):
                if (r["pid"], r["market"]) not in seen:
                    seen.add((r["pid"], r["market"]))
                    out.add(bet_key(day, gid, r["pid"], r["market"], r["line"], r["side"], r["price"]))
    return out


class TestParityWithTheLab(unittest.TestCase):
    def test_every_stored_night_gives_the_same_bets(self):
        self.assertTrue(ODDS_NIGHTS, "no stored odds nights found")
        total = 0
        for path in ODDS_NIGHTS:
            with open(path, encoding="utf-8") as fh:
                doc = json.load(fh)
            by_game = collections.defaultdict(list)
            for f in sorted(doc["fetches"], key=lambda x: x["at"]):
                by_game[f["game_id"]].append(f)
            with self.subTest(night=doc["date"]):
                expected = lab_bets(doc["date"], dict(by_game))
                self.assertEqual(live_bets(doc["date"], dict(by_game)), expected)
                total += len(expected)
        print("NP1 parity: %d bets identical over %d stored nights" % (total, len(ODDS_NIGHTS)))


if __name__ == "__main__":
    unittest.main()
