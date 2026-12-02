"""The page's market line names only the markets the sport's rules sheet publishes (NBA: from customer.markets)."""
import json
import unittest

from page_js import run_page_js


TAIL = ["Main line, over or under", "No leg worse than -200"]


def market_line(sport, rules):
    """The line's parts (split in node on its middle-dot separator, so only ASCII crosses the pipe on any platform)."""
    body = "var S = %s; console.log(JSON.stringify(marketLine().split(' \\u00b7 ')));" % json.dumps({"sport": sport, "rules": rules})
    return run_page_js(["arr", "marketLine"], body, variables=("MARKET_LINE_NHL",))[0]


class MarketLine(unittest.TestCase):
    def test_nba_line_comes_from_the_rules_sheet(self):
        self.assertEqual(market_line("nba", {"markets": ["Rebounds", "3-pointers made"]}),
                         ["Hard Rock", "Rebounds, 3-pointers made"] + TAIL)

    def test_nba_line_names_no_market_until_the_rules_sheet_lists_them(self):
        for rules in (None, {}):
            self.assertEqual(market_line("nba", rules), ["Hard Rock"] + TAIL)

    def test_nhl_line_is_unchanged(self):
        self.assertEqual(market_line("nhl", None), ["Hard Rock", "Shots on goal"] + TAIL)


if __name__ == "__main__":
    unittest.main()
