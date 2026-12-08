"""q24 (1 PM price) as a live rule on the probation leash: the Lab's exact rule on the A read, posted through the normal path (Record,
page), tagged rule "q24"; -200 cap, 1% bar, one pick per player/market/night, kill switch, its own leash scope. Offline (Sim)."""
import json
import os
import unittest

import helpers  # noqa: F401  (puts scripts/ on sys.path)
import common
import notify
import q24
import world
from helpers import Sim

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def switch(edit):
    """Edit the test's copy of config/rules.json (made_up_slate_config) before the next run."""
    path = os.environ["PC_CONFIG"]
    cfg = json.load(open(path))
    edit(cfg)
    json.dump(cfg, open(path, "w"))


def q24_on(cfg):
    cfg["ops"]["q24"]["active"] = True  # shipped config holds q24 for refinement
    cfg["ops"]["q24"]["live_from"] = "2026-10-01"


class Q24Case(unittest.TestCase):
    def setUp(self):
        self.s = Sim(pool=12)
        switch(q24_on)

    def tearDown(self):
        self.s.close()

    def shown(self):
        return [e["pick"] for e in self.s.events() if e["t"] == "shown"]


class Posts(Q24Case):
    def test_a_1pm_price_1pct_better_than_the_other_books_is_a_pick_through_the_normal_path(self):
        s = self.s
        s.at("09:00")
        sl = s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05)])
        sh = self.shown()
        self.assertEqual(len(sh), 1)
        p = sh[0]
        self.assertEqual((p["rule"], p["read_pull"], p["market"], p["line"], p["side"], p["player_id"]),
                         ("q24", "A", "shots", 1.5, "over", world.pid_of("CAR", 1)))
        self.assertAlmostEqual(p["gap_ev"], 0.05, places=2)
        self.assertEqual(p["price_at"], "2026-10-11T13:02:00-04:00")
        self.assertIn("1 PM price", p["reason"])
        page = s.pick("CAR", 1, sl)
        self.assertEqual((page["rule"], page["price"]), ("q24", p["price"]))

    def test_an_under_is_judged_the_same_way(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, side="under", ev=0.05, fair=0.45)])
        self.assertEqual([p["side"] for p in self.shown()], ["under"])

    def test_the_page_pick_carries_its_rule_tag(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05)])
        pick = s.slate()["picks"][0]
        self.assertEqual(pick["rule"], "q24")
        self.assertIn("Probation: q24", notify.pick_line(pick))


class Skips(Q24Case):
    def test_under_the_1pct_bar_is_no_pick(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.005)])
        self.assertEqual(self.shown(), [])

    def test_a_price_worse_than_minus_200_is_never_a_pick_but_minus_184_is(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05, fair=0.72),         # needs about -218
                            s.gg_lines("CAR", 2, ev=0.05, fair=0.68)])        # needs about -184
        self.assertEqual([p["player_id"] for p in self.shown()], [world.pid_of("CAR", 2)])
        self.assertGreaterEqual(self.shown()[0]["price"], -200)

    def test_only_the_a_read_makes_a_q24_pick(self):
        s = self.s
        s.at("09:00")
        s.read("13:02")
        s.clock("17:00")
        s.read("17:31", cp=[s.gg_lines("CAR", 1, line=4.5, ev=0.05)])          # a B read; 4.5 is not a Gap + Guard line either
        self.assertEqual(self.shown(), [])

    def test_off_before_live_from_and_with_the_kill_switch_or_a_leash_suspension(self):
        for name, edit in (("before live_from", lambda c: c["ops"]["q24"].update(live_from="2026-10-12")),
                           ("kill switch", lambda c: c["ops"]["q24"].update(active=False)),
                           ("leash suspension", lambda c: c["ops"]["q24"].update(suspended=True))):
            with self.subTest(name):
                switch(edit)
                s = self.s
                s.at("09:00")
                s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05)])
                self.assertEqual(self.shown(), [])
                switch(q24_on)

    def test_a_read_older_than_max_age_makes_no_new_pick(self):
        s = self.s
        switch(lambda c: c["ops"]["q24"].update(live_from="2026-10-12"))
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, ev=0.05)])                   # q24 is not live yet: no pick
        switch(q24_on)
        s.at("13:32")                                                         # the 13:02 read is now 30 minutes old (max 20)
        self.assertEqual(self.shown(), [])


class Overlap(Q24Case):
    def test_one_pick_per_player_and_market_the_first_rule_owns_the_bet(self):
        s = self.s
        s.at("09:00")
        gg = s.gg_lines("CAR", 1, ev=0.05)
        s.read("13:02", cp=[gg])                                              # q24 posts at 1 PM
        s.clock("17:00")
        s.read("17:31", cp=[gg])                                              # Gap + Guard flags the same bet at B
        self.assertEqual([(p["player_id"], p["rule"]) for p in self.shown()], [(world.pid_of("CAR", 1), "q24")])

    def test_gap_guard_never_adds_a_pick_on_a_player_q24_posted_on_an_earlier_read(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, line=1.5, ev=0.05)])         # q24 posts the 1.5 over at 1 PM
        s.clock("17:00")
        s.read("17:31", cp=[s.gg_lines("CAR", 1, line=2.5, ev=0.08)])         # Gap + Guard flags another line of him at B
        self.assertEqual([(p["player_id"], p["line"], p.get("rule")) for p in self.shown()], [(world.pid_of("CAR", 1), 1.5, "q24")])

    def test_a_second_line_of_the_same_player_is_not_a_second_pick(self):
        s = self.s
        s.at("09:00")
        s.read("13:02", cp=[s.gg_lines("CAR", 1, line=1.5, ev=0.05), s.gg_lines("CAR", 1, line=2.5, ev=0.08)])
        self.assertEqual(len(self.shown()), 1)
        self.assertEqual(self.shown()[0]["line"], 2.5)                        # the better EV wins


class Leash(unittest.TestCase):
    def test_q24_has_its_own_probation_scope_and_a_kill_switch_flag(self):
        cfg = json.load(open(os.path.join(ROOT, "config", "leash.json")))
        sc = {s["id"]: s for s in cfg["scopes"]}["q24:*"]
        self.assertEqual((sc["rule"], sc["rule_path"], sc["probation"], sc["markets"]), ("q24", "/ops/q24", True, "*"))
        self.assertEqual(sc["live_from"], "2026-12-08")
        self.assertIn("active", common.load_config()["ops"]["q24"])

    def test_the_wrapper_names_the_original_rule_as_default(self):
        import kill_gate
        self.assertEqual(kill_gate.ENV["default_rule"], "gap_guard")

    def test_the_rule_is_the_labs_rule(self):
        c = common.load_config()["ops"]["q24"]
        self.assertEqual((c["reads"], c["books_min"], c["price_gate"], c["min_ev"]), (["A"], 1, -200, 0.01))
        self.assertFalse(q24.on(common.load_config(), "2026-12-08"))      # held for refinement (Matt 2026-12-08)
        held = common.load_config()
        held["ops"]["q24"]["active"] = True
        self.assertTrue(q24.on(held, "2026-12-08"))
        self.assertFalse(q24.on(held, "2026-12-07"))


if __name__ == "__main__":
    unittest.main()
