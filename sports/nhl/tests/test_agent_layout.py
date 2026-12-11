"""Agent layout guard (small core agents, on-demand detail in .claude/agent-ref/, registered models, no BOM)."""
import importlib.util
import unittest
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "check_agent_layout.py"
_spec = importlib.util.spec_from_file_location("check_agent_layout", _p)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)


class AgentLayout(unittest.TestCase):
    def test_layout(self):
        self.assertEqual(_m.check(), [])


if __name__ == "__main__":
    unittest.main()
