"""gamelogs.py: the Games tab's player stats file. Display only: lines and links come from today's Hard Rock reads."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import gamelogs  # noqa: E402
import odds  # noqa: E402
import stats  # noqa: E402

SEASON = 20262027
SLATE = "2026-12-09"
SLIP_ID = "4866918274142699917"
OLD_SLIP_ID = "1111111111111111111"
HR_SLIP = odds.HR_SHARE + SLIP_ID


def row(gid, date, team="DAL", opp="TOR", home=True, shots=0, goals=0, assists=0):
    return [8478420, gid, date, team, opp, 1 if home else 0, 1100, shots, goals, assists, goals + assists]


def make_store(n_games=12):
    doc = {"players": {"8478420": ["Mikko Rantanen", "F"], "8999999": ["No Games", "D"]},
           "skaters": [row(2025020001, "2026-04-01", shots=9)] +
                      [row(2026020100 + i, "2026-11-%02d" % (i + 1), shots=i, goals=i % 2, assists=1) for i in range(n_games)],
           "teams": []}
    st = stats.Store()
    st.add(doc)
    return st.finish()


def roster(team):
    if team == "DAL":
        return [{"id": 8478420, "first": "Mikko", "last": "Rantanen", "team": "DAL", "pos": "F", "headshot": "https://x/y.png"},
                {"id": 8999999, "first": "No", "last": "Games", "team": "DAL", "pos": "D"}]
    return []


def outcome(side, line, pid=8478420, link=None):
    o = {"name": "Mikko Rantanen", "pid": pid, "team": "DAL", "side": side, "line": line, "price": -110}
    if link:
        o["link"] = "https://app.hardrock.bet/?deep_link_value=betslip/" + link
    return o


def fetch(pull, at, markets, game_id=1):
    return {"game_id": game_id, "pull": pull, "at": at,
            "markets": {m: {"outcomes": outs} for m, outs in markets.items()}}


GAMES = [{"id": 1, "away": "TOR", "home": "DAL"}]


class Lines(unittest.TestCase):
    def test_newest_read_sets_the_line_and_its_link_is_kept(self):
        doc = {"fetches": [
            fetch("A", "2026-12-09T13:00:00-05:00", {"shots": [outcome("over", 2.5), outcome("under", 2.5)]}),
            fetch("B", "2026-12-09T17:00:00-05:00", {"shots": [outcome("over", 2.5, link=OLD_SLIP_ID), outcome("under", 2.5, link=OLD_SLIP_ID)]}),
            fetch("C", "2026-12-09T18:00:00-05:00", {"shots": [outcome("over", 3.5, link=SLIP_ID), outcome("under", 3.5, link=SLIP_ID)]})]}
        lines, links = gamelogs.lines_and_links(doc)
        self.assertEqual(lines["8478420"], {"hardrock": {"sog": 3.5}})
        self.assertEqual(links["8478420"]["sog"], {"over": {"hr": HR_SLIP}, "under": {"hr": HR_SLIP}})

    def test_a_link_from_an_older_read_at_a_moved_line_is_dropped(self):
        doc = {"fetches": [
            fetch("B", "2026-12-09T17:00:00-05:00", {"shots": [outcome("over", 2.5, link=OLD_SLIP_ID)]}),
            fetch("A", "2026-12-09T18:00:00-05:00", {"shots": [outcome("over", 3.5)]})]}
        lines, links = gamelogs.lines_and_links(doc)
        self.assertEqual(lines["8478420"]["hardrock"]["sog"], 3.5)
        self.assertEqual(links, {})

    def test_each_market_maps_to_its_stat_and_an_unlinked_outcome_has_no_link(self):
        doc = {"fetches": [fetch("C", "2026-12-09T18:00:00-05:00", {"points": [outcome("over", 0.5)], "goals": [outcome("over", 0.5, link=SLIP_ID)]})]}
        lines, links = gamelogs.lines_and_links(doc)
        self.assertEqual(lines["8478420"]["hardrock"], {"pts": 0.5, "g": 0.5})
        self.assertEqual(list(links["8478420"]), ["g"])

    def test_no_odds_means_no_lines(self):
        self.assertEqual(gamelogs.lines_and_links(None), ({}, {}))


class Build(unittest.TestCase):
    def build(self, store=None, games=GAMES, doc=None):
        return gamelogs.build(SLATE, games, SEASON, store or make_store(), roster, doc)

    def test_the_player_carries_last_ten_logs_season_arrays_and_todays_line(self):
        doc = {"fetches": [fetch("C", "2026-12-09T18:00:00-05:00", {"shots": [outcome("over", 2.5, link=SLIP_ID)]})]}
        out = self.build(doc=doc)
        self.assertEqual(out["date"], SLATE)
        p = out["players"]["8478420"]
        self.assertEqual((p["name"], p["team"], p["pos"], p["lines"]), ("Mikko Rantanen", "DAL", "F", {"hardrock": {"sog": 2.5}}))
        self.assertEqual(len(p["logs"]), gamelogs.LAST_GAMES)
        self.assertEqual(p["logs"][-1], {"date": "2026-11-12", "opp": "TOR", "home": 1, "sog": 11, "g": 1, "a": 1, "pts": 2})
        self.assertEqual(p["season"]["sog"], list(range(12)))                 # last season's game is not in this season's array
        self.assertEqual(p["bet_links"]["sog"]["over"]["hr"], HR_SLIP)

    def test_a_player_with_no_games_and_a_team_with_no_roster_are_left_out(self):
        self.assertEqual(list(self.build()["players"]), ["8478420"])

    def test_nothing_to_publish_without_games_or_stats(self):
        self.assertIsNone(self.build(games=[]))
        self.assertIsNone(gamelogs.build(SLATE, GAMES, SEASON, None, roster, None))
        self.assertIsNone(gamelogs.build(SLATE, [{"away": "BOS", "home": "NYR"}], SEASON, make_store(), roster, None))


if __name__ == "__main__":
    unittest.main()
