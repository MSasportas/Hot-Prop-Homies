"""kill_gate.py: the live leash for NBA (thin wrapper: the logic is scripts/leash.py, shared with NHL)."""
import sys

import common  # noqa: E402
import leash  # noqa: E402
import odds  # noqa: E402
import record  # noqa: E402

ENV = {"common": common, "record": record, "odds": odds, "rule_path": "/pin_solo", "default_market": "rebounds",
       "default_rule": "pin_solo"}


def check(sport, rule_id, now, sport_dir=None):
    """Leash state for the rule-level scope (old kill-gate keys) plus `scopes`. See scripts/leash.py."""
    return leash.check(sport, rule_id, now, sport_dir, ENV)


def scope_label(scope_id):
    """Page words for a scope id: the whole rule, or the one market."""
    return leash.scope_label(scope_id, record.RULE_LABEL)


def restore(scope_id, now, sport_dir=None):
    """The Sharp's restore of a suspended scope: back on probation, count restarts today."""
    return leash.restore("NBA", scope_id, now, sport_dir, ENV)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--restore":
        print("restored" if restore(sys.argv[2], common.now()) else "was not suspended; probation restarted")
