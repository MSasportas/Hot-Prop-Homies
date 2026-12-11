"""Hit rates on the Games tab: over is v > line, under is v < line, a push (v == line, a whole-number line) is neither and is left out of n.
Every helper reads the same rule, so the OVER/UNDER label, Edge ordering, trend flags, and the L10 and season filters agree."""
import unittest

from page_js import run_page_js

HELPERS = ("arr", "getStatVal", "sideHitRate", "l10HitRate", "seasonHitRate", "l10Edge", "edgeDirection", "l5HitRate", "isTrending")
CONSTANTS = ("GL_COMBO", "L10_GAMES", "L5_GAMES", "EDGE_STRONG_COUNT", "EDGE_LEAN_COUNT")
WHOLE_LINE = 2
LAST_TEN = [1, 2, 3, 1, 0, 2, 2, 1, 3, 1]  # against 2: 2 over, 5 under, 3 pushes
LAST_FIVE = [2, 2, 1, 3, 1]  # the last five of LAST_TEN: 1 over, 2 under, 2 pushes


def run(body):
    out, _ = run_page_js(HELPERS, "var logs = %s.map(function(v) { return { sog: v }; });\n%s" % (LAST_TEN, body), CONSTANTS)
    return out


class HitRatesLeavePushesOut(unittest.TestCase):
    def test_over_and_under_rates_drop_the_pushes_from_n(self):
        got = run("console.log(JSON.stringify({ over: l10HitRate(logs, 'sog', %d, 'over'), under: l10HitRate(logs, 'sog', %d, 'under') }));" % (WHOLE_LINE, WHOLE_LINE))
        self.assertEqual(got["over"], {"hits": 2, "n": 7, "pct": 29})
        self.assertEqual(got["under"], {"hits": 5, "n": 7, "pct": 71})

    def test_a_player_who_only_pushes_has_no_rate(self):
        got = run("console.log(JSON.stringify(sideHitRate([2, 2, 2], 2, 'over')));")
        self.assertIsNone(got)

    def test_the_last_ten_edge_counts_each_side_without_pushes(self):
        got = run("console.log(JSON.stringify(l10Edge(logs, 'sog', %d)));" % WHOLE_LINE)
        self.assertEqual(got, {"over": 2, "under": 5, "strength": 1.5})

    def test_a_whole_line_never_reads_as_an_over(self):
        """Ten games all landing on the line used to read as 10 over; now it is no edge at all."""
        got = run("var flat = [2,2,2,2,2,2,2,2,2,2].map(function(v) { return { sog: v }; });"
                  "var e = l10Edge(flat, 'sog', 2); console.log(JSON.stringify({ e: e, dir: edgeDirection(e) }));")
        self.assertEqual(got, {"e": {"over": 0, "under": 0, "strength": 0}, "dir": None})

    def test_the_edge_label_follows_the_side_with_enough_hits(self):
        got = run("var side = function(vals) { return edgeDirection(l10Edge(vals.map(function(v) { return { sog: v }; }), 'sog', 2)); };"
                  "console.log(JSON.stringify({ under: side([0,0,0,0,0,0,0,0,3,3]), lean: side([3,3,3,3,3,3,2,2,2,2]) }));")
        self.assertEqual(got["under"]["label"], "UNDER")
        self.assertEqual(got["lean"]["label"], "LEAN OVER")

    def test_the_last_five_and_the_trend_read_the_shown_side(self):
        got = run("var season = { sog: [1,2,3,1,0,2,2,1,3,1,2,2,2,0,0] };"
                  "console.log(JSON.stringify({ over: l5HitRate(logs, 'sog', %d, 'over'), under: l5HitRate(logs, 'sog', %d, 'under'),"
                  " szn: seasonHitRate(season, 'sog', %d, 'under'), hot: isTrending(logs, season, 'sog', %d, 'under', 'hot'), cold: isTrending(logs, season, 'sog', %d, 'under', 'cold') }));"
                  % ((WHOLE_LINE,) * 5))
        self.assertEqual(got["over"], {"hits": 1, "n": 3, "pct": 33})
        self.assertEqual(got["under"], {"hits": 2, "n": 3, "pct": 67})
        self.assertEqual(got["szn"], {"hits": 7, "n": 9, "pct": 78})
        self.assertFalse(got["hot"])
        self.assertTrue(got["cold"])


if __name__ == "__main__":
    unittest.main()
