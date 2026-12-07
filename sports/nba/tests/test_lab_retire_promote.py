"""Tests for the kill gate's handling of auto-promoted rules (historical archive events)."""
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
# Direct unit tests (don't call run(); test helpers directly)
# ---------------------------------------------------------------------------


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
