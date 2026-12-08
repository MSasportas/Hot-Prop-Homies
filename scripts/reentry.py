"""reentry.py: the way back for a pulled rule (joint proposal P1, Matt 2026-12-07).

A suspended leash scope gets a Lab re-test of the same rule: a track whose bets are the scope's paper bets from the pull date on
(fresh bets only, never the ones that got it pulled). It goes through scripts/lab_retire.py like any track, with its own bar:
z >= gate.reentry.z_min after gate.reentry.min_days days (z >= z_min_repeat after a second pull). Passing only flags it for the
Sharp: restoring stays a hand decision (kill_gate.py --restore), which also removes the re-test.
"""
import json
import os

import pc_stats

STATS_KEY = "reentry"
TRACK_PREFIX = "re_"
RESEARCH_DIR = "research"
NEED = 100              # the Lab's usual retire horizon for a track: twice this undecided and it retires


def slug(scope_id):
    return scope_id.replace(":", "_").replace("*", "all")


def summary_rel(scope_id):
    return "%s/reentry_%s.json" % (RESEARCH_DIR, slug(scope_id))


def track_for(scope_id, sport, pulled_on, pulls):
    """The Lab track that re-tests `scope_id` on paper bets from `pulled_on` (ISO date). `pulls` counts its suspensions so far."""
    what = scope_id.split(":", 1)[-1]
    where = "all picks" if what == "*" else what
    return {"id": TRACK_PREFIX + slug(scope_id), "title": "Re-test: %s %s" % (sport.upper(), where),
            "rule": "The pulled %s rule (%s), run on paper from %s: the same picks it would have made, fresh bets only." % (scope_id, sport.upper(), pulled_on),
            "summary": summary_rel(scope_id), "stats": STATS_KEY, "need": NEED, "first_seen": pulled_on,
            "reentry": {"scope": scope_id, "from": pulled_on, "pulls": pulls},
            "name": "Back from the leash: %s" % where, "plain": "Paper picks of the pulled rule since it was stopped",
            "why": "Stopped by the leash. It can come back only by passing the test again on fresh bets.", "outcome": "review",
            "gate": "Ready after 7 days and 40+ fresh bets in profit (z 1.28; 1.65 after a second pull)."}


def read_lab(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write_lab(path, lab):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(lab, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def add_track(cfg_dir, scope_id, sport, pulled_on, pulls):
    """Put (or reset) the scope's re-test in config/lab.json, fresh count from `pulled_on`. Returns the track, or None when the Lab
    file cannot be read: the suspension itself must never fail on it."""
    path = os.path.join(cfg_dir, "lab.json")
    try:
        lab = read_lab(path)
        track = track_for(scope_id, sport, pulled_on, pulls)
        lab["tests"] = [t for t in lab["tests"] if t["id"] != track["id"]] + [track]
        write_lab(path, lab)
    except (OSError, ValueError, KeyError) as e:
        print("reentry: no re-test added for %s: %s" % (scope_id, e))
        return None
    return track


def drop_track(cfg_dir, scope_id):
    """Remove the scope's re-test (the Sharp restored it). True when there was one."""
    path = os.path.join(cfg_dir, "lab.json")
    try:
        lab = read_lab(path)
    except (OSError, ValueError):
        return False
    kept = [t for t in lab["tests"] if t["id"] != TRACK_PREFIX + slug(scope_id)]
    if len(kept) == len(lab["tests"]):
        return False
    lab["tests"] = kept
    write_lab(path, lab)
    return True


def summary_block(bets):
    """The Lab summary block of paper bets [{date, price, pl}] (pl = units won or lost at the flagged price; None = not graded yet,
    0 = push or void). Same shape as the other exporters write: tallies, `var0` (sum of decimal - 1) and the listed bets."""
    block = {"w": 0, "l": 0, "push": 0, "void": 0, "pending": 0, "units": 0.0, "var0": 0.0, "bets": []}
    for b in bets:
        pl = b["pl"]
        if pl is None:
            block["pending"] += 1
        elif pl == 0:
            block["push"] += 1
        else:
            block["w" if pl > 0 else "l"] += 1
            block["units"] += pl
            block["var0"] += pc_stats.dec(b["price"]) - 1
            block["bets"].append({"date": b["date"], "price": b["price"], "pl": round(pl, 4)})
    block["units"], block["var0"] = round(block["units"], 2), round(block["var0"], 4)
    return block


def write_summary(data_dir, scope_id, bets, stamp):
    """Write data/research/reentry_<scope>.json (updated_at = `stamp`, an ISO string)."""
    path = os.path.join(data_dir, summary_rel(scope_id))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({STATS_KEY: summary_block(bets), "updated_at": stamp}, fh, separators=(",", ":"), sort_keys=True)
    os.replace(tmp, path)
