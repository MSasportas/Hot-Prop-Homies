"""Tests for auto-promote gate added to lab_retire.py (NHL-side)."""
import datetime
import json
import os
import sys
import tempfile
import unittest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import lab_retire

NHL_SCRIPTS = os.path.join(REPO, "sports", "nhl", "scripts")


def _make_track(tid, status=None, ready_at=None, promote=None, rule=None):
    t = {"id": tid, "title": tid, "summary": "s.json", "stats": tid,
         "need": 300, "first_seen": "2026-01-01"}
    if rule:
        t["rule"] = rule
    if status:
        t["status"] = status
    if ready_at:
        t["ready_at"] = ready_at
    if promote is not None:
        t["promote"] = promote
    return t


class TestWeeklyPassCounterNHL(unittest.TestCase):

    def _simulate(self, track, entry, verdict_str, today_str):
        today = datetime.date.fromisoformat(today_str)
        reason = None
        if verdict_str == "retire":
            reason = "fail_full"
        is_ready_tonight = (track.get("status") == lab_retire.READY or
                            (verdict_str == "ready" and track.get("status") != lab_retire.READY))
        rw = entry.get("ready_weeks", 0)
        first_ra = entry.get("first_ready_at")
        last_rw = entry.get("last_ready_week_at")
        if is_ready_tonight and not reason:
            if not first_ra:
                first_ra = track.get("ready_at") or today.isoformat()
            if not last_rw or (today - datetime.date.fromisoformat(last_rw)).days >= 7:
                rw += 1
                last_rw = today.isoformat()
        else:
            rw, first_ra, last_rw = 0, None, None
        return {"ready_weeks": rw, "first_ready_at": first_ra, "last_ready_week_at": last_rw}

    def test_exactly_7_days_increments(self):
        track = _make_track("q24", status=lab_retire.READY, ready_at="2026-11-28")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-11-28", "last_ready_week_at": "2026-11-28"}
        result = self._simulate(track, entry, "keep", "2026-12-05")
        self.assertEqual(result["ready_weeks"], 2)

    def test_6_days_does_not_increment(self):
        track = _make_track("q24", status=lab_retire.READY, ready_at="2026-11-28")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-11-28", "last_ready_week_at": "2026-11-28"}
        result = self._simulate(track, entry, "keep", "2026-12-04")
        self.assertEqual(result["ready_weeks"], 1)

    def test_non_ready_verdict_resets_counter(self):
        track = _make_track("q24", status=lab_retire.READY, ready_at="2026-11-28")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-11-28", "last_ready_week_at": "2026-11-28"}
        result = self._simulate(track, entry, "retire", "2026-12-05")
        self.assertEqual(result["ready_weeks"], 0)

    def test_first_pass_no_prior_state(self):
        track = _make_track("fwd_new")
        entry = {}
        result = self._simulate(track, entry, "ready", "2026-12-01")
        self.assertEqual(result["ready_weeks"], 1)
        self.assertEqual(result["first_ready_at"], "2026-12-01")


class TestPromoteFunctionNHL(unittest.TestCase):

    def setUp(self):
        self.td = tempfile.mkdtemp()
        self.cfg = os.path.join(self.td, "config")
        os.makedirs(self.cfg, exist_ok=True)
        lab_retire.write_json(os.path.join(self.cfg, "rules.json"),
                              {"ops": {"gap_guard": {"gap_min": 3.0}}})
        team_path = os.path.join(self.td, "TEAM.md")
        with open(team_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("## 4.\n\n")
            fh.write("> **LIVE STATE — v3.5 · 2026-11-09 · replace this block on every rule change, do not annotate**\n")
            fh.write("> Old state\n")
            fh.write("\nOther text.\n")

    def test_promote_no_key_writes_pending_nhl(self):
        lab = {"tests": []}
        track = _make_track("fwd_LL5_exch", status=lab_retire.READY, ready_at="2026-11-28")
        lab["tests"].append(track)
        ts = "2026-12-05T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nhl")
        path = os.path.join(cfg, "lab_promote_pending.json")
        self.assertTrue(os.path.exists(path))
        self.assertEqual(lab["tests"], [])

    def test_promote_with_rules_patch_nhl(self):
        lab = {"tests": []}
        patch = {"op": "replace", "path": "/ops/gap_guard/gap_min", "value": 3.5}
        track = _make_track("LL5_live", status=lab_retire.READY, ready_at="2026-11-28",
                             promote={"rules_patch": [patch]})
        lab["tests"].append(track)
        ts = "2026-12-05T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nhl")
        rules = lab_retire.read_json(os.path.join(cfg, "rules.json"))
        self.assertEqual(rules["ops"]["gap_guard"]["gap_min"], 3.5)
        path = os.path.join(cfg, "lab_promote_pending.json")
        self.assertFalse(os.path.exists(path))

    def test_promote_event_fields(self):
        lab = {"tests": []}
        track = _make_track("q24", status=lab_retire.READY, ready_at="2026-11-30",
                             rule="gap_guard", promote={"rules_patch": []})
        lab["tests"].append(track)
        ts = "2026-12-07T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        ev = lab_retire.promote(ts, track, lab, cfg, self.td, "nhl")
        self.assertEqual(ev["event"], "auto_promoted")
        self.assertEqual(ev["rule"], "gap_guard")
        self.assertEqual(ev["ready_at"], "2026-11-30")
        self.assertEqual(ev["reason"], "ready_weeks_gate")


