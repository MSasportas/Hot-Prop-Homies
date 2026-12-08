"""NP1 (pro books vs casual books) as a live rule on the probation leash: the Lab's exact rule, posted through the normal path
(Record, page, Discord), tagged rule "np1"; -200 cap, one pick per player/market/night, kill switch, its own leash scope."""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
sys.path.insert(0, HERE)
import notify  # noqa: E402
from world import World, book  # noqa: E402

LUKA = "Luka Doncic"
SHARP = ["pinnacle", "novig", "prophetx"]
SOFT = ["draftkings", "fanduel", "betmgm"]
SHARP_LEAN = (-150, 125)          # fair over 0.575
EVEN = (-110, -110)               # fair over 0.50
B_READ, C_READ = ("2026-10-25T19:30:00Z", "2026-10-25T15:31:00-04:00"), ("2026-10-25T20:15:00Z", "2026-10-25T16:16:00-04:00")
BAD_STAMP = "2026-10-25T17:00:00Z"        # 2.5 hours before the read: stale (60 min)


def write(w, read, hr=(-110, -110), sharp=SHARP_LEAN, soft=EVEN, line=7.5, n_sharp=3, n_soft=3, soft_stamp=None, sharp_hold=None):
    at = read[0]
    bms = [book("hardrockbet", [(LUKA, line) + hr], at, link=True)]
    bms += [book(b, [(LUKA, line) + (sharp_hold or sharp)], at) for b in SHARP[:n_sharp]]
    bms += [book(b, [(LUKA, line) + soft], soft_stamp or at) for b in SOFT[:n_soft]]
    w.write_odds("odds_lal_utah.json", {"id": "ev401909861", "bookmakers": bms})
    return w.run(read[1])


