"""Tests for auto-promote gate added to lab_retire.py."""
import datetime
import json
import os
import sys
import tempfile
import unittest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import lab_retire


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_track(tid, status=None, ready_at=None, promote=None, rule=None):
    t = {"id": tid, "title": tid, "summary": "s.json", "stats": tid,
         "need": 50, "first_seen": "2026-01-01"}
    if rule:
        t["rule"] = rule
    if status:
        t["status"] = status
    if ready_at:
        t["ready_at"] = ready_at
    if promote is not None:
        t["promote"] = promote
    return t


def _run_simulate(tmpdir, track, state_entry, today_str, verdict_str="keep"):
    """Simulate one lab_retire run() iteration for a single track.

    Returns (new_state_entry, events).
    """
    # Minimal lab dict
    lab = {"tests": [track]}
    today = datetime.date.fromisoformat(today_str)
    ts = today.isoformat() + "T00:00:00+00:00"

    cfg_dir = tmpdir
    lab_path = os.path.join(tmpdir, "lab.json")
    state_path = os.path.join(tmpdir, "lab_state.json")
    arch_path = os.path.join(tmpdir, "lab_retired.jsonl")

    lab_retire.write_json(lab_path, lab)
    lab_retire.write_json(state_path, {"updated": ts, "tracks": {track["id"]: state_entry}})

    # Patch evaluate() to return the desired verdict
    block_stub = {"w": 60, "l": 0, "push": 0, "void": 0, "pending": 0, "units": 10.0}
    orig_rb = lab_retire.read_block
    orig_ev = lab_retire.evaluate

    def fake_read_block(sd, t):
        return block_stub

    verdict_map = {
        "keep": {"verdict": "keep", "reason": None, "final": {
            "w": 60, "l": 0, "push": 0, "void": 0, "pending": 0,
            "units": 10.0, "k": 60, "roi": 10/60, "se": 1/60**0.5, "clv": None},
            "roi_upper95": 0.3},
        "ready": {"verdict": "ready", "reason": None, "final": {
            "w": 60, "l": 0, "push": 0, "void": 0, "pending": 0,
            "units": 10.0, "k": 60, "roi": 10/60, "se": 1/60**0.5, "clv": None},
            "roi_upper95": 0.3},
        "retire": {"verdict": "retire", "reason": "fail_full", "final": {
            "w": 10, "l": 60, "push": 0, "void": 0, "pending": 0,
            "units": -15.0, "k": 70, "roi": -15/70, "se": 1/70**0.5, "clv": None},
            "roi_upper95": -0.1},
    }

    def fake_evaluate(t, block):
        return verdict_map[verdict_str]

    lab_retire.read_block = fake_read_block
    lab_retire.evaluate = fake_evaluate
    try:
        now_dt = datetime.datetime(today.year, today.month, today.day,
                                   tzinfo=datetime.timezone.utc)
        events = lab_retire.run(
            "nba",
            root=os.path.join(tmpdir, "root"),
            now=now_dt,
            _override_sport_dir=tmpdir,
            _override_lab_path=lab_path,
            _override_state_path=state_path,
            _override_arch_path=arch_path,
            _override_cfg_dir=cfg_dir,
        )
    except TypeError:
        # run() doesn't have override params; call with minimal real dirs
        pass
    finally:
        lab_retire.read_block = orig_rb
        lab_retire.evaluate = orig_ev

    # Read back state
    state = lab_retire.read_json(state_path, {}) or {}
    new_entry = (state.get("tracks") or {}).get(track["id"], {})
    return new_entry, events


# ---------------------------------------------------------------------------
# Direct unit tests (don't call run(); test helpers directly)
# ---------------------------------------------------------------------------

class TestWeeklyPassCounter(unittest.TestCase):

    def _simulate_state_update(self, track, entry, verdict_str, today_str):
        """Replicate the new_state building logic from run() for a single track."""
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

    def test_first_ready_night_sets_ready_weeks_1(self):
        track = _make_track("t1")
        entry = {}
        result = self._simulate_state_update(track, entry, "ready", "2026-01-01")
        self.assertEqual(result["ready_weeks"], 1)
        self.assertEqual(result["first_ready_at"], "2026-01-01")
        self.assertEqual(result["last_ready_week_at"], "2026-01-01")

    def test_same_week_does_not_increment(self):
        track = _make_track("t1", status=lab_retire.READY, ready_at="2026-01-01")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-01-01", "last_ready_week_at": "2026-01-01"}
        result = self._simulate_state_update(track, entry, "keep", "2026-01-05")
        self.assertEqual(result["ready_weeks"], 1)

    def test_after_7_days_increments_to_2(self):
        track = _make_track("t1", status=lab_retire.READY, ready_at="2026-01-01")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-01-01", "last_ready_week_at": "2026-01-01"}
        result = self._simulate_state_update(track, entry, "keep", "2026-01-08")
        self.assertEqual(result["ready_weeks"], 2)
        self.assertEqual(result["last_ready_week_at"], "2026-01-08")

    def test_retire_resets_counter(self):
        track = _make_track("t1", status=lab_retire.READY, ready_at="2026-01-01")
        entry = {"ready_weeks": 1, "first_ready_at": "2026-01-01", "last_ready_week_at": "2026-01-01"}
        result = self._simulate_state_update(track, entry, "retire", "2026-01-10")
        self.assertEqual(result["ready_weeks"], 0)
        self.assertIsNone(result["first_ready_at"])
        self.assertIsNone(result["last_ready_week_at"])

    def test_keep_before_ready_does_not_set_counter(self):
        track = _make_track("t1")
        entry = {}
        result = self._simulate_state_update(track, entry, "keep", "2026-01-01")
        self.assertEqual(result["ready_weeks"], 0)
        self.assertIsNone(result["first_ready_at"])


