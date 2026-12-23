"""lab_export.py: research/fwd/lab.json for the page's Lab tab (Matt 2026-11-12: everything being tested shows in the Lab).
Reads the forward scorers' own files (ll.json, mm.json, nn.json, r28.json, r30.json) and writes one totals block per variant. Research only.
`updated_at` is stamped on every successful export: lab_retire.py refuses a file older than a day.
Tests auto-retired by scripts/lab_retire.py are skipped. Run from sports/nhl (run_all.sh does): python3 research/code/fwd/lab_export.py
"""
import datetime
import json
import os
import sys


SRC = ("ll", "mm", "nn", "r28", "r30")


def retired_names(summary):
    """Variants auto-retired from this summary file (scripts/lab_retire.py). Retirement is optional: never stops the export."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "scripts"))
        import lab_retire
        return lab_retire.retired_stats("config", summary)
    except Exception:
        return set()


def bet_count(v):
    """Bets placed by one variant. score_ll.py writes `bets` as the list of its {date, pl} records; the other scorers write the count."""
    bets = v.get("bets")
    return len(bets) if isinstance(bets, list) else int(bets or 0)


def night_count(v):
    """Distinct nights with a bet when the scorer wrote its bet list (score_ll.py); None for the scorers that write only a count."""
    bets = v.get("bets")
    return len({b["date"] for b in bets if isinstance(b, dict) and b.get("date")}) if isinstance(bets, list) else None


def main():
    base = os.path.join("research", "fwd")
    gone = retired_names(os.path.join(base, "lab.json").replace(os.sep, "/"))
    doc = {"version": 1, "active": True, "note": "Research only: forward tests, never picks. Updated by the daily Researcher run."}
    for s in SRC:
        try:
            d = json.load(open(os.path.join(base, s + ".json"), encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for name, v in d.items():
            if not isinstance(v, dict) or name in gone:
                continue
            g, w = int(v.get("graded") or 0), int(v.get("w") or 0)
            doc[name] = {"w": w, "l": g - w, "push": 0, "void": 0, "units": round(float(v.get("units") or 0), 2),
                         "pending": max(0, bet_count(v) - g), "clv": v.get("mean_clv")}
            if night_count(v):
                doc[name]["nights"] = night_count(v)
    doc["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    with open(os.path.join(base, "lab.json"), "w", encoding="utf-8", newline=chr(10)) as fh:
        json.dump(doc, fh, indent=1, sort_keys=True)
        fh.write(chr(10))


if __name__ == "__main__":
    main()
