"""2026-11-20: the stats API answers at most 100 rows per request. nhl.stats_report pages through a window and
returns every row, or None (never a partial list) when any page fails or the source comes up short of its own total."""
import json
import os
import random
import tempfile
import unittest
import urllib.parse
from unittest import mock

import helpers   # noqa: F401  (puts scripts/ on the path)
import common
import nhl
import stats

CAP = 100


class FakeApi:
    """A stats API that holds `n` rows, caps every answer at CAP rows and honours start; `fail_on` fails that request number.
    Like the real one, it reshuffles the rows on every request unless the request names a sort."""

    def __init__(self, n, fail_on=None, status=200):
        self.rows = [{"playerId": i} for i in range(n)]
        self.fail_on, self.status, self.starts = fail_on, status, []

    def get(self, url, timeout=25, **kw):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        start, limit = int(q["start"][0]), int(q["limit"][0])
        self.starts.append(start)
        if len(self.starts) == self.fail_on:
            return common.Http(503, {}, b"", "HTTP 503")
        rows = self.rows if "sort" in q else random.sample(self.rows, len(self.rows))
        page = rows[start:start + min(limit, CAP)]
        return common.Http(self.status, {}, json.dumps({"data": page, "total": len(self.rows)}).encode())


def pull(api):
    with mock.patch.object(common, "http_get", api.get), mock.patch.object(nhl.time, "sleep") as nap:
        return nhl.stats_report("skater/summary", 20262027, "2026-11-12", "2026-11-18"), nap


class Paging(unittest.TestCase):
    def test_a_window_over_the_cap_comes_back_whole_and_in_order(self):
        api = FakeApi(936)
        rows, _ = pull(api)
        self.assertEqual(rows, api.rows)
        self.assertEqual(api.starts, list(range(0, 936, CAP)))

    def test_no_row_is_repeated_or_dropped_between_pages(self):
        api = FakeApi(936)
        rows, _ = pull(api)
        self.assertEqual(len({r["playerId"] for r in rows}), 936)

    def test_an_exact_multiple_of_the_cap_asks_no_extra_page(self):
        api = FakeApi(300)
        rows, _ = pull(api)
        self.assertEqual(len(rows), 300)
        self.assertEqual(api.starts, [0, 100, 200])

    def test_a_window_under_the_cap_is_one_request(self):
        api = FakeApi(96)
        rows, _ = pull(api)
        self.assertEqual(len(rows), 96)
        self.assertEqual(api.starts, [0])

    def test_an_empty_window_is_an_empty_list_not_a_failure(self):
        rows, _ = pull(FakeApi(0))
        self.assertEqual(rows, [])

    def test_every_page_is_followed_by_the_polite_pause(self):
        _, nap = pull(FakeApi(250))
        self.assertEqual(nap.call_count, 3)

    def test_a_failed_page_mid_way_returns_none_not_the_rows_so_far(self):
        rows, _ = pull(FakeApi(450, fail_on=3))
        self.assertIsNone(rows)

    def test_a_source_that_runs_dry_before_its_total_returns_none(self):
        api = FakeApi(250)
        api.rows = api.rows[:150]
        real = api.get

        def lying(url, **kw):
            r = real(url, **kw)
            js = json.loads(r.body)
            js["total"] = 250
            return common.Http(200, {}, json.dumps(js).encode())
        api.get = lying
        rows, _ = pull(api)
        self.assertIsNone(rows)

    def test_a_failed_pull_is_counted_as_a_failed_source(self):
        before = dict(nhl.SOURCES.get("nhl_stats", {"failed": 0}))["failed"]
        pull(FakeApi(450, fail_on=2))
        self.assertEqual(nhl.SOURCES["nhl_stats"]["failed"], before + 1)

    def test_a_failed_pull_says_which_page_and_why(self):
        pull(FakeApi(450, fail_on=3))
        self.assertIn("start 200", nhl.STATS_LAST_ERROR[0])
        self.assertIn("HTTP 503", nhl.STATS_LAST_ERROR[0])
        pull(FakeApi(50))
        self.assertIsNone(nhl.STATS_LAST_ERROR[0])


