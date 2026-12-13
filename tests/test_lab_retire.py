import datetime
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import lab_retire as lr  # noqa: E402

NOW = datetime.datetime(2026, 12, 1, 5, 0, tzinfo=datetime.timezone.utc)


def track(**kw):
    return dict({"id": "T1", "title": "T", "rule": "r", "summary": "research/s.json", "stats": "T1", "need": 150}, **kw)


GATE = {"min_k": 40, "min_nights": 5, "z_min": 1.28, "fast_looks": {"from": 40, "to": 100, "step": 5},
        "slow_looks": {"from": 150, "step": 50}, "slow_z_min": 1.0, "slow_roi_min": 0.05, "max_pending": 2,
        "clv_veto_min_m": 35, "clv_veto_mean": -0.01, "retire_min_bets": 20,
        "reentry": {"min_days": 7, "z_min": 1.28, "z_min_repeat": 1.65}}
UNITS = {"r0": 0.0, "r1": -0.2, "h_rule_probation": 1.4}


def close(n, mean, sd=0.057, src="E"):
    return {"n": n, "mean": mean, "sd": sd, "src": src}


def block(w, l, units, **kw):
    return dict({"w": w, "l": l, "push": 0, "void": 0, "pending": 0, "units": units}, **kw)


def listed(results, price=-110, start=1, per_night=2):
    """A summary that lists its bets (W/L in order, one price), `per_night` bets a night from December `start`."""
    dec = 1 + 100 / -price
    bets = [{"date": "2026-12-%02d" % (start + i // per_night), "price": price, "pl": round(dec - 1, 4) if r == "W" else -1.0}
            for i, r in enumerate(results)]
    return block(results.count("W"), results.count("L"), round(sum(b["pl"] for b in bets), 4), bets=bets)


class Evaluate(unittest.TestCase):
    def verdict(self, k, units, need=150, **kw):
        ready_args = {a: kw.pop(a) for a in ("check_ready", "nights_seen", "age_days") if a in kw}
        return lr.evaluate(track(need=need, **kw.pop("track", {})), block(k // 2, k - k // 2, units, **kw), kw.pop("gate", GATE),
                           units_cfg=UNITS, **ready_args)

    def test_full_sample_retire_and_keep(self):
        self.assertEqual(self.verdict(150, -25)["reason"], lr.FAIL_FULL)
        self.assertEqual(self.verdict(150, -15)["verdict"], "keep")

    def test_the_leash_test_retires_a_losing_track_at_twenty_bets_and_never_before(self):
        self.assertEqual(lr.evaluate(track(), listed(["L"] * 19), GATE, units_cfg=UNITS)["verdict"], "skip")
        v = lr.evaluate(track(), listed(["L"] * 20), GATE, units_cfg=UNITS)
        self.assertEqual((v["verdict"], v["reason"]), ("retire", lr.FAIL_EARLY))
        self.assertGreaterEqual(v["S"], UNITS["h_rule_probation"])

    def test_a_healthy_track_is_not_retired_by_the_leash(self):
        for k, units in ((40, 2.0), (100, 0.0), (150, -5)):
            self.assertLess(self.verdict(k, units)["S"], UNITS["h_rule_probation"], (k, units))
            self.assertEqual(self.verdict(k, units)["verdict"], "keep", (k, units))

    def test_the_leash_test_is_per_bet_when_the_summary_lists_bets_so_order_matters(self):
        wins_first = listed(["W"] * 10 + ["L"] * 10)
        wins_last = listed(["L"] * 10 + ["W"] * 10)
        v_first = lr.evaluate(track(), wins_first, GATE, units_cfg=UNITS)
        v_last = lr.evaluate(track(), wins_last, GATE, units_cfg=UNITS)
        self.assertEqual((v_first["verdict"], v_first["reason"]), ("retire", lr.FAIL_EARLY))
        self.assertEqual(v_last["verdict"], "keep")
        aggregate = lr.evaluate(track(), block(10, 10, wins_first["units"]), GATE, units_cfg=UNITS)
        self.assertLess(aggregate["S"], v_first["S"])

    def test_the_aggregate_is_a_lower_bound_of_the_per_bet_value(self):
        for results in (["W", "L"] * 10, ["L"] * 8 + ["W"] * 12, ["W"] * 12 + ["L"] * 8):
            b = listed(results)
            per_bet = lr.evaluate(track(), b, GATE, units_cfg=UNITS)["S"]
            agg = lr.evaluate(track(), {k: v for k, v in b.items() if k != "bets"}, GATE, units_cfg=UNITS)["S"]
            self.assertLessEqual(agg, per_bet + 1e-3)

    def test_a_fade_track_is_retired_by_the_leash_test_like_any_other_because_its_summary_is_the_real_bet(self):
        v = lr.evaluate(track(direction="fade"), listed(["L"] * 20), GATE, units_cfg=UNITS)
        self.assertEqual((v["verdict"], v["reason"]), ("retire", lr.FAIL_EARLY))
        self.assertGreaterEqual(v["S"], UNITS["h_rule_probation"])
        healthy = lr.evaluate(track(direction="fade"), listed(["W"] * 20), GATE, units_cfg=UNITS)
        self.assertEqual((healthy["verdict"], healthy["S"] < UNITS["h_rule_probation"]), ("keep", True))

    def test_a_filter_track_is_never_retired_by_the_leash_test(self):
        v = lr.evaluate(track(filter=True), listed(["L"] * 20), GATE, units_cfg=UNITS)
        self.assertEqual((v["verdict"], v["S"]), ("keep", None))

    def test_a_clearly_positive_closing_line_holds_a_removal_too(self):
        self.assertEqual(self.verdict(150, -25, clv_close=close(60, 0.01))["verdict"], "keep")
        self.assertEqual(self.verdict(150, -25, clv_close=close(60, -0.01))["verdict"], "retire")
        self.assertEqual(self.verdict(150, -25, clv_close=close(34, 0.05))["verdict"], "retire")
        held = lr.evaluate(track(), listed(["L"] * 25, price=-110), GATE, units_cfg=UNITS)
        self.assertEqual(held["verdict"], "retire")
        held = lr.evaluate(track(), dict(listed(["L"] * 25), clv_close=close(40, 0.02)), GATE, units_cfg=UNITS)
        self.assertEqual(held["verdict"], "keep")

    def test_a_read_time_clv_never_vetoes_retirement(self):
        self.assertEqual(self.verdict(150, -25, clv=0.05, clv_flags={"mean": 0.05})["verdict"], "retire")

    def test_pending_heavy_and_void_heavy_are_skipped(self):
        self.assertEqual(self.verdict(150, -25, pending=40)["verdict"], "skip")
        self.assertEqual(self.verdict(150, -25, void=90)["reason"], "data_quality")

    def test_pass_is_ready_for_sharp(self):
        self.assertEqual(self.verdict(150, 30, nights=20)["verdict"], "ready")
        self.assertEqual(self.verdict(150, 5, nights=20)["verdict"], "keep")

    def test_inconclusive_retires_at_twice_need(self):
        self.assertEqual(self.verdict(300, 0)["reason"], lr.CAP)
        self.assertEqual(self.verdict(299, 0)["verdict"], "keep")

    def test_a_fade_track_is_judged_on_its_summarys_bet_side_units_unmirrored(self):
        for direction in ("fade", None):
            v = self.verdict(150, -25, track={"direction": direction} if direction else {})
            self.assertEqual((v["verdict"], v["final"]["units"]), ("retire", -25), direction)

    def test_clv_is_not_mirrored(self):
        self.assertEqual(self.verdict(150, 25, clv_close=close(60, 0.03), track={"direction": "fade"})["final"]["clv"], 0.03)


class Isolated(unittest.TestCase):
    def test_it_starts_under_python_dash_i_the_way_the_cycle_runs_it(self):
        import subprocess
        out = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(lr.__file__), "lab_retire.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)


class Pages(unittest.TestCase):
    def test_the_page_defines_the_redraw_its_lab_calls(self):
        with open(os.path.join(os.path.dirname(lr.__file__), "..", "index.html"), encoding="utf-8") as fh:
            html = fh.read()
        if "LAB_REDRAW(" in html:
            self.assertIn("function LAB_REDRAW()", html)


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.cfg = os.path.join(self.root, "sports", "nba", "config")
        os.makedirs(self.cfg)
        os.makedirs(os.path.join(self.root, "sports", "nba", "data", "research"))

    def tearDown(self):
        self.tmp.cleanup()

    def setup_tracks(self, tests, blocks):
        with open(os.path.join(self.cfg, "lab.json"), "w") as fh:
            json.dump({"updated": "2026-11-12", "gate": GATE, "tests": tests}, fh)
        with open(os.path.join(self.cfg, "leash.json"), "w") as fh:
            json.dump({"units": UNITS}, fh)
        with open(os.path.join(self.root, "sports", "nba", "data", "research", "s.json"), "w") as fh:
            json.dump(blocks, fh)

    def read_lab(self):
        with open(os.path.join(self.cfg, "lab.json")) as fh:
            return json.load(fh)

    def lab_ids(self):
        return [t["id"] for t in self.read_lab()["tests"]]

    def archive(self):
        with open(os.path.join(self.cfg, "lab_retired.jsonl")) as fh:
            return [json.loads(line) for line in fh]

    def run_night(self, day=0):
        return lr.run("nba", self.root, NOW + datetime.timedelta(days=day))

    def test_a_dead_track_retires_the_same_night(self):
        self.setup_tracks([track()], {"T1": block(62, 88, -25)})
        events = self.run_night(0)
        self.assertEqual([e["event"] for e in events], ["retired"])
        self.assertEqual(self.lab_ids(), [])
        line = self.archive()[0]
        self.assertEqual((line["id"], line["reason"], line["final"]["units"]), ("T1", lr.FAIL_FULL, -25))
        self.assertEqual(self.read_lab()["retired_count"], 1)

    def test_the_leash_test_retires_a_track_losing_from_the_start(self):
        self.setup_tracks([track(need=300)], {"T1": listed(["L"] * 25)})
        self.assertEqual([(e["event"], e["reason"]) for e in self.run_night(0)], [("retired", lr.FAIL_EARLY)])
        self.assertIsNotNone(self.archive()[0]["final"]["S"])

    def test_at_most_five_retire_per_run(self):
        tests = [track(id="T%d" % i, stats="T%d" % i) for i in range(8)]
        self.setup_tracks(tests, {"T%d" % i: block(62, 88, -25) for i in range(8)})
        self.assertEqual(len(self.run_night(0)), lr.MAX_RETIRE_PER_RUN)
        self.assertEqual(len(self.lab_ids()), 3)
        self.assertEqual(len(self.run_night(1)), 3)

    def test_rerun_is_idempotent(self):
        self.setup_tracks([track()], {"T1": block(62, 88, -25)})
        self.run_night(0)
        self.assertEqual(self.run_night(1), [])
        self.assertEqual(len(self.archive()), 1)

    def test_fast_checks_never_retire(self):
        self.setup_tracks([track(id="fast_checks", stats="T1", no_auto_retire=True)], {"T1": block(62, 88, -40)})
        for day in range(3):
            self.assertEqual(self.run_night(day), [])
        self.assertEqual(self.lab_ids(), ["fast_checks"])

    def test_pass_sets_status_once_and_stays_on_the_lab(self):
        self.setup_tracks([track()], {"T1": block(90, 60, 30, nights=20)})
        self.assertEqual([e["event"] for e in self.run_night(0)], ["ready"])
        self.assertEqual(self.run_night(1), [])
        lab = self.read_lab()
        self.assertEqual((lab["tests"][0]["status"], lab["tests"][0]["ready_at"]), (lr.READY, "2026-12-01"))

    def test_stalled_track_retires_as_ran_out_of_picks(self):
        self.setup_tracks([track(first_seen="2026-10-01")], {"T1": block(5, 5, 0)})
        self.run_night(0)
        self.assertEqual(self.run_night(20), [])
        self.assertEqual(self.run_night(22)[0]["reason"], lr.STALLED)

    def test_seasonal_track_never_stalls(self):
        self.setup_tracks([track(first_seen="2026-10-01", seasonal=True)], {"T1": block(5, 5, 0)})
        for day in (0, 30, 31):
            self.assertEqual(self.run_night(day), [])

    def test_unreadable_summary_does_nothing(self):
        self.setup_tracks([track(summary="research/missing.json")], {})
        for day in range(3):
            self.assertEqual(self.run_night(day), [])
        self.assertEqual(self.lab_ids(), ["T1"])

    def test_retired_stats_hides_only_retired_from_that_summary(self):
        self.setup_tracks([track()], {"T1": block(62, 88, -25)})
        self.run_night(0)
        self.assertEqual(lr.retired_stats(self.cfg, "research/s.json"), {"T1"})
        self.assertEqual(lr.retired_stats(self.cfg, "research/other.json"), set())


class SportCase(unittest.TestCase):
    """Both sports' Lab folders in a scratch repo."""
    PASS, FAIL = block(90, 60, 30, nights=20), block(75, 75, -5)
    PATCH = {"rules_patch": [{"op": "replace", "path": "/values/min_history", "value": 1}]}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def cfg(self, sport):
        return os.path.join(self.root, "sports", sport, "config")

    def setup_sport(self, sport, tests, blocks, rules=None):
        os.makedirs(self.cfg(sport), exist_ok=True)
        os.makedirs(os.path.join(self.root, "sports", sport, "data", "research"), exist_ok=True)
        lr.write_json(os.path.join(self.cfg(sport), "lab.json"), {"updated": "2026-11-12", "gate": GATE, "tests": tests})
        lr.write_json(os.path.join(self.cfg(sport), "leash.json"), {"units": UNITS})
        lr.write_json(os.path.join(self.root, "sports", sport, "data", "research", "s.json"), blocks)
        if rules is not None:
            lr.write_json(os.path.join(self.cfg(sport), "rules.json"), rules)

    def lab(self, sport):
        return lr.read_json(os.path.join(self.cfg(sport), "lab.json"))["tests"]

    def pending(self, sport):
        return lr.read_json(os.path.join(self.cfg(sport), lr.PENDING_FILE))

    def night(self, sport, day, stale=None):
        return lr.run(sport, self.root, NOW + datetime.timedelta(days=day), stale=stale)


class NeverPromotes(SportCase):
    """The Lab only flags: a passing track waits for the Sharp, in both sports, and only while it still passes."""

    def test_a_passing_track_never_applies_its_rules_patch_or_leaves_the_lab(self):
        rules = {"values": {"min_history": 10}}
        for sport in ("nba", "nhl"):
            self.setup_sport(sport, [track(promote=self.PATCH)], {"T1": self.PASS}, rules)
            for day in (0, 1, 8, 15, 40):
                self.night(sport, day)
            with self.subTest(sport=sport):
                self.assertEqual(lr.read_json(os.path.join(self.cfg(sport), "rules.json")), rules)
                self.assertEqual([(t["id"], t["status"]) for t in self.lab(sport)], [("T1", lr.READY)])
                self.assertEqual([e["event"] for e in lr.archive_events(os.path.join(self.cfg(sport), "lab_retired.jsonl"))], ["ready"])

    def test_a_passing_track_gets_one_pending_entry_in_both_sports(self):
        for sport in ("nba", "nhl"):
            self.setup_sport(sport, [track(promote=self.PATCH)], {"T1": self.PASS})
            for day in (0, 1, 2):
                self.night(sport, day)
            with self.subTest(sport=sport):
                self.assertEqual([(e["id"], e["has_rules_patch"]) for e in self.pending(sport)], [("T1", True)])
                self.assertIn("Sharp", self.pending(sport)[0]["next"])

    def test_ready_is_not_sticky(self):
        for sport in ("nba", "nhl"):
            self.setup_sport(sport, [track()], {"T1": self.PASS})
            self.night(sport, 0)
            self.setup_sport(sport, self.lab(sport), {"T1": self.FAIL})
            events = self.night(sport, 1)
            with self.subTest(sport=sport):
                self.assertEqual(events, [])
                self.assertNotIn("status", self.lab(sport)[0])
                self.assertNotIn("ready_at", self.lab(sport)[0])
                self.assertEqual(self.pending(sport), [])

    def test_a_track_that_never_passed_but_carries_a_stale_ready_flag_is_cleared(self):
        self.setup_sport("nhl", [track(status=lr.READY, ready_at="2026-11-30", need=300)], {"T1": block(70, 76, 14.4)})
        self.night("nhl", 0)
        self.assertNotIn("status", self.lab("nhl")[0])

    def test_the_ping_says_ready_for_sharp_review(self):
        self.setup_sport("nba", [track()], {"T1": self.PASS})
        with mock.patch.dict(os.environ, {"DISCORD_WEBHOOK_URL": "https://example.invalid/hook"}), \
                mock.patch.object(lr, "_discord_ping") as ping:
            self.night("nba", 0)
        message = ping.call_args[0][1]
        self.assertIn("ready for Sharp review", message)
        self.assertNotIn("now live", message)

    def failing_summary(self, hours_old, max_age_hours=24):
        stamp = (NOW - datetime.timedelta(hours=hours_old)).isoformat()
        self.setup_sport("nhl", [track(status=lr.READY, ready_at="2026-11-30")], {"T1": block(75, 75, -5), "updated_at": stamp})
        if max_age_hours:
            lr.write_json(os.path.join(self.cfg("nhl"), "lab.json"), {"summary_max_age_hours": max_age_hours, "gate": GATE, "tests": self.lab("nhl")})

    def test_a_summary_stamped_over_a_day_ago_is_not_judged(self):
        self.failing_summary(hours_old=30)
        stale = []
        for day in (0, 1, 2):
            self.night("nhl", day, stale=stale)
        self.assertEqual(stale, ["T1"] * 3)
        self.assertEqual(self.lab("nhl")[0]["status"], lr.READY)
        self.assertEqual(lr.archive_events(os.path.join(self.cfg("nhl"), "lab_retired.jsonl")), [])

    def test_a_fresh_summary_is_judged(self):
        self.failing_summary(hours_old=6)
        stale = []
        self.night("nhl", 0, stale=stale)
        self.assertEqual(stale, [])
        self.assertNotIn("status", self.lab("nhl")[0])

    def test_a_summary_with_no_stamp_is_stale_when_a_limit_is_set(self):
        self.failing_summary(hours_old=1)
        path = os.path.join(self.root, "sports", "nhl", "data", "research", "s.json")
        doc = lr.read_json(path)
        del doc["updated_at"]
        lr.write_json(path, doc)
        stale = []
        self.night("nhl", 0, stale=stale)
        self.assertEqual(stale, ["T1"])

    def test_without_a_limit_in_lab_json_no_summary_is_stale(self):
        self.failing_summary(hours_old=300, max_age_hours=None)
        stale = []
        self.night("nhl", 0, stale=stale)
        self.assertEqual(stale, [])

    def test_main_exits_nonzero_when_a_summary_is_stale(self):
        self.failing_summary(hours_old=300)
        real_run = lr.run
        with mock.patch.object(lr, "run", lambda sport, **kw: real_run(sport, self.root, NOW, **kw)), \
                mock.patch("sys.stderr"):
            self.assertEqual(lr.main(["--sport", "nhl"]), 1)


class FastGate(unittest.TestCase):
    """Joint proposal P1: one units test (z >= 1.28), slow lane from 150, nights, the NHL night check, CLV veto only."""

    def gate(self, k=40, units=9.0, var0=None, nights=10, gate=GATE, f_extra=None, **kw):
        w = k // 2 + (1 if units > 0 else 0)
        b = block(w, k - w, units, var0=var0 if var0 is not None else float(k), nights=nights, **(f_extra or {}))
        f = lr.final_stats(track(**kw), b)
        return lr.fast_gate(track(**kw), f, gate, kw.pop("age_days", None))

    def test_fast_lane_needs_z_of_one_point_two_eight(self):
        self.assertTrue(self.gate(units=9.0)["pass"])              # z = 9 / sqrt(40) = 1.42
        low = self.gate(units=8.0)                                   # z = 1.265
        self.assertEqual((low["pass"], low["reasons"]), (False, ["units"]))

    def test_golden_z(self):
        g = self.gate(k=100, units=13.0, var0=100.0)
        self.assertAlmostEqual(g["z_roi"], 1.3)
        self.assertEqual((g["pass"], g["lane"]), (True, "fast"))

    def test_under_forty_bets_or_too_few_nights_fail(self):
        self.assertIn("min_k", self.gate(k=39)["reasons"])
        self.assertIn("min_nights", self.gate(nights=4)["reasons"])
        self.assertNotIn("min_nights", self.gate(nights=5)["reasons"])

    def test_slow_lane_opens_at_150_with_z_one_and_roi_five_percent(self):
        slow = self.gate(k=150, units=13.0, var0=150.0)             # z 1.06, roi 8.7%
        self.assertEqual((slow["pass"], slow["lane"]), (True, "slow"))
        self.assertFalse(self.gate(k=120, units=11.0, var0=120.0)["pass"])      # z 1.0 but before the slow lane
        self.assertFalse(self.gate(k=600, units=25.0, var0=600.0)["pass"])      # z 1.02 but roi 4.2%
        self.assertFalse(self.gate(k=150, units=6.0, var0=150.0)["pass"])

    def test_closing_line_only_vetoes(self):
        self.assertTrue(self.gate()["pass"])                         # no closes at all: never blocks
        self.assertTrue(self.gate(f_extra={"clv_close": close(300, 0.05)})["pass"])
        veto = self.gate(f_extra={"clv_close": close(35, -0.01)})
        self.assertEqual((veto["pass"], veto["reasons"]), (False, ["clv_veto"]))
        self.assertTrue(self.gate(f_extra={"clv_close": close(34, -0.05)})["pass"])
        self.assertTrue(self.gate(f_extra={"clv_close": close(35, -0.009)})["pass"])

    def test_the_night_check_applies_only_where_the_gate_sets_it(self):
        nhl = dict(GATE, min_nights=7, night_z_min=1.0)
        one_big_night = [{"date": "2026-12-01", "price": -110, "pl": 30.0}] + [{"date": "2026-12-%02d" % (d + 2), "price": -110, "pl": -0.5} for d in range(8)]
        spread = [{"date": "2026-12-%02d" % (d + 1), "price": -110, "pl": 1.2 if d % 3 else -0.4} for d in range(9)]
        for bets, ok in ((one_big_night, False), (spread, True)):
            units = sum(b["pl"] for b in bets)
            k = len(bets)
            f = lr.final_stats(track(), block(k // 2, k - k // 2, units, var0=4.0, bets=bets))
            g = lr.fast_gate(track(), f, dict(nhl, min_k=1), 99)
            self.assertEqual("night_z" in g["reasons"], not ok, (g, bets))
        self.assertNotIn("night_z", lr.fast_gate(track(), lr.final_stats(track(), block(1, 1, 0, nights=9)), GATE)["reasons"])

    def test_the_night_check_reads_bets_that_list_only_date_and_units(self):
        nhl = dict(GATE, min_nights=7, night_z_min=1.0, min_k=1)
        bets = [{"date": "2026-12-%02d" % (d + 1), "pl": 1.0 if d % 3 else -0.5} for d in range(9)]
        f = lr.final_stats(track(), block(6, 3, 5.5, var0=4.0, bets=bets))
        self.assertEqual(len(f["night_units"]), 9)
        self.assertIsNotNone(lr.fast_gate(track(), f, nhl)["z_night"])

    def test_a_night_check_with_no_listed_bets_cannot_pass(self):
        nhl = dict(GATE, min_nights=7, night_z_min=1.0)
        g = self.gate(gate=nhl, nights=10)
        self.assertIn("night_z", g["reasons"])

    def test_a_filter_is_judged_on_what_the_skipped_bets_did_not_win(self):
        losing = self.gate(units=-9.0, filter=True)
        self.assertEqual((losing["pass"], losing["kind"]), (True, "filter"))
        self.assertFalse(self.gate(units=9.0, filter=True)["pass"])

    def test_a_retest_waits_seven_days_and_needs_a_higher_z_after_a_second_pull(self):
        first = {"scope": "s", "from": "2026-12-01", "pulls": 1}
        second = dict(first, pulls=2)
        def at(age, pulls, units):
            t = track(reentry=pulls)
            f = lr.final_stats(t, block(21, 19, units, var0=40.0, nights=10))
            return lr.fast_gate(t, f, GATE, age)
        self.assertEqual(at(6, first, 9.0)["reasons"], ["reentry_wait"])
        self.assertTrue(at(7, first, 9.0)["pass"])                  # z = 9 / sqrt(40) = 1.42
        self.assertIn("units", at(7, second, 9.0)["reasons"])       # a second pull needs 1.65
        self.assertTrue(at(7, second, 11.0)["pass"])

    def test_a_retest_has_no_slow_lane(self):
        t = track(reentry={"scope": "s", "from": "2026-12-01", "pulls": 1})
        f = lr.final_stats(t, block(80, 70, 13.0, var0=150.0, nights=20))
        self.assertIn("units", lr.fast_gate(t, f, GATE, 30)["reasons"])

    def test_look_schedule(self):
        looks = [lr.pc_stats.last_look(k, GATE) for k in (39, 40, 44, 45, 99, 100, 149, 150, 199, 200, 260)]
        self.assertEqual(looks, [None, 40, 40, 45, 95, 100, 100, 150, 150, 200, 250])

    def test_the_default_variance_is_not_used_when_a_summary_has_winners(self):
        nhl_like = block(45, 55, 6.3)                                # winners average 1.36 per bet, not the -110 value 0.91
        var0, src = lr.block_var0(nhl_like, 100)
        self.assertAlmostEqual(var0, 100 * (6.3 + 55) / 45)
        self.assertEqual(src, "approx")
        self.assertLess(lr.final_stats(track(), nhl_like)["z_roi"], 6.3 / (100 * lr.DEFAULT_VAR0_PER_BET) ** 0.5 * 0.95)
        self.assertEqual(lr.block_var0(block(0, 5, -5), 5), (5 * lr.DEFAULT_VAR0_PER_BET, "approx"))
        self.assertEqual(lr.block_var0(block(45, 55, 6.3, var0=120.0), 100), (120.0, "exact"))

    def test_the_variance_is_exact_when_every_graded_bet_is_listed(self):
        b = listed(["W", "L", "W", "L"])
        var0, src = lr.block_var0(b, 4)
        self.assertAlmostEqual(var0, 4 * (100 / 110))
        self.assertEqual(src, "exact")


class RunGate(SportCase):
    """The nightly run: looks hold the last answer, nights come from the run history, at most two wait for the Sharp."""

    def test_an_unready_track_is_only_rejudged_at_a_new_look(self):
        weak = block(36, 34, 3.0, nights=20)                          # k = 70: the 70 look fails (units too low)
        self.setup_sport("nba", [track()], {"T1": weak})
        self.night("nba", 0)
        self.setup_sport("nba", self.lab("nba"), {"T1": block(60, 12, 40, nights=20)})   # k = 72: still the 70 look
        self.assertEqual(self.night("nba", 1), [])
        self.assertNotIn("status", self.lab("nba")[0])
        self.setup_sport("nba", self.lab("nba"), {"T1": block(63, 12, 44, nights=20)})   # k = 75: new look
        self.assertEqual([e["event"] for e in self.night("nba", 2)], ["ready"])

    def test_a_track_held_back_only_by_the_calendar_is_rejudged_every_night(self):
        self.setup_sport("nba", [track()], {"T1": block(90, 60, 30, nights=3)})              # k = 150, z fine, 3 of 5 nights
        self.assertEqual(self.night("nba", 0), [])
        self.setup_sport("nba", self.lab("nba"), {"T1": block(90, 60, 30, nights=5)})        # same k, same look
        self.assertEqual([e["event"] for e in self.night("nba", 1)], ["ready"])

    def test_a_track_held_back_by_its_units_waits_for_the_next_look(self):
        self.setup_sport("nba", [track()], {"T1": block(75, 75, 2.0, nights=20)})
        self.night("nba", 0)
        self.setup_sport("nba", self.lab("nba"), {"T1": block(90, 60, 30, nights=20)})       # same k: the look has not moved
        self.assertEqual(self.night("nba", 1), [])

    def test_ready_is_rejudged_every_night_and_clears_the_next_night(self):
        self.setup_sport("nba", [track()], {"T1": self.PASS})
        self.assertEqual([e["event"] for e in self.night("nba", 0)], ["ready"])
        self.setup_sport("nba", self.lab("nba"), {"T1": block(75, 75, 2.0, nights=20)})
        self.night("nba", 1)
        self.assertNotIn("status", self.lab("nba")[0])
        self.assertEqual(self.pending("nba"), [])

    def test_nights_are_counted_from_the_nightly_runs_when_the_summary_has_none(self):
        self.setup_sport("nba", [track()], {"T1": block(40, 30, 25)})
        for day in range(5):
            self.setup_sport("nba", self.lab("nba"), {"T1": block(40 + day, 30, 25 + day)})
            self.night("nba", day)
        self.assertNotIn("status", self.lab("nba")[0])
        self.setup_sport("nba", self.lab("nba"), {"T1": block(46, 30, 31)})
        self.night("nba", 5)
        self.assertEqual(self.lab("nba")[0]["status"], lr.READY)

    def test_the_pending_entry_carries_the_exploratory_tag_and_numbers(self):
        self.setup_sport("nhl", [track()], {"T1": self.PASS})
        self.night("nhl", 0)
        e = self.pending("nhl")[0]
        self.assertEqual((e["note"], e["kind"], e["lane"]), (lr.NOTE_EXPLORATORY, "rule", "fast"))
        self.assertEqual((e["k"], e["nights"]), (150, 20))
        for key in ("units", "roi", "z_roi", "z_night", "clv_m"):
            self.assertIn(key, e)

    def test_a_ready_track_with_an_unreadable_summary_keeps_its_pending_entry(self):
        self.setup_sport("nba", [track()], {"T1": self.PASS})
        self.night("nba", 0)
        self.setup_sport("nba", self.lab("nba"), {})
        self.night("nba", 1)
        self.assertEqual([e["id"] for e in self.pending("nba")], ["T1"])

    def three_passing(self):
        tests = [track(id="T%d" % i, stats="T%d" % i) for i in range(3)]
        blocks = {"T0": block(90, 60, 25, nights=20), "T1": block(90, 60, 35, nights=20), "T2": block(90, 60, 30, nights=20)}
        self.setup_sport("nba", tests, blocks)

    def test_at_most_two_wait_for_the_sharp_the_highest_z_first(self):
        self.three_passing()
        self.night("nba", 0)
        self.assertEqual([e["id"] for e in self.pending("nba")], ["T1", "T2"])
        self.assertEqual([t["id"] for t in self.lab("nba") if t.get("status") == lr.READY], ["T1", "T2"])

    def test_a_ready_track_that_is_outranked_loses_its_flag(self):
        self.three_passing()
        self.night("nba", 0)
        blocks = {"T0": block(120, 80, 60, nights=20), "T1": block(90, 60, 35, nights=20), "T2": block(90, 60, 30, nights=20)}   # T0 reaches the 200 look
        self.setup_sport("nba", self.lab("nba"), blocks)
        self.night("nba", 1)
        self.assertEqual([e["id"] for e in self.pending("nba")], ["T0", "T1"])
        self.assertNotIn("status", [t for t in self.lab("nba") if t["id"] == "T2"][0])

    def test_the_card_gets_the_records_roi_range_written_to_lab_json(self):
        results = ["W", "L", "W"] * 20
        self.setup_sport("nba", [track(), track(id="T2", stats="T2", direction="fade"), track(id="T3", stats="T3", filter=True)],
                         {"T1": listed(results), "T2": listed(results), "T3": listed(results)})
        self.night("nba", 0)
        t1, t2, t3 = self.lab("nba")
        bets = [(b["pl"], b["date"], b["pl"] > 0) for b in listed(results)["bets"]]
        self.assertEqual(t1["ci"], lr.pc_stats.roi_interval(bets, lr.LAB_BEATING_MIN_N))
        self.assertEqual(t2["ci"], t1["ci"])                 # a fade's summary already tallies the real opposite-side bet: never flipped
        flipped = [(-u, night, -u > 0) for u, night, _ in bets]
        self.assertEqual(t3["ci"], lr.pc_stats.roi_interval(flipped, lr.LAB_BEATING_MIN_N))     # a filter's bets are the ones it skips: flipped
        self.assertTrue(t1["ci"]["shown"])

    def test_the_range_reads_the_per_night_bets_the_nba_scorers_write(self):
        nights = [{"date": "2026-12-%02d" % (1 + i // 2), "bets": [{"result": "W" if i % 3 else "L", "units": 0.9 if i % 3 else -1.0}]} for i in range(40)]
        self.setup_sport("nba", [track()], {"T1": block(27, 13, 11.0)})
        with open(os.path.join(self.root, "sports", "nba", "data", "research", "s.json"), "w") as fh:
            json.dump({"T1": block(27, 13, 11.0), "tests": {"T1": {"nights": nights}}}, fh)
        self.night("nba", 0)
        self.assertEqual(self.lab("nba")[0]["ci"]["n"], 40)

    def test_a_summary_without_a_bet_list_gets_no_range(self):
        self.setup_sport("nba", [track()], {"T1": block(40, 30, 5)})
        self.night("nba", 0)
        self.assertNotIn("ci", self.lab("nba")[0])

    def test_a_filter_track_goes_to_the_sharp_as_a_filter(self):
        self.setup_sport("nba", [track(filter=True)], {"T1": block(60, 90, -30, nights=20)})
        self.night("nba", 0)
        self.assertEqual([(e["id"], e["kind"]) for e in self.pending("nba")], [("T1", "filter")])