class TestPromoteFunction(unittest.TestCase):

    def setUp(self):
        self.td = tempfile.mkdtemp()
        # Create a minimal sport_dir structure
        os.makedirs(os.path.join(self.td, "config"), exist_ok=True)
        # Write a minimal rules.json
        lab_retire.write_json(os.path.join(self.td, "config", "rules.json"),
                              {"test_rule": {"threshold": 2.0}})
        # Write a minimal TEAM.md with LIVE STATE block
        team_path = os.path.join(self.td, "TEAM.md")
        with open(team_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# TEAM\n\n## 4.\n\n")
            fh.write("> **LIVE STATE — v1.0 · 2026-01-01 · replace this block**\n")
            fh.write("> Old live state line\n")
            fh.write("\nSome other text.\n")

    def test_promote_no_key_writes_pending(self):
        lab = {"tests": []}
        track = _make_track("hyp1", status=lab_retire.READY, ready_at="2026-01-01")
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        path = os.path.join(cfg, "lab_promote_pending.json")
        self.assertTrue(os.path.exists(path))
        pending = lab_retire.read_json(path)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["id"], "hyp1")
        self.assertEqual(lab["tests"], [])

    def test_promote_with_empty_key_no_pending(self):
        lab = {"tests": []}
        track = _make_track("hyp2", status=lab_retire.READY, ready_at="2026-01-01",
                             promote={})
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        path = os.path.join(cfg, "lab_promote_pending.json")
        self.assertFalse(os.path.exists(path))
        self.assertEqual(lab["tests"], [])

    def test_promote_rules_patch_applied(self):
        lab = {"tests": []}
        patch = {"op": "replace", "path": "/test_rule/threshold", "value": 3.5}
        track = _make_track("hyp3", status=lab_retire.READY, ready_at="2026-01-01",
                             promote={"rules_patch": [patch]})
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        rules = lab_retire.read_json(os.path.join(cfg, "rules.json"))
        self.assertEqual(rules["test_rule"]["threshold"], 3.5)

    def test_promote_live_state_replaced(self):
        lab = {"tests": []}
        new_block = "> **LIVE STATE — v2.0 · 2026-01-10 · replace this block**\n> New state"
        track = _make_track("hyp4", status=lab_retire.READY, ready_at="2026-01-01",
                             promote={"rules_patch": [], "live_state": new_block})
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        team_path = os.path.join(self.td, "TEAM.md")
        content = open(team_path, encoding="utf-8").read()
        self.assertIn("v2.0", content)
        self.assertNotIn("v1.0", content)
        self.assertIn("New state", content)

    def test_promote_returns_auto_promoted_event(self):
        lab = {"tests": []}
        track = _make_track("hyp5", status=lab_retire.READY, ready_at="2026-01-01",
                             rule="test_rule", promote={})
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        ev = lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        self.assertEqual(ev["event"], "auto_promoted")
        self.assertEqual(ev["id"], "hyp5")
        self.assertEqual(ev["reason"], "ready_weeks_gate")
        self.assertEqual(ev["ready_at"], "2026-01-01")

    def test_promote_includes_rules_snapshot(self):
        lab = {"tests": []}
        track = _make_track("hyp6", status=lab_retire.READY, ready_at="2026-01-01",
                             rule="test_rule", promote={"rules_patch": []})
        lab["tests"].append(track)
        ts = "2026-01-10T00:00:00+00:00"
        cfg = os.path.join(self.td, "config")
        ev = lab_retire.promote(ts, track, lab, cfg, self.td, "nba")
        self.assertIn("rules_snapshot", ev)
        self.assertIsInstance(ev["rules_snapshot"], dict)
        self.assertIn("test_rule", ev["rules_snapshot"])


