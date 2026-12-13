import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import research_index as ri  # noqa: E402

SOURCE = "# Section\n| A1 | 2026-12-01 | first idea | OPEN |\n| A2 | 2026-12-02 | second idea | DEAD |\n"


class EditedIndex(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        research = Path(self.tmp.name) / "sports" / "nhl" / "research"
        research.mkdir(parents=True)
        (research / "HYPOTHESES.md").write_text(SOURCE, encoding="utf-8")
        real_root = ri.ROOT
        ri.ROOT = Path(self.tmp.name)
        self.addCleanup(setattr, ri, "ROOT", real_root)
        ri.cmd_build(["nhl"])
        self.index = research / "HYPOTHESES.index.tsv"

    def test_fresh_index_is_trusted(self):
        rows, note = ri.state("nhl")
        self.assertEqual(note, "")
        self.assertEqual([r["id"] for r in rows], ["A1", "A2"])

    def test_hand_edited_row_is_not_trusted(self):
        text = self.index.read_text(encoding="utf-8").replace("\t3\t3\t1\t", "\t9\t9\t1\t")
        self.assertNotEqual(text, self.index.read_text(encoding="utf-8"))
        self.index.write_text(text, encoding="utf-8")
        rows, note = ri.state("nhl")
        self.assertIn("EDITED", note)
        self.assertEqual([r["start"] for r in rows], [2, 3])

    def test_unparseable_row_is_corrupt_not_edited(self):
        self.index.write_text(self.index.read_text(encoding="utf-8") + "bad\trow\n", encoding="utf-8")
        rows, note = ri.state("nhl")
        self.assertIn("CORRUPT", note)
        self.assertNotIn("EDITED", note)
        self.assertEqual([r["id"] for r in rows], ["A1", "A2"])

    def test_check_and_build_repair_an_edited_index(self):
        self.index.write_text(self.index.read_text(encoding="utf-8").replace("first idea", "wrong"), encoding="utf-8")
        self.assertEqual(ri.cmd_check(["nhl"]), 1)
        ri.cmd_build(["nhl"])
        self.assertEqual(ri.cmd_check(["nhl"]), 0)
        self.assertEqual(ri.state("nhl")[1], "")


if __name__ == "__main__":
    unittest.main()
