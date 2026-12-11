"""TEAM.md layout guard (core file stays small; detail sections live in team/). Covers sports/nhl and sports/nba."""
import importlib.util
import unittest
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "check_team_layout.py"
_spec = importlib.util.spec_from_file_location("check_team_layout", _p)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)


class TeamLayout(unittest.TestCase):
    def test_layout(self):
        errs = [e for s in _m.SPORTS for e in _m.check(s)]
        self.assertEqual(errs, [])


if __name__ == "__main__":
    unittest.main()
