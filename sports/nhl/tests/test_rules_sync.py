"""Docs-vs-rules.json guard (rules.json is the executable truth; LIVE STATE boxes and TEAM.md sec 1 must follow it)."""
import importlib.util
import unittest
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "check_rules_sync.py"
_spec = importlib.util.spec_from_file_location("check_rules_sync", _p)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)


class RulesSync(unittest.TestCase):
    def test_in_sync(self):
        self.assertEqual(_m.check(), [])


if __name__ == "__main__":
    unittest.main()
