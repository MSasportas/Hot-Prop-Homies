"""CLAUDE.md size and consistency guard (root + sports/nhl + sports/nba)."""
import importlib.util
import unittest
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "check_claude_layout.py"
_spec = importlib.util.spec_from_file_location("check_claude_layout", _p)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)


class ClaudeLayout(unittest.TestCase):
    def test_layout(self):
        self.assertEqual(_m.check(), [])


if __name__ == "__main__":
    unittest.main()
