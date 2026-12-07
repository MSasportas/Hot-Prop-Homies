"""pc_stats: the ROI range and its plain labels (F-ROI-CI), the closing-line value definitions (F-CLV-1..3), the CUSUM (F-LEASH-1)."""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import pc_stats as ps  # noqa: E402


def bets(n_nights, per_night, win_units=0.909, lose_units=-1.0, wins_every=2):
    out, i = [], 0
    for night in range(n_nights):
        for _ in range(per_night):
            won = i % wins_every == 0
            out.append((win_units if won else lose_units, "2026-12-%02d" % (night + 1), won))
            i += 1
    return out


class RoiInterval(unittest.TestCase):
    def test_under_thirty_bets_shows_no_range_and_no_label(self):
        ci = ps.roi_interval(bets(10, 2, wins_every=1)[:29])
        self.assertEqual((ci["shown"], ci["roi_text"], ci["range_text"], ci["label_key"]), (False, None, None, "too_few"))
        self.assertEqual(ci["label_text"], "Too early to tell")

    def test_all_wins_is_beating_break_even(self):
        ci = ps.roi_interval([(0.909 + 0.001 * (i % 3), "2026-12-%02d" % (i // 4 + 1), True) for i in range(40)])
        self.assertEqual(ci["label_key"], "beating_breakeven")
        self.assertGreater(ci["lo95"], 0)

    def test_beating_break_even_needs_the_sports_minimum_n(self):
        winners = [(0.909 + 0.001 * (i % 3), "2026-12-%02d" % (i // 4 + 1), True) for i in range(40)]
        self.assertEqual(ps.roi_interval(winners, beating_min_n=50)["label_key"], "leaning_up")
        self.assertEqual(ps.roi_interval(winners * 2, beating_min_n=50)["label_key"], "beating_breakeven")

    def test_all_losses_is_losing(self):
        self.assertEqual(ps.roi_interval([(-1.0, "2026-12-%02d" % (i // 4 + 1), False) for i in range(40)])["label_key"], "losing")

    def test_a_coin_flip_is_too_early(self):
        self.assertEqual(ps.roi_interval(bets(10, 6))["label_key"], "too_early")

    def test_leaning_labels_use_the_80_percent_range(self):
        ci = ps.roi_interval(bets(20, 5, win_units=0.909, wins_every=1)[:50] + bets(20, 5, wins_every=3)[:50])
        self.assertIn(ci["label_key"], ("leaning_up", "beating_breakeven", "too_early"))
        self.assertGreater(ci["hi80"], ci["lo80"])

    def test_one_night_falls_back_to_the_iid_error(self):
        ci = ps.roi_interval([(0.9 if i % 2 else -1.0, "2026-12-01", i % 2 == 1) for i in range(60)])
        self.assertEqual((ci["clusters"], ci["se"]), (1, ci["se_iid"]))

    def test_bet_order_inside_a_night_never_matters(self):
        a = bets(8, 6)
        b = [x for night in range(8) for x in reversed(a[night * 6:(night + 1) * 6])]
        self.assertEqual(ps.roi_interval(a), ps.roi_interval(b))

    def test_se_is_never_below_the_iid_error(self):
        ci = ps.roi_interval(bets(8, 6))
        self.assertGreaterEqual(ci["se"], ci["se_iid"])

    def test_text_rounding_is_whole_percent_with_sign_and_about_when_wide(self):
        ci = ps.roi_interval(bets(10, 6))
        self.assertRegex(ci["roi_text"], r"^[+-]?\d+%$|^0%$")
        self.assertTrue(ci["range_text"].startswith("about "))      # 60 bets: half-width far above 16 points
        self.assertRegex(ci["units_range_text"], r"^[+-]\d+u to [+-]\d+u$")

    def test_t_quantile_is_close_to_the_tables(self):
        for df, table in ((29, 2.0452), (57, 2.0025), (99, 1.9842)):
            self.assertAlmostEqual(ps.t_quantile(0.975, df), table, delta=1.5e-3)
        self.assertAlmostEqual(ps.t_quantile(0.90, 29), 1.3114, delta=1.5e-3)

    def test_wilson_interval_brackets_the_hit_rate(self):
        lo, hi = ps.wilson(79, 158)
        self.assertLess(lo, 0.5)
        self.assertGreater(hi, 0.5)


class Closing(unittest.TestCase):
    def test_proportional_devig_of_an_even_pair_is_one_half(self):
        self.assertAlmostEqual(ps.devig_proportional(-110, -110), 0.5)

    def test_power_devig_matches_proportional_when_balanced_and_differs_on_a_lopsided_pair(self):
        self.assertAlmostEqual(ps.devig_power(-110, -110), 0.5, places=6)
        self.assertGreater(abs(ps.devig_power(-500, 350) - ps.devig_proportional(-500, 350)), 0.01)

    def test_clv_ev_pin_is_fair_chance_times_decimal_minus_one(self):
        self.assertAlmostEqual(ps.clv_ev_pin(110, 0.5), 0.5 * 2.1 - 1)
        self.assertAlmostEqual(ps.clv_ev_pin(-120, 0.5), 0.5 * (1 + 100 / 120) - 1)

    def test_hr_move_is_positive_when_the_price_shortened(self):
        self.assertGreater(ps.clv_hr_move(110, -105), 0)
        self.assertLess(ps.clv_hr_move(-120, 100), 0)
        self.assertIsNone(ps.clv_hr_move(110, None))

    def test_fair_close_prefers_pinnacle_then_needs_three_books(self):
        self.assertEqual(ps.fair_close((-110, -110), [(-120, 100)] * 5), (0.5, "pinnacle"))
        fair, src = ps.fair_close(None, [(-120, 100), (-120, 100), (-110, -110)])
        self.assertEqual(src, "consensus")
        self.assertEqual(ps.fair_close(None, [(-120, 100), (-110, -110)]), (None, None))
        self.assertEqual(ps.fair_close(None, [None, None, None]), (None, None))

    def test_summary_is_hidden_until_thirty_closes_and_half_coverage(self):
        row = {"status": "ok", "clv_hr_move": 0.01, "clv_ev_pin": 0.0, "close_src": "E"}
        few = ps.clv_summary([row] * 29)
        self.assertFalse(few["shown"])
        enough = ps.clv_summary([row] * 30)
        self.assertTrue(enough["shown"])
        self.assertEqual(enough["text"], "Beat Hard Rock's close on 100% of 30 bets")
        thin = ps.clv_summary([row] * 30 + [{"status": "no_close_missing"}] * 31)
        self.assertFalse(thin["shown"])
        self.assertEqual(thin["status_counts"], {"ok": 30, "no_close_missing": 31})

    def test_rows_without_a_close_count_against_coverage_never_as_zero(self):
        self.assertEqual(ps.clv_rows_for([{"id": "a", "result": "W"}, {"id": "b", "result": "PUSH"}], {}), [{"status": "no_close_missing"}])


class Cusum(unittest.TestCase):
    PATH = [(1.909091, False), (1.909091, False), (2.2, False), (1.909091, True), (2.05, False), (1.740741, False),
            (1.909091, False), (2.5, False)]
    GOLDEN = [0.1379, 0.2758, 0.3812, 0.2463, 0.3662, 0.5342, 0.6721, 0.7569]

    def test_golden_vector(self):
        for got, want in zip(ps.cusum_path(self.PATH, 0.03, -0.10), self.GOLDEN):
            self.assertAlmostEqual(got, want, delta=1e-3)

    def test_never_below_zero(self):
        self.assertTrue(all(s >= 0 for s in ps.cusum_path([(1.909091, True)] * 40, 0.03, -0.10)))

    def test_fourteen_straight_losses_cross_the_probation_line_at_the_fourteenth(self):
        path = ps.cusum_path([(1.909091, False)] * 14, 0.03, -0.10)
        self.assertLess(path[12], 1.8)
        self.assertGreaterEqual(path[13], 1.8)

    def test_clv_warning_path(self):
        path = ps.clv_warn_path([-0.03] * 40, 0.0, 0.057, 0.263)
        self.assertGreater(path[-1], 10.0)
        self.assertEqual(ps.clv_warn_path([0.05] * 10, 0.0, 0.057, 0.263)[-1], 0.0)


if __name__ == "__main__":
    unittest.main()