class TestNp1(unittest.TestCase):
    def setUp(self):
        self.w = World(rule="pin_solo")
        self.set_cfg(lambda c: (c["pin_solo"].update(active=False), c["np1"].update(live_from="2026-10-25")))

    def tearDown(self):
        self.w.close()

    def set_cfg(self, edit):
        cfg = json.load(open(self.w.config))
        edit(cfg)
        json.dump(cfg, open(self.w.config, "w"))

    def shown(self):
        return [e for e in self.w.events() if e["t"] == "shown"]

    def test_the_split_makes_a_pick_through_the_normal_path(self):
        write(self.w, B_READ)
        sh = self.shown()
        self.assertEqual(len(sh), 1)
        p = sh[0]["pick"]
        self.assertEqual((p["rule"], p["side"], p["price"], p["read"], p["book"], p["market"], p["line"]),
                         ("np1", "over", -110, "B", "hardrock", "rebounds", 7.5))
        self.assertAlmostEqual(p["p"], 0.575, places=3)
        self.assertAlmostEqual(p["soft_fair"], 0.5, places=3)
        self.assertIn("Pro books", p["reason"])
        sl = self.w.read("slate.json")["picks"][0]
        self.assertEqual((sl["rule"], sl["counted"]), ("np1", True))
        self.assertIn("Pro books 57%, casual books 50%", notify.pick_line(sl))
        self.assertIn("Probation: NP1", notify.pick_line(sl))
        self.assertTrue(sl["links"]["hardrock"])

    def test_the_under_when_the_casual_books_are_higher(self):
        write(self.w, B_READ, hr=(-110, -110), sharp=(125, -150), soft=EVEN)
        self.assertEqual([e["pick"]["side"] for e in self.shown()], ["under"])

    def test_no_pick_when_the_rule_is_not_met(self):
        cases = {"split under 3 pts": dict(sharp=(-115, -105)),
                 "one sharp book": dict(n_sharp=1),
                 "two casual books": dict(n_soft=2),
                 "casual book stale": dict(soft_stamp=BAD_STAMP),
                 "price loses to the pro books (EV < 0)": dict(hr=(-170, 140)),
                 "sharp hold over 15%": dict(sharp_hold=(-200, -200))}
        for name, kw in cases.items():
            with self.subTest(name):
                w = World(rule="pin_solo")
                try:
                    cfg = json.load(open(w.config))
                    cfg["pin_solo"]["active"] = False
                    cfg["np1"]["live_from"] = "2026-10-25"
                    json.dump(cfg, open(w.config, "w"))
                    write(w, B_READ, **kw)
                    self.assertEqual([e for e in w.events() if e["t"] == "shown"], [])
                finally:
                    w.close()

    def test_a_leg_worse_than_minus_200_is_never_a_pick(self):
        write(self.w, B_READ, hr=(-210, 170))             # the over is the signal side; -210 is past the cap
        self.assertEqual(self.shown(), [])
        write(self.w, C_READ, hr=(130, -205))
        self.assertEqual(self.shown(), [])                # the other leg past -200 blocks the line too

    def test_a_plus_price_past_200_is_not_a_pick(self):
        write(self.w, B_READ, hr=(205, -260), sharp=(150, -190))
        self.assertEqual(self.shown(), [])

    def test_one_pick_per_player_and_market_a_night(self):
        write(self.w, B_READ)
        write(self.w, C_READ, line=8.5)                   # a second read, another line, same player and market
        self.assertEqual(len(self.shown()), 1)

    def test_another_rule_never_adds_a_second_pick_on_a_player_np1_took(self):
        self.set_cfg(lambda c: c["pin_solo"].update(active=True))
        write(self.w, B_READ)                             # NP1 takes the over on the B read
        write(self.w, C_READ, sharp=(125, -150))          # the C read: Pinnacle moved alone to the under (a pin_solo signal)
        sh = self.shown()
        self.assertEqual([(e["pick"]["rule"], e["pick"]["side"]) for e in sh], [("np1", "over")])

    def test_a_read_that_is_not_b_or_c_makes_no_pick(self):
        write(self.w, ("2026-10-25T15:00:00Z", "2026-10-25T11:01:00-04:00"))   # the 11 AM read (A)
        self.assertEqual(self.shown(), [])

    def test_a_pick_is_not_pulled_by_a_later_price_move(self):
        write(self.w, B_READ)
        write(self.w, C_READ, hr=(-125, 100), sharp=EVEN)  # the split is gone and the price moved: the pick stands
        self.assertEqual([e for e in self.w.events() if e["t"] == "pulled"], [])

    def test_kill_switch_and_leash_suspension_stop_new_picks(self):
        for key in ("active", "suspended"):
            with self.subTest(key):
                w = World(rule="pin_solo")
                try:
                    cfg = json.load(open(w.config))
                    cfg["pin_solo"]["active"] = False
                    cfg["np1"]["live_from"] = "2026-10-25"
                    cfg["np1"][key] = key == "suspended"
                    json.dump(cfg, open(w.config, "w"))
                    write(w, B_READ)
                    self.assertEqual([e for e in w.events() if e["t"] == "shown"], [])
                finally:
                    w.close()

    def test_off_before_its_live_from_slate(self):
        self.set_cfg(lambda c: c["np1"].update(live_from="2026-10-26"))
        write(self.w, B_READ)
        self.assertEqual(self.shown(), [])

    def test_the_record_cuts_by_rule(self):
        write(self.w, B_READ)
        e = self.w.read("record.json")["nights"][0]["entries"][0]
        self.assertEqual(e["rule"], "np1")


class TestLeashScope(unittest.TestCase):
    def test_np1_has_its_own_probation_scope_and_a_rule_path(self):
        cfg = json.load(open(os.path.join(os.path.dirname(HERE), "config", "leash.json")))
        sc = {s["id"]: s for s in cfg["scopes"]}["np1:*"]
        self.assertEqual((sc["rule"], sc["rule_path"], sc["probation"], sc["markets"]), ("np1", "/np1", True, "*"))
        self.assertEqual(sc["live_from"], "2026-12-08")
        rules = json.load(open(os.path.join(os.path.dirname(HERE), "config", "rules.json")))
        self.assertIn("active", rules["np1"])           # the single kill-switch flag

    def test_the_wrapper_names_the_original_rule_as_default(self):
        import kill_gate
        self.assertEqual(kill_gate.ENV["default_rule"], "pin_solo")


if __name__ == "__main__":
    unittest.main()