class RequestForm(unittest.TestCase):
    """2026-12-24: the stats REST answered HTTP 400 "Unsupported request (SEASON)" to seasonId in the filter.
    The window is asked for by dates alone first; a 400 moves to the next form, anything else does not."""

    def setUp(self):
        nhl.STATS_FORM_USED[0] = None

    def pull_with(self, accepts, status=400):
        urls = []

        def get(url, timeout=25, **kw):
            urls.append(url)
            exp = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)["cayenneExp"][0]
            if accepts("seasonId" in exp):
                return common.Http(200, {}, json.dumps({"data": [{"playerId": 1}], "total": 1}).encode())
            return common.Http(status, {}, b'{"message":"Unsupported request (SEASON)"}', "HTTP %d" % status)
        with mock.patch.object(common, "http_get", get), mock.patch.object(nhl.time, "sleep"):
            rows = nhl.stats_report("skater/summary", 20262027, "2026-12-22", "2026-12-22")
        return rows, urls

    def test_dates_alone_are_asked_first_and_recorded(self):
        rows, urls = self.pull_with(lambda has_season: not has_season)
        self.assertEqual((rows, len(urls)), ([{"playerId": 1}], 1))
        self.assertNotIn("seasonId", urls[0])
        self.assertEqual(nhl.STATS_FORM_USED[0], "dates")

    def test_a_400_falls_back_to_the_season_form(self):
        rows, urls = self.pull_with(lambda has_season: has_season)
        self.assertEqual((rows, len(urls)), ([{"playerId": 1}], 2))
        self.assertEqual(nhl.STATS_FORM_USED[0], "season_and_dates")

    def test_the_form_that_worked_is_asked_first_next_time(self):
        self.pull_with(lambda has_season: has_season)
        _, urls = self.pull_with(lambda has_season: has_season)
        self.assertEqual(len(urls), 1)

    def test_a_server_error_does_not_try_another_form(self):
        rows, urls = self.pull_with(lambda has_season: False, status=503)
        self.assertEqual((rows, len(urls)), (None, 1))
        self.assertIsNone(nhl.STATS_FORM_USED[0])

    def test_both_forms_refused_is_a_failure_that_names_the_answer(self):
        rows, urls = self.pull_with(lambda has_season: False)
        self.assertEqual((rows, len(urls)), (None, 2))
        self.assertIn("Unsupported request (SEASON)", nhl.STATS_LAST_ERROR[0])

    def test_the_accepted_form_is_written_to_the_meta(self):
        tmp = tempfile.mkdtemp(prefix="pc_stats_")
        nhl.STATS_FORM_USED[0] = "dates"
        with mock.patch.object(stats, "meta_path", lambda: os.path.join(tmp, "meta.json")), \
                mock.patch.object(stats, "window_dir", lambda season: tmp), \
                mock.patch.object(stats, "expected_team_games", lambda g, s: {"1:A": "2026-10-02"}), \
                mock.patch.object(stats, "pull_window", lambda *a: ([], [])), \
                mock.patch.object(stats, "compact", lambda *a: {"doc": 1}), \
                mock.patch.object(stats, "verify_window", lambda doc, meta: ({}, {})):
            stats.update_season(20262027, "2026-10-01", [], common.parse_iso("2026-10-12T12:00:00+00:00"), {})
        self.assertEqual(common.read_json(os.path.join(tmp, "meta.json"), {})["stats_form"], "dates")


class WeekFallback(unittest.TestCase):
    """stats.pull_window: a week the source will not give whole is asked for one game day at a time."""

    def run_pull(self, answers):
        def fake(report, season, d0, d1):
            return answers(report, d0, d1)
        with mock.patch.object(nhl, "stats_report", fake):
            return stats.pull_window(20262027, "2026-12-15", "2026-12-21", ["2026-12-15", "2026-12-17"])

    def test_whole_week_answers_no_day_requests(self):
        asked = []
        sk, tm = self.run_pull(lambda r, a, b: asked.append((a, b)) or [{"r": r}])
        self.assertEqual(asked, [("2026-12-15", "2026-12-21")] * 2)
        self.assertEqual((len(sk), len(tm)), (1, 1))

    def test_a_week_that_fails_is_rebuilt_from_its_game_days(self):
        sk, tm = self.run_pull(lambda r, a, b: None if a != b else [{"day": a}])
        self.assertEqual([r["day"] for r in sk], ["2026-12-15", "2026-12-17"])
        self.assertEqual(len(tm), 2)

    def test_one_failed_day_fails_the_window_whole(self):
        self.assertEqual(self.run_pull(lambda r, a, b: None if a != b or a == "2026-12-17" else [{}]), (None, None))


