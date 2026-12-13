"""NHL and NBA keep their own copy of three scripts (each sport's tests and timer run them in place, and guard_record.py
is the Record's last line of defence), so the copies must not drift. Only the sport's name may differ."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SHARED = ("guard_record.py", "fail_status.py", "notify_live.py")


def _text(sport, name):
    with open(os.path.join(ROOT, "sports", sport, "scripts", name), encoding="utf-8", newline="") as f:
        return f.read().replace("nhl", "SPORT").replace("nba", "SPORT")


class SharedScriptsStayIdentical(unittest.TestCase):
    def test_copies_match(self):
        for name in SHARED:
            with self.subTest(script=name):
                self.assertEqual(_text("nhl", name), _text("nba", name),
                                 "%s differs between sports: change both copies the same way" % name)


if __name__ == "__main__":
    unittest.main()
