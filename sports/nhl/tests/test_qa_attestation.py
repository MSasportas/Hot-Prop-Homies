"""QA gate: the verdict must be tied to the exact PR head, carry an activation id and the current qa core (scripts/check_qa_attestation.py)."""
import importlib.util
import json
import unittest
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "check_qa_attestation.py"
_spec = importlib.util.spec_from_file_location("check_qa_attestation", _p)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

HEAD, OLD, BLOB = "a" * 40, "b" * 40, "c" * 40


def body(**kw):
    a = {"agent": "qa", "activation_id": "a52cac29ea007627e", "reviewed_sha": HEAD, "verdict": "SHIP", "depth": "full", "instruction_version": BLOB}
    a.update(kw)
    return "text\n<!-- qa-attestation: " + json.dumps(a) + " -->"


class QAGate(unittest.TestCase):
    def run_(self, b, files=("index.html",)):
        return _m.verdict(HEAD, b, list(files), {BLOB})[0]

    def test_pass(self):
        self.assertTrue(self.run_(body()))

    def test_missing_attestation_fails(self):
        self.assertFalse(self.run_("no attestation here"))

    def test_stale_sha_fails(self):
        self.assertFalse(self.run_(body(reviewed_sha=OLD)))

    def test_role_simulation_without_activation_id_fails(self):
        self.assertFalse(self.run_(body(activation_id="")))
        self.assertFalse(self.run_(body(activation_id="simulated-qa")))

    def test_no_ship_and_wrong_agent_and_old_instructions_fail(self):
        self.assertFalse(self.run_(body(verdict="NO SHIP")))
        self.assertFalse(self.run_(body(agent="engineer")))
        self.assertFalse(self.run_(body(instruction_version="d" * 40)))

    def test_no_pr_bypasses_qa_even_docs_only(self):
        self.assertFalse(self.run_("", ["docs/orchestration.md"]))

    def test_light_depth_only_for_docs_only(self):
        self.assertTrue(self.run_(body(depth="light"), ["docs/a.md", "ideas/inbox.md"]))
        self.assertFalse(self.run_(body(depth="light"), ["docs/a.md", "scripts/x.py"]))
        self.assertTrue(self.run_(body(depth="full"), ["docs/a.md"]))
        self.assertFalse(self.run_(body(depth="medium")))
        self.assertFalse(self.run_(body(depth=None)))


if __name__ == "__main__":
    unittest.main()