def box(away_sog=30, home_sog=28):
    def skaters(n, sog):
        return [{"playerId": i, "name": {"default": "P. %d" % i}, "toi": "15:30", "sog": sog if i == 0 else 0,
                 "goals": 0, "assists": 0, "points": 0} for i in range(n)]
    side = lambda: {"forwards": skaters(12, 0), "defense": skaters(6, 0), "goalies": [{"playerId": 99, "toi": "60:00"}]}
    pbg = {"awayTeam": side(), "homeTeam": side()}
    pbg["awayTeam"]["forwards"][0].update(sog=away_sog, goals=1, points=1)
    pbg["homeTeam"]["forwards"][1].update(sog=home_sog)
    pbg["homeTeam"]["defense"][0]["toi"] = "00:00"
    return {"gameState": "OFF", "gameOutcome": {"lastPeriodType": "REG"}, "awayTeam": {"abbrev": "BOS", "score": 1, "sog": away_sog},
            "homeTeam": {"abbrev": "STL", "score": 0, "sog": home_sog}, "playerByGameStats": pbg}


class BoxscoreFallback(unittest.TestCase):
    """2026-12-24: the stats REST answered HTTP 400 to every request for games after 12-17. The same rows come from api-web."""

    def test_a_400_keeps_the_start_of_its_answer_for_the_status_line(self):
        body = b'{"message": "Bad   request:\n unknown sort"}' + b"x" * 500
        api = mock.Mock(return_value=common.Http(400, {}, body, "HTTP 400"))
        with mock.patch.object(common, "http_get", api):
            self.assertIsNone(nhl.stats_report("skater/summary", 20262027, "2026-12-22", "2026-12-22"))
        err = nhl.STATS_LAST_ERROR[0]
        self.assertIn("HTTP 400 {\"message\": \"Bad request: unknown sort", err)
        self.assertLessEqual(len(err.split("HTTP 400 ")[1]), nhl.ERROR_BODY_CHARS)

    def test_boxscore_rows_have_the_shape_compact_reads(self):
        with mock.patch.object(nhl, "boxscore", lambda gid: box()):
            sk, tm = nhl.boxscore_rows(2026020551, "2026-12-17")
        doc = stats.compact(20262027, sk, tm)
        self.assertEqual(len(doc["teams"]), 2)
        self.assertEqual(len(doc["skaters"]), 35)            # 36 dressed, one with no ice time
        away = next(t for t in doc["teams"] if t[2] == "BOS")
        self.assertEqual(away, [2026020551, "2026-12-17", "BOS", "STL", 0, 30, 28, 1, 0])
        self.assertEqual(sum(1 for r in doc["skaters"] if r[3] == "STL"), 17)
        self.assertEqual(doc["skaters"][0][6], 930)
        self.assertEqual({v[1] for v in doc["players"].values()}, {"F", "D"})

    def test_boxscore_rows_pass_the_shot_check(self):
        with mock.patch.object(nhl, "boxscore", lambda gid: box()):
            sk, tm = nhl.boxscore_rows(2026020551, "2026-12-17")
        ok, bad = stats.verify_window(stats.compact(20262027, sk, tm), {}, fetch_pbp=False)
        self.assertEqual((sorted(ok), bad), (["2026020551:BOS", "2026020551:STL"], {}))

    def test_a_game_not_final_or_missing_gives_nothing(self):
        for b in (None, dict(box(), gameState="LIVE"), {"gameState": "OFF"}):
            with mock.patch.object(nhl, "boxscore", lambda gid, b=b: b):
                self.assertIsNone(nhl.boxscore_rows(1, "2026-12-17"))

    def test_a_shootout_winners_goal_is_left_out_like_the_stats_REST_does(self):
        b = dict(box(), gameOutcome={"lastPeriodType": "SO"})
        b["awayTeam"], b["homeTeam"] = dict(b["awayTeam"], score=3), dict(b["homeTeam"], score=2)
        b["playerByGameStats"]["awayTeam"]["forwards"][0].update(goals=1)
        b["playerByGameStats"]["awayTeam"]["forwards"][1].update(goals=1)
        b["playerByGameStats"]["homeTeam"]["forwards"][0].update(goals=2)
        with mock.patch.object(nhl, "boxscore", lambda gid: b):
            sk, tm = nhl.boxscore_rows(1, "2026-12-17")
        gf = {t["opponentTeamAbbrev"]: (t["goalsFor"], t["goalsAgainst"]) for t in tm}
        self.assertEqual((gf["STL"], gf["BOS"]), ((2, 2), (2, 2)))
        for abbrev, goals in (("BOS", 2), ("STL", 2)):
            self.assertEqual(sum(r["goals"] for r in sk if r["teamAbbrev"] == abbrev), goals)

    def test_an_overtime_score_is_kept_whole(self):
        b = dict(box(), gameOutcome={"lastPeriodType": "OT"})
        with mock.patch.object(nhl, "boxscore", lambda gid: b):
            _, tm = nhl.boxscore_rows(1, "2026-12-17")
        self.assertEqual({(t["goalsFor"], t["goalsAgainst"]) for t in tm}, {(1, 0), (0, 1)})

    def test_boxscore_window_reads_what_it_can_and_names_the_rest(self):
        boxes = {1: box(), 3: box()}
        with mock.patch.object(nhl, "boxscore", lambda gid: boxes.get(gid)), mock.patch.object(stats.time, "sleep") as nap:
            sk, tm, missed = stats.boxscore_window({1: "2026-12-17", 2: "2026-12-17", 3: "2026-12-17"})
        self.assertEqual((len(sk), len(tm), missed), (70, 4, [2]))
        self.assertEqual(nap.call_count, 2)                  # a pause between requests, not before the first

    def test_no_boxscore_readable_gives_nothing(self):
        with mock.patch.object(nhl, "boxscore", lambda gid: None), mock.patch.object(stats.time, "sleep"):
            self.assertEqual(stats.boxscore_window({1: "2026-12-17"}), (None, None, [1]))

    def test_merge_keeps_held_games_and_full_names(self):
        held = {"players": {"0": ["Alex Full", "F"], "7": ["Seven Full", "D"]},
                "skaters": [[0, 10, "2026-12-16", "BOS", "STL", 0, 900, 1, 0, 0, 0], [7, 10, "2026-12-16", "STL", "BOS", 1, 900, 1, 0, 0, 0],
                            [0, 11, "2026-12-17", "BOS", "STL", 0, 900, 1, 0, 0, 0]],
                "teams": [[10, "2026-12-16", "BOS", "STL", 0, 30, 28, 1, 0], [11, "2026-12-17", "BOS", "STL", 0, 1, 1, 1, 0]]}
        new = {"season": 1, "skater_fields": [], "team_fields": [], "players": {"0": ["A. P", "F"], "5": ["B. Q", "F"]},
               "skaters": [[0, 11, "2026-12-17", "BOS", "STL", 0, 930, 2, 0, 0, 0]],
               "teams": [[11, "2026-12-17", "BOS", "STL", 0, 2, 2, 1, 0]]}
        out = stats.merge_window(held, new)
        self.assertEqual(out["players"]["0"][0], "Alex Full")
        self.assertEqual(out["players"]["5"][0], "B. Q")
        self.assertEqual([r[1] for r in out["skaters"]], [10, 10, 11])
        self.assertEqual([r[7] for r in out["skaters"] if r[1] == 11], [2])
        self.assertEqual([t[5] for t in out["teams"]], [30, 2])
        self.assertIs(stats.merge_window(None, new), new)


