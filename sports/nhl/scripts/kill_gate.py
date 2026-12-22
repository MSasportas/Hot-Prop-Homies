"""kill_gate.py: the live leash for NHL (thin wrapper: the logic is scripts/leash.py, shared with NBA)."""
import sys

import common  # noqa: E402
import leash  # noqa: E402
import odds  # noqa: E402
import paper  # noqa: E402
import record  # noqa: E402


def paper_bets(scope, since):
    """The scope's paper bets since it was pulled: the Lab's re-test reads them."""
    return paper.scope_paper_bets(common.load_config(), scope, since)


ENV = {"common": common, "record": record, "odds": odds, "rule_path": "/ops/gap_guard", "default_market": "shots", "default_rule": "gap_guard",
       "paper_bets": paper_bets}


def check(sport, rule_id, now, sport_dir=None):
    """Leash state for the rule-level scope (old kill-gate keys) plus `scopes`. See scripts/leash.py."""
    return leash.check(sport, rule_id, now, sport_dir, ENV)


def scope_label(scope_id):
    """Page words for a scope id: the whole rule, or the one market."""
    return leash.scope_label(scope_id, record.RULE_LABEL)


def restore(scope_id, now, sport_dir=None):
    """The Sharp's restore of a suspended scope: back on probation, count restarts today."""
    return leash.restore("NHL", scope_id, now, sport_dir, ENV)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--restore":
        print("restored" if restore(sys.argv[2], common.now()) else "was not suspended; probation restarted")
