"""paper.scope_paper_bets: the paper bets of a suspended leash scope, which the Lab's re-test of a pulled rule reads (scripts/reentry.py)."""
import json
import os
import shutil
import tempfile
import unittest

import helpers  # noqa: F401  (puts scripts/ on sys.path)
import paper


def flag(i, slate, market, price, **kw):
    return dict({"t": "flag", "id": "%s:%d" % (slate, i), "slate": slate, "market": market, "price": price}, **kw)


def grade(i, slate, units):
    return {"t": "grade", "id": "%s:%d" % (slate, i), "result": "W" if units > 0 else "L", "units": units}


class ScopePaperBets(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.old = os.environ.get("PC_DATA_DIR")
        os.environ["PC_DATA_DIR"] = self.tmp

    def tearDown(self):
        if self.old is None:
            del os.environ["PC_DATA_DIR"]
        else:
            os.environ["PC_DATA_DIR"] = self.old
        shutil.rmtree(self.tmp)

    def write(self, folder, events):
        path = os.path.join(self.tmp, *folder)
        os.makedirs(path)
        with open(os.path.join(path, "events.jsonl"), "w") as fh:
            fh.write("".join(json.dumps(e) + "\n" for e in events))

    def test_only_flags_since_the_pull_that_were_not_pulled_in_the_scopes_markets(self):
        self.write(("paper",), [
            flag(1, "2026-12-01", "shots", -110), grade(1, "2026-12-01", -1.0),                      # before the pull
            flag(2, "2026-12-08", "shots", -110), grade(2, "2026-12-08", -1.0),
            flag(3, "2026-12-08", "shots", 105), grade(3, "2026-12-08", 1.05),
            flag(4, "2026-12-09", "shots", -120),                                                    # still open
            flag(5, "2026-12-09", "shots", -120), {"t": "pull", "id": "2026-12-09:5"},               # pulled: never a bet
        ])
        scope = {"id": "gap_guard:*", "markets": "*"}
        bets = paper.scope_paper_bets({"ops": {"gap_guard": {}}}, scope, "2026-12-08")
        self.assertEqual([(b["date"], b["price"], b["pl"]) for b in bets],
                         [("2026-12-08", -110, -1.0), ("2026-12-08", 105, 1.05), ("2026-12-09", -120, None)])

    def test_a_market_scope_reads_the_watch_logs_too_and_ignores_other_markets(self):
        self.write(("paper",), [flag(1, "2026-12-08", "shots", -110), grade(1, "2026-12-08", -1.0)])
        self.write(("paper_watch", "points"), [flag(2, "2026-12-08", "points", 120), grade(2, "2026-12-08", 1.2)])
        cfg = {"ops": {"gap_guard": {"watch": [{"id": "points", "market": "points"}]}}}
        scope = {"id": "gap_guard:points", "markets": ["points"]}
        self.assertEqual([(b["price"], b["pl"]) for b in paper.scope_paper_bets(cfg, scope, "2026-12-08")], [(120, 1.2)])
        every = paper.scope_paper_bets(cfg, {"id": "gap_guard:*", "markets": "*"}, "2026-12-08")
        self.assertEqual(len(every), 2)
        self.assertEqual(paper._LOG, ("paper",))


if __name__ == "__main__":
    unittest.main()