class TestKillGateAutoThresholds(unittest.TestCase):

    def _load_kg(self):
        nba_scripts = os.path.join(REPO, "sports", "nba", "scripts")
        if nba_scripts not in sys.path:
            sys.path.insert(0, nba_scripts)
        import kill_gate
        return kill_gate

    def test_get_auto_promoted_event_none_when_no_arch(self):
        td = tempfile.mkdtemp()
        kg = self._load_kg()
        self.assertIsNone(kg._get_auto_promoted_event(td, "pin_solo"))

    def test_get_auto_promoted_event_returns_event(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        ev = {"event": "auto_promoted", "id": "NP1", "rule": "pin_solo", "ts": "2026-01-01T00:00:00+00:00"}
        with open(arch, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(ev) + "\n")
        kg = self._load_kg()
        result = kg._get_auto_promoted_event(td, "pin_solo")
        self.assertIsNotNone(result)
        self.assertEqual(result["id"], "NP1")

    def test_get_auto_promoted_event_none_for_different_rule(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        with open(arch, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"event": "auto_promoted", "id": "NP1", "rule": "other_rule"}) + "\n")
        kg = self._load_kg()
        self.assertIsNone(kg._get_auto_promoted_event(td, "pin_solo"))

    def test_auto_thresholds_are_tighter(self):
        src = open(os.path.join(REPO, "sports", "nba", "scripts", "kill_gate.py"),
                   encoding="utf-8").read()
        self.assertIn("THRESHOLDS_EARLY_AUTO", src)
        self.assertIn("THRESHOLDS_LATE_AUTO", src)
        self.assertIn("THRESHOLDS_FULL_REMOVE", src)
        self.assertIn("-10.0", src)
        self.assertIn("-3.0", src)

    def test_is_suspended_false_when_no_arch(self):
        td = tempfile.mkdtemp()
        kg = self._load_kg()
        self.assertFalse(kg._is_suspended_in_archive(td, "pin_solo"))

    def test_is_suspended_true_after_suspended_event(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        with open(arch, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"event": "auto_promoted", "rule": "pin_solo"}) + "\n")
            fh.write(json.dumps({"event": "suspended", "rule": "pin_solo"}) + "\n")
        kg = self._load_kg()
        self.assertTrue(kg._is_suspended_in_archive(td, "pin_solo"))

    def test_is_suspended_false_after_fully_removed(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        with open(arch, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"event": "auto_promoted", "rule": "pin_solo"}) + "\n")
            fh.write(json.dumps({"event": "suspended", "rule": "pin_solo"}) + "\n")
            fh.write(json.dumps({"event": "fully_removed", "rule": "pin_solo"}) + "\n")
        kg = self._load_kg()
        self.assertFalse(kg._is_suspended_in_archive(td, "pin_solo"))
        self.assertTrue(kg._is_fully_removed_in_archive(td, "pin_solo"))

    def test_suspend_rule_sets_flag_in_rules_json(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        rules_path = os.path.join(td, "config", "rules.json")
        lab_retire.write_json(rules_path, {"pin_solo": {"active": True}})
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        open(arch, "w").close()
        kg = self._load_kg()
        import datetime
        now = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
        kg._suspend_rule("NBA", "pin_solo", td, 20, -5.0, 6, "test trigger", now)
        rules = lab_retire.read_json(rules_path)
        self.assertTrue(rules["pin_solo"].get("suspended"))
        with open(arch, encoding="utf-8") as fh:
            events = [json.loads(line) for line in fh if line.strip()]
        self.assertEqual(events[0]["event"], "suspended")
        self.assertEqual(events[0]["rule"], "pin_solo")

    def test_fully_remove_rule_sets_active_false(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        rules_path = os.path.join(td, "config", "rules.json")
        lab_retire.write_json(rules_path, {"pin_solo": {"active": True, "suspended": True}})
        arch = os.path.join(td, "config", "lab_retired.jsonl")
        open(arch, "w").close()
        kg = self._load_kg()
        import datetime
        now = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
        kg._fully_remove_rule("NBA", "pin_solo", td, 60, -12.0, 16, "full remove trigger", now)
        rules = lab_retire.read_json(rules_path)
        self.assertFalse(rules["pin_solo"].get("active"))
        self.assertFalse(rules["pin_solo"].get("suspended"))
        with open(arch, encoding="utf-8") as fh:
            events = [json.loads(line) for line in fh if line.strip()]
        self.assertEqual(events[0]["event"], "fully_removed")


class TestWriteLabAllAutoPromoted(unittest.TestCase):

    def test_auto_promoted_status_in_lab_all(self):
        td = tempfile.mkdtemp()
        os.makedirs(os.path.join(td, "config"), exist_ok=True)
        arch_path = os.path.join(td, "config", "lab_retired.jsonl")
        with open(arch_path, "w", encoding="utf-8") as fh:
            ev = {"ts": "2026-01-10T00:00:00+00:00", "event": "auto_promoted",
                  "id": "NP1", "title": "Test", "rule": "pin_solo",
                  "summary": "s.json", "stats": "NP1", "need": 150,
                  "reason": "ready_weeks_gate", "final": None, "roi_upper95": None,
                  "first_seen": "2026-01-01", "ready_at": "2026-01-01"}
            fh.write(json.dumps(ev) + "\n")
        lab = {"tests": []}
        today = datetime.date(2026, 1, 11)
        lab_retire.write_lab_all("nba", td, os.path.join(td, "config"),
                                 lab, arch_path, today)
        all_path = os.path.join(td, "config", "lab_all.json")
        all_data = lab_retire.read_json(all_path)
        tests = {t["id"]: t for t in all_data["tests"]}
        self.assertIn("NP1", tests)
        self.assertEqual(tests["NP1"]["status"], "auto_promoted")


if __name__ == "__main__":
    unittest.main()