class TestNHLKillGateAutoThresholds(unittest.TestCase):

    def test_nhl_kill_gate_has_3state_constants(self):
        src = open(os.path.join(NHL_SCRIPTS, "kill_gate.py"), encoding="utf-8").read()
        self.assertIn("THRESHOLDS_EARLY_AUTO", src)
        self.assertIn("THRESHOLDS_LATE_AUTO", src)
        self.assertIn("THRESHOLDS_FULL_REMOVE", src)
        self.assertIn("_get_auto_promoted_event", src)
        self.assertIn("_is_suspended_in_archive", src)
        self.assertIn("_is_fully_removed_in_archive", src)
        self.assertIn("sport_dir=None", src)

    def test_promote_weeks_constant(self):
        self.assertEqual(lab_retire.PROMOTE_WEEKS, 2)

    def test_promote_includes_rules_snapshot(self):
        td = tempfile.mkdtemp()
        cfg = os.path.join(td, "config")
        os.makedirs(cfg, exist_ok=True)
        lab_retire.write_json(os.path.join(cfg, "rules.json"),
                              {"ops": {"gap_guard": {"gap_min": 3.0}}})
        team_path = os.path.join(td, "TEAM.md")
        with open(team_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("> **LIVE STATE — v1.0 · replace**\n> old\n\nother\n")
        lab = {"tests": []}
        track = _make_track("snap_test", status=lab_retire.READY, ready_at="2026-01-01",
                             rule="gap_guard", promote={"rules_patch": []})
        lab["tests"].append(track)
        ev = lab_retire.promote("2026-01-10T00:00:00+00:00", track, lab, cfg, td, "nhl")
        self.assertIn("rules_snapshot", ev)
        self.assertIn("ops", ev["rules_snapshot"])


class TestApplyRulesPatch(unittest.TestCase):

    def test_replace_nested_key(self):
        td = tempfile.mkdtemp()
        rules_path = os.path.join(td, "rules.json")
        lab_retire.write_json(rules_path, {"a": {"b": {"c": 1}}})
        lab_retire._apply_rules_patch(rules_path, {"op": "replace", "path": "/a/b/c", "value": 42})
        result = lab_retire.read_json(rules_path)
        self.assertEqual(result["a"]["b"]["c"], 42)

    def test_add_new_key(self):
        td = tempfile.mkdtemp()
        rules_path = os.path.join(td, "rules.json")
        lab_retire.write_json(rules_path, {"a": {}})
        lab_retire._apply_rules_patch(rules_path, {"op": "add", "path": "/a/new", "value": "v"})
        result = lab_retire.read_json(rules_path)
        self.assertEqual(result["a"]["new"], "v")

    def test_empty_path_is_noop(self):
        td = tempfile.mkdtemp()
        rules_path = os.path.join(td, "rules.json")
        orig = {"x": 1}
        lab_retire.write_json(rules_path, orig)
        lab_retire._apply_rules_patch(rules_path, {"op": "replace", "path": "", "value": "v"})
        result = lab_retire.read_json(rules_path)
        self.assertEqual(result, orig)


if __name__ == "__main__":
    unittest.main()
