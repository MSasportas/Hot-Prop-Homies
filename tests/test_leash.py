"""leash: the live leash for both sports (DS spec P1 section 3). The sport modules are stubbed: the logic is one shared file."""
import datetime
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import leash  # noqa: E402

ET = datetime.timezone(datetime.timedelta(hours=-5))
NOW = datetime.datetime(2026, 12, 10, 12, 0, tzinfo=ET)
UNITS = {"r0": 0.0, "r1": -0.20, "h_rule": 2.4, "h_rule_probation": 1.4, "h_market": 2.8, "h_market_probation": 1.8,
         "probation_bets": 50, "min_bets": 10, "min_bets_market": 20}
CLV = {"k_pts": 0.015, "sigma_default": 0.057, "sigma_floor": 0.04, "sigma_cap": 0.08, "h": 10.0, "warn_threshold_mult": 0.5,
       "baseline_min_n": 50, "baseline_floor": -0.02}
SCOPES = [{"id": "gap_guard:*", "markets": "*", "live_from": "2026-10-20", "probation": False},
          {"id": "gap_guard:shots", "markets": ["shots"], "level": "market", "live_from": "2026-10-20", "probation": False},
          {"id": "gap_guard:points", "markets": ["points"], "level": "market", "live_from": "2026-10-20", "probation": False}]


class Common:
    """The bits of a sport's common.py the leash uses, over a temp directory."""
    def __init__(self, root):
        self.ROOT, self.root = root, root

    def dpath(self, *parts):
        return os.path.join(self.root, "data", *parts)

    def iso(self, dt):
        return dt.isoformat()

    def parse_iso(self, s):
        return datetime.datetime.fromisoformat(s)

    def slate_date(self, at):
        return at.date().isoformat()

    def register_secret(self, s):
        pass

    def read_json(self, path, default=None):
        try:
            with open(path, encoding="utf-8") as fh:
                return json.load(fh)
        except (OSError, ValueError):
            return default

    def write_json(self, path, obj):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(obj, fh)


class Odds:
    @staticmethod
    def decimal(american):
        return 1 + american / 100.0 if american > 0 else 1 + 100.0 / -american


class Record:
    def __init__(self):
        self.items = {}

    def read_events(self):
        return []

    def fold(self, _events):
        return self.items

    def add(self, i, slate, market, result, price=-110, at=None, kind="single", **shown):
        units = Odds.decimal(price) - 1 if result == "W" else -1.0
        self.items["%s:%03d" % (slate, i)] = {
            "id": "%s:%03d" % (slate, i), "kind": kind, "slate": slate, "shown": dict({"market": market}, **shown),
            "graded": {"result": result, "price": price, "units": units, "at": at or "%sT23:00:00-05:00" % slate}}


class LeashCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "config"))
        self.rules_path = os.path.join(self.root, "config", "rules.json")
        self.write_cfg(SCOPES)
        with open(self.rules_path, "w") as fh:
            json.dump({"ops": {"gap_guard": {"active": True}}}, fh)
        open(os.path.join(self.root, "config", "lab_retired.jsonl"), "w").close()
        with open(os.path.join(self.root, "config", "lab.json"), "w") as fh:
            json.dump({"tests": [{"id": "T1"}]}, fh)
        self.common, self.record, self.posts = Common(self.root), Record(), []
        self.env = {"common": self.common, "record": self.record, "odds": Odds, "rule_path": "/ops/gap_guard",
                    "default_market": "shots"}

    def tearDown(self):
        self.tmp.cleanup()

    def write_cfg(self, scopes, units=None):
        with open(os.path.join(self.root, "config", "leash.json"), "w") as fh:
            json.dump({"version": 1, "units": units or UNITS, "clv": CLV, "scopes": scopes}, fh)

    def check(self, now=NOW):
        return leash.check("NHL", "gap_guard", now, self.root, self.env, post=self.posts.append)

    def rules(self):
        return self.common.read_json(self.rules_path)["ops"]["gap_guard"]

    def archive(self):
        with open(os.path.join(self.root, "config", "lab_retired.jsonl")) as fh:
            return [json.loads(x) for x in fh if x.strip()]

    def losses(self, n, market="shots", start=0, slate="2026-11-01"):
        for i in range(start, start + n):
            self.record.add(i, slate, market, "L", at="2026-11-01T22:%02d:00-05:00" % (i % 60))


