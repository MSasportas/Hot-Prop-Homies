"""HYPOTHESES.md index: fresh, complete, retrieval is verbatim, stale index never misleads, duplicate ids blocked."""
import importlib.util, io, re, tempfile, unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

_p = Path(__file__).resolve().parents[3] / "scripts" / "research_index.py"
_spec = importlib.util.spec_from_file_location("research_index", _p)
ri = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ri)

SAMPLE = "# H\n\n## Run 1\n| id | date | rule | data | result | status |\n|---|---|---|---|---|---|\n| A1 | 2026-01-01 | first | d | r | failed |\n- B1 Bullet idea. STATUS: forward (F1).\n  continued line\n- C1/C2 pair idea\n"


def run(*a):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        rc = ri.main(list(a))
    return rc, out.getvalue(), err.getvalue()


class Repo(unittest.TestCase):
    def test_index_is_fresh_and_no_new_duplicates(self):
        rc, out, _ = run("check")
        self.assertEqual(rc, 0, out)

    def test_complete_and_verbatim(self):
        for s in ri.SPORTS:
            text = ri.src(s).read_text(encoding="utf-8")
            lines, got = text.split("\n"), {r["start"] for r in ri.parse(text)}
            for i, ln in enumerate(lines, 1):   # every table data row is indexed
                if re.match(r"^\|\s*\S", ln) and not re.match(r"^\|\s*(id\s*\||-)", ln):
                    self.assertIn(i, got, "%s line %d not indexed: %s" % (s, i, ln[:60]))
            for r in ri.parse(text):            # show returns the original lines unchanged
                _, out, _ = run("show", s, r["id"])
                self.assertIn("\n".join(lines[r["start"] - 1:r["end"]]), out)


class Sample(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = ri.ROOT
        ri.ROOT = Path(self.tmp.name)
        (ri.ROOT / "sports" / "nhl" / "research").mkdir(parents=True)
        ri.src("nhl").write_text(SAMPLE, encoding="utf-8")

    def tearDown(self):
        ri.ROOT = self.old
        self.tmp.cleanup()

    def test_parse(self):
        ids = [r["id"] for r in ri.parse(SAMPLE)]
        self.assertEqual(ids, ["A1", "B1", "C1", "C2"])
        b = ri.parse(SAMPLE)[1]
        self.assertEqual((b["start"], b["end"], b["status"]), (7, 8, "forward (F1)"))

    def test_build_is_noop_when_unchanged_and_rebuilds_on_change(self):
        ri.cmd_build(["nhl"])
        m1 = ri.idx("nhl").stat().st_mtime_ns
        with redirect_stdout(io.StringIO()) as o:
            ri.cmd_build(["nhl"])
        self.assertIn("unchanged", o.getvalue())
        self.assertEqual(m1, ri.idx("nhl").stat().st_mtime_ns)
        ri.src("nhl").write_text(SAMPLE + "- D1 new idea\n", encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(ri.cmd_check(["nhl"]), 1)    # stale caught
            ri.cmd_build(["nhl"])
            self.assertEqual(ri.cmd_check(["nhl"]), 0)

    def test_stale_or_missing_index_never_misleads(self):
        _, out, err = run("find", "nhl", "D1")            # missing index
        self.assertIn("MISSING", err)
        with redirect_stdout(io.StringIO()):
            ri.cmd_build(["nhl"])
        ri.src("nhl").write_text(SAMPLE + "- D1 new idea\n", encoding="utf-8")
        _, out, err = run("find", "nhl", "D1")            # stale index still finds the new entry
        self.assertIn("STALE", err)
        self.assertIn("D1", out)
        ri.idx("nhl").write_text("# parser=%d source_sha256=%s \nid\n%s\n" % (ri.PARSER, ri.digest(ri.src("nhl").read_bytes()), "bad\trow"), encoding="utf-8")
        _, out, err = run("find", "nhl", "D1")            # corrupt index falls back to source
        self.assertIn("CORRUPT", err)
        self.assertIn("D1", out)

    def test_duplicate_blocked_refinement_allowed(self):
        with redirect_stdout(io.StringIO()):
            ri.cmd_build(["nhl"])
            ri.src("nhl").write_text(SAMPLE + "- A1b Refinement of A1 with a tighter filter\n", encoding="utf-8")
            ri.cmd_build(["nhl"])
            self.assertEqual(ri.cmd_check(["nhl"]), 0)    # new id for a refinement is fine
            ri.src("nhl").write_text(SAMPLE + "- A1 reused id\n", encoding="utf-8")
            ri.cmd_build(["nhl"])
            self.assertEqual(ri.cmd_check(["nhl"]), 1)    # reused id is not


if __name__ == "__main__":
    unittest.main()
