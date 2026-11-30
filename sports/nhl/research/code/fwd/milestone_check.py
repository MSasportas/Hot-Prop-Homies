#!/usr/bin/env python3
"""milestone_check.py: NHL 200/300-pick milestone reviews.

Runs daily as part of run_all.sh. Only fires when a milestone is first crossed;
the flag in research/fwd/milestone_state.json prevents re-running.

Usage: python3 -I research/code/fwd/milestone_check.py <repo_root>
"""
import json
import os
import sys
from datetime import date

MILESTONES = [200, 300]
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../.."))
STATE_PATH = os.path.join(REPO, "research/fwd/milestone_state.json")
RECORD_PATH = os.path.join(REPO, "data/record/events.jsonl")


def load_state():
    try:
        with open(STATE_PATH) as f:
            s = json.load(f)
        return s if isinstance(s, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(s):
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    with open(STATE_PATH, "w") as f:
        json.dump(s, f, indent=1)


def load_graded():
    """Read events.jsonl; return list of graded single picks."""
    picks = {}
    try:
        with open(RECORD_PATH, "rb") as f:
            raw = f.read()
    except OSError:
        return []
    for line in raw.decode("utf-8").split("\n"):
        if not line:
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        t, pid = e.get("t"), e.get("id")
        if not pid:
            continue
        if t == "shown" and e.get("kind", "single") == "single":
            body = e.get("pick") or {}
            picks[pid] = {"market": body.get("market"), "side": body.get("side"),
                          "line": body.get("line"), "result": None, "units": 0.0}
        elif t == "graded" and pid in picks:
            picks[pid]["result"] = e.get("result")
            picks[pid]["units"] = float(e.get("units") or 0)
    return [p for p in picks.values() if p["result"] in ("WIN", "LOSS")]


def _sub(lst):
    if not lst:
        return None
    n = len(lst)
    w = sum(1 for p in lst if p["result"] == "WIN")
    u = sum(p["units"] for p in lst)
    return {"n": n, "w": w, "l": n - w, "pct": round(100 * w / n, 1),
            "units": round(u, 2), "roi": round(u / n * 100, 1)}


def stats_summary(graded):
    n = len(graded)
    if n == 0:
        return {"n": 0}
    w = sum(1 for p in graded if p["result"] == "WIN")
    units = sum(p["units"] for p in graded)
    shots = [p for p in graded if p["market"] == "shots"]
    points = [p for p in graded if p["market"] == "points"]
    unders = [p for p in shots if p.get("side") == "under"]
    overs = [p for p in shots if p.get("side") == "over"]
    under15 = [p for p in unders if str(p.get("line")) in ("1.5",)]
    under25 = [p for p in unders if str(p.get("line")) in ("2.5",)]
    consec_l = 0
    for p in reversed(graded):
        if p["result"] == "LOSS":
            consec_l += 1
        else:
            break
    return {
        "n": n, "w": w, "l": n - w, "pct": round(100 * w / n, 1),
        "roi": round(units / n * 100, 1), "units": round(units, 2),
        "consec_l_now": consec_l,
        "shots": _sub(shots), "points": _sub(points),
        "unders": _sub(unders), "overs": _sub(overs),
        "under15": _sub(under15), "under25": _sub(under25),
    }


def _row(label, sub):
    if not sub or sub["n"] < 10:
        return None
    return "| %s | %d | %d | %d | %.1f%% | %+.2f | %+.1f%% |" % (
        label, sub["n"], sub["w"], sub["l"], sub["pct"], sub["units"], sub["roi"])


def milestone_report(n_milestone, stats, today):
    s = stats
    lines = [
        "# NHL Milestone Review — %d picks (%s)" % (n_milestone, today), "",
        "## Record",
        "| | n | W | L | Hit% | Units | ROI |",
        "|---|---|---|---|---|---|---|",
        "| **All picks** | **%d** | **%d** | **%d** | **%.1f%%** | **%+.2f** | **%+.1f%%** |" % (
            s["n"], s["w"], s["l"], s["pct"], s["units"], s["roi"]),
    ]
    for label, key in [("Shots", "shots"), ("Under shots", "unders"), ("Over shots", "overs"),
                       ("U 1.5 shots", "under15"), ("U 2.5 shots", "under25"), ("Points", "points")]:
        row = _row(label, s.get(key))
        if row:
            lines.append(row)
    lines += ["", "## Verdict", ""]
    pct = s["pct"]
    if pct >= 55:
        lines.append("✅ **%.1f%% overall — edge holding. No rule change needed.**" % pct)
    elif pct >= 52:
        lines.append("⏳ **%.1f%% overall — watch. Re-evaluate at next milestone without changes.**" % pct)
    elif pct >= 48:
        lines.append("⚠️ **%.1f%% overall — Sharp review: consider tightening entry criteria.**" % pct)
    else:
        lines.append("🚨 **%.1f%% overall — edge has not held. Bring to Matt; treat as a live rule-change event.**" % pct)
    overs = s.get("overs")
    if overs and overs["n"] >= 21 and overs["pct"] <= 46:
        lines.append("⚠️ **Over shots: %.1f%% on %d picks — Sharp should decide: pause or kill over-shots direction.**" % (
            overs["pct"], overs["n"]))
    if s.get("consec_l_now", 0) >= 10:
        lines.append("⚠️ **%d consecutive losses at review time — kill-gate threshold reached.**" % s["consec_l_now"])
    lines += ["", "_Generated by milestone_check.py on %s_" % today]
    return "\n".join(lines) + "\n"


def run():
    state = load_state()
    graded = load_graded()
    n = len(graded)
    if n == 0:
        return
    today = date.today().isoformat()
    for milestone in MILESTONES:
        flag = "milestone-%d-done" % milestone
        if n < milestone or state.get(flag):
            continue
        s = stats_summary(graded)
        report = milestone_report(milestone, s, today)
        out = os.path.join(REPO, "research/fwd/milestone_%d.md" % milestone)
        with open(out, "w") as f:
            f.write(report)
        state[flag] = {"done_at": today, "n_at_check": n}
        save_state(state)
        print("milestone_check: %d-pick milestone crossed (n=%d), report → %s" % (milestone, n, out))


if __name__ == "__main__":
    run()