class Triggers(LeashCase):
    def test_twelve_net_losses_do_not_trip_the_rule_but_the_thirteenth_does(self):
        self.losses(12)
        self.assertFalse(self.check()["active"])
        self.losses(1, start=12)
        r = self.check()
        self.assertTrue(r["active"])
        self.assertEqual(r["scopes"]["gap_guard:*"]["status"], leash.SUSPENDED)

    def test_no_trigger_before_the_minimum_bets_even_when_s_is_over_the_line(self):
        self.write_cfg([dict(SCOPES[0], probation=True)] + SCOPES[1:])
        self.losses(8)
        r = self.check()["scopes"]["gap_guard:*"]
        self.assertGreaterEqual(r["S"], 1.4)
        self.assertFalse(r["suspended"])

    def test_one_early_loss_never_trips(self):
        self.losses(1)
        self.assertFalse(self.check()["active"])

    def test_the_old_ten_straight_losses_trigger_is_gone(self):
        for i in range(10):
            self.record.add(i, "2026-11-01", "shots", "L")
        for i in range(10, 80):
            self.record.add(i, "2026-11-02", "shots", "W" if i % 2 else "L")
        self.assertFalse(self.check()["active"])

    def test_a_streak_is_informational_from_eight_only(self):
        self.losses(7)
        self.assertIsNone(self.check()["consec_l"])
        self.losses(2, start=7)
        self.assertEqual(self.check()["consec_l"], 9)

    def test_a_market_trips_alone_and_the_rule_stays_on(self):
        for i in range(24):                     # a points loss, then a shots win: the rule breaks even, points bleeds
            self.record.add(100 + i, "2026-11-01", "points", "L", at="2026-11-01T22:%02d:00-05:00" % (2 * i % 60))
            self.record.add(200 + i, "2026-11-01", "shots", "W", price=100, at="2026-11-01T22:%02d:30-05:00" % (2 * i % 60))
        r = self.check()
        self.assertEqual(r["suspended_scopes"], ["gap_guard:points"])
        self.assertEqual(self.rules().get("suspended_markets"), ["points"])
        self.assertFalse(self.rules().get("suspended", False))

    def test_the_market_line_is_higher_than_the_rule_line(self):
        self.losses(13, "points")
        r = self.check()
        self.assertGreaterEqual(r["scopes"]["gap_guard:*"]["S"], 2.4)
        self.assertEqual(r["scopes"]["gap_guard:points"]["status"], leash.ACTIVE)

    def test_a_market_scope_ignores_other_markets(self):
        self.losses(30, "shots")
        r = self.check()
        self.assertEqual(r["scopes"]["gap_guard:points"]["n"], 0)

    def test_bets_before_live_from_are_ignored(self):
        for i in range(30):
            self.record.add(i, "2026-10-01", "shots", "L")
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["n"], 0)

    def test_voids_pushes_parlays_and_replays_are_ignored(self):
        self.record.add(1, "2026-11-01", "shots", "PUSH")
        self.record.add(2, "2026-11-01", "shots", "VOID")
        self.record.add(3, "2026-11-01", "shots", "L", kind="parlay")
        self.record.add(4, "2026-11-01", "shots", "L", replay=True)
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["n"], 0)

    def test_probation_uses_the_tighter_line_for_the_first_fifty_bets(self):
        scopes = [dict(SCOPES[0], probation=True)] + SCOPES[1:]
        self.write_cfg(scopes)
        self.losses(10)
        self.assertTrue(self.check()["active"])

    def test_probation_ends_after_fifty_bets(self):
        scopes = [dict(SCOPES[0], probation=True)] + SCOPES[1:]
        self.write_cfg(scopes)
        for i in range(50):
            self.record.add(i, "2026-11-01", "shots", "W" if i < 30 else "L", at="2026-11-01T22:%02d:00-05:00" % i)
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["h"], 1.4)
        self.record.add(50, "2026-11-01", "shots", "W", at="2026-11-01T23:50:00-05:00")
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["h"], 2.4)

    def test_a_market_needs_twenty_bets_and_trips_at_the_market_line(self):
        self.losses(19, "points")
        self.assertFalse(self.check()["scopes"]["gap_guard:points"]["suspended"])
        self.losses(1, "points", start=19)
        r = self.check()["scopes"]["gap_guard:points"]
        self.assertEqual((r["suspended"], r["h"]), (True, 2.8))

    def test_a_market_on_probation_trips_at_one_point_eight(self):
        self.write_cfg([SCOPES[0], SCOPES[1], dict(SCOPES[2], probation=True)])
        self.losses(20, "points")
        r = self.check()["scopes"]["gap_guard:points"]
        self.assertEqual((r["suspended"], r["h"]), (True, 1.8))

    def test_a_pulled_market_stays_pulled_and_never_drags_the_rule(self):
        for i in range(40):                     # points bleeds; the rest of the rule wins enough to keep S at zero
            self.record.add(100 + i, "2026-11-01", "points", "L", at="2026-11-01T22:%02d:00-05:00" % (i % 60))
            self.record.add(200 + i, "2026-11-01", "shots", "W", price=100, at="2026-11-01T22:%02d:30-05:00" % (i % 60))
        first = self.check()
        self.assertEqual(first["suspended_scopes"], ["gap_guard:points"])
        self.record.items = {k: v for k, v in self.record.items.items() if not k.startswith("2026-11-01:1")}      # points history gone
        later = self.check()
        self.assertEqual(later["suspended_scopes"], ["gap_guard:points"])
        self.assertFalse(self.rules().get("suspended", False))
        self.assertEqual(self.rules()["suspended_markets"], ["points"])

    def test_recomputing_from_scratch_gives_the_same_state(self):
        self.losses(10)
        a = self.check()["scopes"]
        b = self.check()["scopes"]
        self.assertEqual(a, b)

    def test_a_void_does_not_move_s(self):
        self.losses(10)
        before = self.check()["scopes"]["gap_guard:*"]["S"]
        self.record.add(99, "2026-11-02", "shots", "VOID")
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["S"], before)

    def test_today_s_records_do_not_trip_a_healthy_rule(self):
        for i in range(160):
            self.record.add(i, "2026-11-%02d" % (1 + i // 6), "shots", "W" if (i * 7) % 20 < 11 else "L",
                            at="2026-11-%02dT22:%02d:00-05:00" % (1 + i // 6, i % 60))
        self.assertFalse(self.check()["active"])


class Suspension(LeashCase):
    def trip(self):
        self.losses(19)
        return self.check()

    def test_a_trip_sets_the_flag_archives_and_messages_matt_in_plain_words(self):
        self.trip()
        self.assertTrue(self.rules()["suspended"])
        ev = self.archive()[0]
        self.assertEqual((ev["event"], ev["rule"]), ("suspended", "gap_guard:*"))
        self.assertEqual(self.posts, ['LEASH: NHL gap_guard:* suspended. Last 19 live bets -19.0u. Stopped new picks. '
                                      'Reply "restore gap_guard:*" to put it back on probation.'])

    def test_a_suspended_scope_stays_suspended_even_when_the_record_recovers(self):
        self.trip()
        for i in range(200, 260):
            self.record.add(i, "2026-11-05", "shots", "W", at="2026-11-05T22:%02d:00-05:00" % (i % 60))
        r = self.check(NOW + datetime.timedelta(hours=1))
        self.assertTrue(r["active"])
        self.assertTrue(self.rules()["suspended"])

    def test_one_alert_per_suspension_then_quiet(self):
        self.trip()
        self.check(NOW + datetime.timedelta(hours=5))
        self.assertEqual(len(self.posts), 1)
        self.check(NOW + datetime.timedelta(hours=25))
        self.assertEqual(len(self.posts), 1)

    def test_the_archive_gets_one_suspended_event(self):
        self.trip()
        self.check(NOW + datetime.timedelta(hours=30))
        self.assertEqual([e["event"] for e in self.archive()], ["suspended"])

    def test_old_picks_still_grade_after_a_suspension(self):
        self.trip()
        self.record.add(500, "2026-11-06", "shots", "W")
        r = self.check(NOW + datetime.timedelta(hours=1))
        self.assertEqual(r["scopes"]["gap_guard:*"]["n"], 20)

    def test_restore_clears_the_flag_resets_the_count_and_goes_to_probation(self):
        self.trip()
        self.assertTrue(leash.restore("NHL", "gap_guard:*", NOW, self.root, self.env))
        self.assertFalse(self.rules()["suspended"])
        self.assertEqual(self.archive()[-1]["event"], "restored")
        r = self.check(NOW + datetime.timedelta(hours=1))["scopes"]["gap_guard:*"]
        self.assertEqual((r["n"], r["S"], r["status"]), (0, 0.0, leash.PROBATION))
        self.assertFalse(r["suspended"])

    def test_a_market_flag_adds_and_removes_only_that_market(self):
        rules = {"ops": {"gap_guard": {}}}
        for scope in SCOPES[1:]:
            leash.apply_suspension(rules, "/ops/gap_guard", scope, True)
        leash.apply_suspension(rules, "/ops/gap_guard", SCOPES[1], False)
        self.assertEqual(rules["ops"]["gap_guard"]["suspended_markets"], ["points"])
        self.assertNotIn("suspended", rules["ops"]["gap_guard"])

    def test_unknown_scope_cannot_be_restored(self):
        with self.assertRaises(ValueError):
            leash.restore("NHL", "gap_guard:nope", NOW, self.root, self.env)

    def test_a_scope_on_probation_says_so_in_plain_words(self):
        self.write_cfg([dict(SCOPES[0], probation=True)] + SCOPES[1:])
        self.losses(3)
        self.assertEqual(self.check()["probation_lines"], ["New rule, still on trial: first 50 bets (3 so far)."])
        self.write_cfg(SCOPES)
        self.assertEqual(self.check()["probation_lines"], [])

    def test_text_for_the_page(self):
        self.assertEqual((leash.scope_label("gap_guard:*"), leash.scope_label("pin_solo:points")), ("all picks", "points"))


class Reentry(LeashCase):
    """A pulled scope goes back to the Lab with a way back (scripts/reentry.py)."""

    def lab_ids(self):
        with open(os.path.join(self.root, "config", "lab.json")) as fh:
            return [t["id"] for t in json.load(fh)["tests"]]

    def retest(self):
        with open(os.path.join(self.root, "config", "lab.json")) as fh:
            return [t for t in json.load(fh)["tests"] if t["id"].startswith("re_")]

    def test_a_pull_adds_a_lab_retest_counting_from_the_pull_date(self):
        self.losses(13)
        self.check()
        (track,) = self.retest()
        self.assertEqual(track["id"], "re_gap_guard_all")
        self.assertEqual(track["reentry"], {"scope": "gap_guard:*", "from": "2026-12-10", "pulls": 1})
        self.assertEqual((track["first_seen"], track["summary"], track["stats"]), ("2026-12-10", "research/reentry_gap_guard_all.json", "reentry"))
        self.assertEqual(self.lab_ids(), ["T1", "re_gap_guard_all"])

    def test_checking_again_does_not_add_a_second_retest(self):
        self.losses(13)
        self.check()
        self.check(NOW + datetime.timedelta(days=1))
        self.assertEqual(len(self.retest()), 1)

    def test_a_market_pull_gets_its_own_retest(self):
        for i in range(24):
            self.record.add(100 + i, "2026-11-01", "points", "L", at="2026-11-01T22:%02d:00-05:00" % (2 * i % 60))
            self.record.add(200 + i, "2026-11-01", "shots", "W", price=100, at="2026-11-01T22:%02d:30-05:00" % (2 * i % 60))
        self.check()
        self.assertEqual([t["id"] for t in self.retest()], ["re_gap_guard_points"])

    def test_the_sharps_restore_takes_the_retest_out_of_the_lab(self):
        self.losses(13)
        self.check()
        leash.restore("NHL", "gap_guard:*", NOW, self.root, self.env)
        self.assertEqual(self.lab_ids(), ["T1"])

    def test_a_second_pull_is_counted_for_the_higher_bar(self):
        self.losses(13)
        self.check()
        leash.restore("NHL", "gap_guard:*", NOW, self.root, self.env)
        self.record.items.clear()
        self.losses(10, slate="2026-12-11")                  # probation after a restore: 1.4 trips at 8 net losses and 10 bets
        later = NOW + datetime.timedelta(days=2)
        self.check(later)
        (track,) = self.retest()
        self.assertEqual(track["reentry"]["pulls"], 2)

    def test_a_missing_lab_file_never_stops_the_suspension(self):
        os.remove(os.path.join(self.root, "config", "lab.json"))
        self.losses(13)
        self.assertTrue(self.check()["active"])

    def test_the_paper_bets_of_a_suspended_scope_are_written_for_the_lab_each_run(self):
        calls = []

        def paper_bets(scope, since):
            calls.append((scope["id"], since))
            return [{"date": "2026-12-11", "price": -110, "pl": -1.0}, {"date": "2026-12-11", "price": 100, "pl": 1.0}, {"date": "2026-12-11", "price": 100, "pl": None}]
        self.env["paper_bets"] = paper_bets
        self.losses(13)
        self.check()
        self.check(NOW + datetime.timedelta(hours=1))
        self.assertEqual(calls[-1], ("gap_guard:*", "2026-12-10"))
        with open(os.path.join(self.root, "data", "research", "reentry_gap_guard_all.json")) as fh:
            doc = json.load(fh)["reentry"]
        self.assertEqual((doc["w"], doc["l"], doc["pending"], doc["units"]), (1, 1, 1, 0.0))
        self.assertEqual(len(doc["bets"]), 2)


class Closes(LeashCase):
    def write_clv(self, rows):
        d = os.path.join(self.root, "data", "clv")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "2026-11-01.jsonl"), "w") as fh:
            for r in rows:
                fh.write(json.dumps(r) + "\n")

    def bets_with_closes(self, n, clv_of):
        rows = []
        for i in range(n):
            self.record.add(i, "2026-11-01", "shots", "W" if i % 2 else "L", at="2026-11-01T22:%02d:%02d-05:00" % (i // 60, i % 60))
            rows.append({"id": "2026-11-01:%03d" % i, "status": "ok", "clv_ev_pin": clv_of(i)})
        self.write_clv(rows)

    def test_no_warning_before_the_baseline_has_fifty_closes(self):
        self.bets_with_closes(50, lambda i: -0.05)
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["C"], 0.0)

    def test_a_three_point_drop_after_the_baseline_warns_and_halves_the_line(self):
        self.bets_with_closes(100, lambda i: 0.0 if i < 50 else -0.03)
        r = self.check()["scopes"]["gap_guard:*"]
        self.assertGreaterEqual(r["C"], 10.0)
        self.assertEqual(r["status"], leash.SUSPENDED if r["S"] >= 1.2 else leash.WATCH)
        self.assertEqual(r["h"], 1.2)
        self.assertTrue(any(p.startswith("LEASH WATCH") or p.startswith("LEASH:") for p in self.posts))

    def test_bets_without_a_close_add_nothing(self):
        self.bets_with_closes(60, lambda i: 0.0)
        rows = [{"id": "2026-11-01:%03d" % i, "status": "no_close_missing"} for i in range(60)]
        self.write_clv(rows)
        r = self.check()["scopes"]["gap_guard:*"]
        self.assertEqual((r["C"], r["clv_closes"]), (0.0, 0))

    def test_a_read_time_clv_is_not_read(self):
        self.bets_with_closes(60, lambda i: None)
        self.assertEqual(self.check()["scopes"]["gap_guard:*"]["clv_closes"], 0)


class RuleScopes(LeashCase):
    """A second live rule (NP1 / q24) has its own scope: it counts only its own picks, trips alone and writes its own flag."""
    NEW = {"id": "np1:*", "markets": "*", "rule": "np1", "rule_path": "/np1", "live_from": "2026-12-08", "probation": True}

    def setUp(self):
        super().setUp()
        self.write_cfg(SCOPES + [self.NEW])
        with open(self.rules_path, "w") as fh:
            json.dump({"ops": {"gap_guard": {"active": True}}, "np1": {"active": True}}, fh)
        self.env = dict(self.env, default_rule="gap_guard")

    def new_rule_losses(self, n, start=0):
        for i in range(start, start + n):
            self.record.add(i, "2026-12-08", "shots", "L", at="2026-12-08T22:%02d:00-05:00" % i, rule="np1")

    def test_each_scope_counts_only_its_own_rules_picks(self):
        self.losses(3, slate="2026-12-08")
        self.new_rule_losses(2, start=10)
        sc = self.check()["scopes"]
        self.assertEqual((sc["gap_guard:*"]["n"], sc["np1:*"]["n"]), (3, 2))

    def test_the_new_rule_trips_alone_on_probation_and_sets_only_its_own_flag(self):
        self.losses(5, slate="2026-12-08")
        self.new_rule_losses(10, start=10)
        r = self.check()
        self.assertEqual(r["suspended_scopes"], ["np1:*"])
        rules = self.common.read_json(self.rules_path)
        self.assertTrue(rules["np1"]["suspended"])
        self.assertNotIn("suspended", rules["ops"]["gap_guard"])
        self.assertTrue(any("np1:*" in t for t in self.posts))

    def test_the_new_rule_is_not_counted_before_its_live_from_and_reads_as_probation(self):
        self.record.add(1, "2026-12-07", "shots", "L", rule="np1")
        r = self.check()
        self.assertEqual(r["scopes"]["np1:*"]["n"], 0)
        self.assertEqual(r["scopes"]["np1:*"]["status"], leash.PROBATION)
        self.assertEqual(r["probation_lines"], ["New rule, still on trial: first 50 bets (0 so far)."])

    def test_a_rule_switched_off_is_held_and_never_called_on_trial(self):
        with open(self.rules_path, "w") as fh:
            json.dump({"ops": {"gap_guard": {"active": True}}, "np1": {"active": False}}, fh)
        r = self.check()
        self.assertEqual((r["scopes"]["np1:*"]["held"], r["scopes"]["gap_guard:*"]["held"]), (True, False))
        self.assertEqual(r["probation_lines"], [])

    def test_a_rule_that_is_switched_on_is_not_held(self):
        r = self.check()
        self.assertFalse(r["scopes"]["np1:*"]["held"])
        self.assertEqual(len(r["probation_lines"]), 1)

    def test_the_original_scope_stays_the_headline_scope(self):
        self.losses(2, slate="2026-12-08")
        self.assertEqual(self.check()["n"], 2)

    def test_restore_clears_the_new_rules_own_flag(self):
        self.new_rule_losses(10)
        self.check()
        self.assertTrue(leash.restore("NHL", "np1:*", NOW, self.root, self.env))
        self.assertFalse(self.common.read_json(self.rules_path)["np1"]["suspended"])

    def test_label_of_a_new_rules_scope(self):
        labels = {"np1": "Pro books vs casual"}
        self.assertEqual((leash.scope_label("np1:*", labels), leash.scope_label("q24:*")), ("pro books vs casual", "Q24"))



if __name__ == "__main__":
    unittest.main()
