"""Tests for the kill gate's handling of auto-promoted rules (historical archive events)."""
import os
import unittest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
NHL_SCRIPTS = os.path.join(REPO, "sports", "nhl", "scripts")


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


if __name__ == "__main__":
    unittest.main()
