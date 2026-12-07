"""Tests for how lab_all.json shows a historical auto-promoted rule."""
import datetime
import json
import os
import sys
import tempfile
import unittest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import lab_retire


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
