"""lab_export.py: the Lab tab's totals file. ll.json carries each variant's bets as a list, the other scorers as a count."""
import importlib.util
import json
import os
import tempfile
import unittest

EXPORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research", "code", "fwd", "lab_export.py")


def load_export():
    spec = importlib.util.spec_from_file_location("lab_export", EXPORT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LabExport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fwd = os.path.join(self.tmp.name, "research", "fwd")
        os.makedirs(self.fwd)
        os.makedirs(os.path.join(self.tmp.name, "config"))
        self.cwd = os.getcwd()
        os.chdir(self.tmp.name)

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def write(self, name, doc):
        with open(os.path.join(self.fwd, name), "w") as fh:
            json.dump(doc, fh)

    def export(self):
        load_export().main()
        with open(os.path.join(self.fwd, "lab.json")) as fh:
            return json.load(fh)

    def test_list_valued_bets_are_counted(self):
        bets = [{"date": "2026-11-09", "pl": 1.0}] * 12
        self.write("ll.json", {"LL3b loose": {"bets": bets, "graded": 10, "w": 6, "units": 2.5, "mean_clv": 0.03}})
        doc = self.export()
        self.assertEqual(doc["LL3b loose"], {"w": 6, "l": 4, "push": 0, "void": 0, "units": 2.5, "pending": 2, "clv": 0.03, "nights": 1})

    def test_count_valued_bets_still_work(self):
        self.write("mm.json", {"MM4 total": {"bets": 20, "graded": 15, "w": 9, "units": -1.0, "mean_clv": None}})
        self.assertEqual(self.export()["MM4 total"]["pending"], 5)

    def test_every_export_stamps_updated_at_so_a_fresh_file_is_never_mistaken_for_stale(self):
        self.write("mm.json", {"MM4 total": {"bets": 20, "graded": 15, "w": 9, "units": -1.0}})
        first = self.export()["updated_at"]
        with open(os.path.join(self.fwd, "lab.json")) as fh:
            old = json.load(fh)
        old["updated_at"] = "2020-01-01T00:00:00+00:00"
        self.write("lab.json", old)
        self.assertNotEqual(self.export()["updated_at"], "2020-01-01T00:00:00+00:00")
        self.assertTrue(first)


if __name__ == "__main__":
    unittest.main()