class LastError(unittest.TestCase):
    """stats.update_season: meta["last_error"] keeps this run's last failed window even if a later one succeeds."""

    def update(self, answers):
        tmp = tempfile.mkdtemp(prefix="pc_stats_")
        calls = []

        def fake_pull(season, d0, d1, game_days):
            calls.append(d0)
            return answers(len(calls))

        with mock.patch.object(stats, "meta_path", lambda: os.path.join(tmp, "meta.json")), \
                mock.patch.object(stats, "window_dir", lambda season: tmp), \
                mock.patch.object(stats, "expected_team_games", lambda g, s: {"1:A": "2026-10-02", "2:A": "2026-10-10"}), \
                mock.patch.object(stats, "pull_window", fake_pull), \
                mock.patch.object(stats, "compact", lambda *a: {"doc": 1}), \
                mock.patch.object(stats, "verify_window", lambda doc, meta: ({}, {})):
            result = stats.update_season(20262027, "2026-10-01", [], common.parse_iso("2026-10-12T12:00:00+00:00"), {})
        return result, common.read_json(os.path.join(tmp, "meta.json"), {})

    def update_with_boxscores(self, tmp, now, box_window, due=None):
        """One update_season where the stats REST refuses, so the boxscores are asked."""
        expected = {"1:A": "2026-10-02", "1:B": "2026-10-02", "2:A": "2026-10-03", "2:B": "2026-10-03"}
        nhl.STATS_LAST_ERROR[0] = "HTTP 400 bad sort"
        with mock.patch.object(stats, "meta_path", lambda: os.path.join(tmp, "meta.json")), \
                mock.patch.object(stats, "window_dir", lambda season: tmp), \
                mock.patch.object(stats, "expected_team_games", lambda g, s: expected), \
                mock.patch.object(stats, "pull_window", lambda *a: (None, None)), \
                mock.patch.object(stats, "boxscore_window", box_window), \
                mock.patch.object(stats, "compact", lambda *a: {"doc": 1}), \
                mock.patch.object(stats, "merge_window", lambda held, new: new), \
                mock.patch.object(stats, "verify_window", lambda doc, meta: ({"1:A": 1, "1:B": 1}, {})):
            return stats.update_season(20262027, "2026-10-01", [], common.parse_iso(now), {})

    def test_boxscore_fallback_is_named_in_the_note_and_the_meta(self):
        tmp = tempfile.mkdtemp(prefix="pc_stats_")
        seen = []
        result = self.update_with_boxscores(tmp, "2026-10-12T12:00:00+00:00", lambda g: seen.append(dict(g)) or ([], [], []))
        meta = common.read_json(os.path.join(tmp, "meta.json"), {})
        self.assertIn("1 window(s) read, 1 from boxscores", result["note"])
        self.assertEqual((meta["last_error"], meta["last_source"]), ("HTTP 400 bad sort", "boxscore"))
        self.assertEqual(common.parse_iso(meta["fallback_at"]), common.parse_iso("2026-10-12T12:00:00+00:00"))
        self.assertEqual(seen, [{1: "2026-10-02", 2: "2026-10-03"}])

    def test_games_already_verified_are_not_pulled_again(self):
        tmp = tempfile.mkdtemp(prefix="pc_stats_")
        common.write_json(os.path.join(tmp, "meta.json"), {"season": 20262027, "verified": {"1:A": 1, "1:B": 1}, "bad": {}})
        seen = []
        self.update_with_boxscores(tmp, "2026-10-12T12:00:00+00:00", lambda g: seen.append(dict(g)) or ([], [], []))
        self.assertEqual(seen, [{2: "2026-10-03"}])

    def test_a_missed_boxscore_holds_the_next_pull_for_thirty_minutes(self):
        tmp = tempfile.mkdtemp(prefix="pc_stats_")
        calls = []
        miss = lambda g: calls.append(1) or (None, None, list(g))
        r1 = self.update_with_boxscores(tmp, "2026-10-12T12:00:00+00:00", miss)
        self.assertEqual((r1["status"], len(calls)), ("failed", 1))
        self.assertIn("HTTP 400 bad sort", r1["note"])
        self.update_with_boxscores(tmp, "2026-10-12T12:15:00+00:00", miss)
        self.assertEqual(len(calls), 1)                      # inside the hold: no boxscore requests
        self.update_with_boxscores(tmp, "2026-10-12T12:31:00+00:00", miss)
        self.assertEqual(len(calls), 2)

    def answers(self, n):
        if n == 1:
            nhl.STATS_LAST_ERROR[0] = "HTTP 503"
            return None, None
        nhl.STATS_LAST_ERROR[0] = None
        return [], []

    def test_a_later_good_window_does_not_erase_the_earlier_failure(self):
        _, meta = self.update(self.answers)
        self.assertEqual(meta["last_error"], "HTTP 503")

    def test_no_failed_window_leaves_no_error(self):
        _, meta = self.update(lambda n: ([], []))
        self.assertIsNone(meta["last_error"])


if __name__ == "__main__":
    unittest.main()
