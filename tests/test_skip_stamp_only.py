import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import skip_stamp_only as sso  # noqa: E402

NOW = datetime(2026, 12, 11, 17, 0, tzinfo=timezone.utc)


def doc(stamp, k=1):
    return json.dumps({"updated_at": stamp.isoformat(), "tracks": {"q24": {"k": k, "generated_at": stamp.isoformat()}}})


class IsSkippable(unittest.TestCase):
    def test_stamp_only_and_fresh_is_skipped(self):
        old = NOW - timedelta(minutes=10)
        self.assertTrue(sso.is_skippable(doc(old), doc(NOW), NOW, 60))

    def test_real_change_is_kept(self):
        old = NOW - timedelta(minutes=10)
        self.assertFalse(sso.is_skippable(doc(old, 1), doc(NOW, 2), NOW, 60))

    def test_aged_out_stamp_is_kept_so_freshness_advances(self):
        old = NOW - timedelta(minutes=60)
        self.assertFalse(sso.is_skippable(doc(old), doc(NOW), NOW, 60))
        self.assertTrue(sso.is_skippable(doc(NOW - timedelta(minutes=59)), doc(NOW), NOW, 60))

    def test_unreadable_or_missing_stamp_is_kept(self):
        self.assertFalse(sso.is_skippable('{"a": 1}', '{"a": 1}', NOW, 60))
        self.assertFalse(sso.is_skippable('{"updated": "not a time"}', '{"updated": "x"}', NOW, 60))
        self.assertFalse(sso.is_skippable('{"updated": "2026-12-11"}', '{"updated": "2026-12-11"}', NOW, 60))
        self.assertFalse(sso.is_skippable("not json", "{}", NOW, 60))

    def test_future_committed_stamp_is_kept(self):
        self.assertFalse(sso.is_skippable(doc(NOW + timedelta(minutes=5)), doc(NOW), NOW, 60))

    def test_stamp_names_only_inside_values_do_not_hide_changes(self):
        a = json.dumps({"updated": NOW.isoformat(), "rows": [{"updated": "x", "n": 1}]})
        b = json.dumps({"updated": NOW.isoformat(), "rows": [{"updated": "y", "n": 2}]})
        self.assertFalse(sso.is_skippable(a, b, NOW, 60))


class InRepo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cwd = os.getcwd()
        self.addCleanup(os.chdir, self.cwd)
        os.chdir(self.tmp.name)
        for c in (["init", "-q"], ["config", "user.email", "t@t"], ["config", "user.name", "t"]):
            subprocess.run(["git"] + c, check=True)
        os.makedirs("sub")
        os.chdir("sub")                     # run from a sub folder, like sports/nhl
        self.write("lab.json", doc(NOW - timedelta(minutes=10), 1))
        self.write("other.json", doc(NOW - timedelta(minutes=10), 1))
        subprocess.run(["git", "add", "-A"], check=True)
        subprocess.run(["git", "commit", "-q", "-m", "base"], check=True)

    def write(self, name, text):
        with open(name, "w", encoding="utf-8") as f:
            f.write(text)

    def staged(self):
        return subprocess.run(["git", "diff", "--cached", "--name-only", "--relative"], capture_output=True, text=True).stdout.split()

    def test_skips_stamp_only_and_restores_the_worktree(self):
        self.write("lab.json", doc(NOW, 1))
        subprocess.run(["git", "add", "lab.json"], check=True)
        self.assertEqual(sso.skip_stamp_only(["lab.json"], 60, NOW), ["lab.json"])
        self.assertEqual(self.staged(), [])
        self.assertEqual(open("lab.json", encoding="utf-8").read(), doc(NOW - timedelta(minutes=10), 1))

    def test_keeps_real_change_and_ignores_paths_not_given(self):
        self.write("lab.json", doc(NOW, 2))
        self.write("other.json", doc(NOW, 1))
        subprocess.run(["git", "add", "-A"], check=True)
        self.assertEqual(sso.skip_stamp_only(["lab.json"], 60, NOW), [])
        self.assertEqual(sorted(self.staged()), ["lab.json", "other.json"])

    def test_new_file_is_kept(self):
        self.write("new.json", doc(NOW))
        subprocess.run(["git", "add", "new.json"], check=True)
        self.assertEqual(sso.skip_stamp_only(["new.json"], 60, NOW), [])
        self.assertEqual(self.staged(), ["new.json"])


if __name__ == "__main__":
    unittest.main()
