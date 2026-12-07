"""lab_retire.py: retire dead Lab tests on their own and flag passing ones for the Sharp (research/lab-retirement-spec.md).

Run once a night after the Lab summaries refresh:  python3 -I scripts/lab_retire.py --sport nba|nhl
Reads  sports/<sport>/config/lab.json, each track's summary file and config/lab_state.json.
Writes lab.json (retired tracks leave tests[]), config/lab_retired.jsonl (append-only archive), lab_state.json and
config/lab_promote_pending.json (the Sharp's review queue).
It never touches live rules or the Record and never promotes: a track that passes TODAY gets status "ready_for_sharp"
and a pending entry, and keeps both only while it still passes. Only the Sharp promotes, by hand.
When lab.json sets `summary_max_age_hours`, a summary file whose `updated_at` is older than that, or missing, is not judged from (exit status 1, so
the cycle reports it). Only for summaries re-stamped on every refresh.
"""
import argparse
import datetime
import json
import math
import os
import sys
import urllib.error
import urllib.request

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

Z_FULL = 1.645              # one-sided 95%
Z_EARLY = 2.33              # one-sided 99%
MIN_K = 30                  # fewer graded bets than this is never judged
PENDING_MAX = 0.25          # skip a run while more than this share of graded bets is still open
VOID_MAX = 0.5              # voids above this share of graded bets is a data-quality problem, not a verdict
STREAK_NEEDED = 2           # consecutive nightly fails before a retirement
MAX_RETIRE_PER_RUN = 5
MIN_ROI = 0.05              # Gate 1: at least 5% ROI to pass
CAP_MULT = 2                # a track still undecided at this many times `need` is retired
STALL_AGE_DAYS = 45
STALL_IDLE_DAYS = 21
DEFAULT_FIRST_SEEN = "2026-11-12"     # the Lab config date: tracks without first_seen started then
READY = "ready_for_sharp"
PENDING_FILE = "lab_promote_pending.json"

FAIL_FULL, FAIL_EARLY, CAP, STALLED = "fail_full", "fail_early", "inconclusive_cap", "stalled"
RETIRE_REASONS = (FAIL_FULL, FAIL_EARLY, CAP, STALLED)


def read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def write_json(path, doc):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def archive_events(arch_path):
    try:
        with open(arch_path, encoding="utf-8") as fh:
            return [json.loads(line) for line in fh if line.strip()]
    except (OSError, ValueError):
        return []


def retired_ids(arch_path):
    return {ev["id"] for ev in archive_events(arch_path) if ev.get("event") == "retired"}


def retired_stats(config_dir, summary):
    """The stats keys of retired tracks read from this summary file: exporters skip them."""
    events = archive_events(os.path.join(config_dir, "lab_retired.jsonl"))
    return {ev["stats"] for ev in events if ev.get("event") == "retired" and ev.get("summary") == summary}


def block_clv(block):
    clv = block.get("clv")
    if clv is None and isinstance(block.get("clv_flags"), dict):
        clv = block["clv_flags"].get("mean")
    return clv if isinstance(clv, (int, float)) else None


def final_stats(track, block):
    """Graded-bet numbers for a track. A fade track (a pass means the bet side loses) is mirrored."""
    w, l = int(block.get("w") or 0), int(block.get("l") or 0)
    k = w + l
    sign = -1 if track.get("direction") == "fade" else 1
    units = sign * float(block.get("units") or 0)
    clv = block_clv(block)
    return {"w": w, "l": l, "push": int(block.get("push") or 0), "void": int(block.get("void") or 0),
            "pending": int(block.get("pending") or 0), "units": round(units, 2), "k": k,
            "roi": units / k if k else 0.0, "se": 1 / math.sqrt(k) if k else None,
            "clv": None if clv is None else sign * clv}


def evaluate(track, block):
    """One night's verdict for a track: {"verdict": retire|ready|keep|skip, "reason", "final", "roi_upper95"}.
    `retire` here is the single-night condition; run() applies the two-night streak."""
    f = final_stats(track, block)
    k, need = f["k"], track["need"]
    out = {"verdict": "skip", "reason": None, "final": f, "roi_upper95": None}
    if k < MIN_K:
        return out
    if f["pending"] > PENDING_MAX * k:
        out["reason"] = "pending"
        return out
    if f["void"] > VOID_MAX * k:
        out["reason"] = "data_quality"
        return out
    out["roi_upper95"] = round(f["roi"] + Z_FULL * f["se"], 4)
    clv = f["clv"]
    clv_ok_to_retire = clv is None or clv <= 0
    if k >= need and f["roi"] + Z_FULL * f["se"] < 0 and clv_ok_to_retire:
        return dict(out, verdict="retire", reason=FAIL_FULL)
    if k >= max(MIN_K, math.ceil(need / 2)) and f["roi"] + Z_EARLY * f["se"] < 0 and clv_ok_to_retire:
        return dict(out, verdict="retire", reason=FAIL_EARLY)
    if k >= need:
        proven = clv > 0 if clv is not None else f["roi"] - Z_FULL * f["se"] > 0
        if f["units"] > 0 and proven and f["roi"] >= MIN_ROI:
            return dict(out, verdict="ready")
        if k >= CAP_MULT * need:
            return dict(out, verdict="retire", reason=CAP)
    return dict(out, verdict="keep")


def is_stalled(track, k, entry, today):
    """Ran out of picks: old, under half its sample, and no new graded bet for weeks."""
    if track.get("seasonal"):
        return False
    first_seen = datetime.date.fromisoformat(track.get("first_seen") or DEFAULT_FIRST_SEEN)
    idle_since = datetime.date.fromisoformat(entry.get("k_changed") or today.isoformat())
    return ((today - first_seen).days >= STALL_AGE_DAYS and k < track["need"] / 2
            and (today - idle_since).days >= STALL_IDLE_DAYS)


def read_block(sport_dir, track):
    base = sport_dir if track.get("base") == "root" else os.path.join(sport_dir, "data")
    doc = read_json(os.path.join(base, track["summary"]))
    block = doc.get(track["stats"]) if isinstance(doc, dict) else None
    return block if isinstance(block, dict) and "units" in block else None


def summary_is_stale(sport_dir, track, now, max_age_hours):
    """True when the track's summary file has no `updated_at`, one that cannot be read, or one older than `max_age_hours`.
    Writers stamp every run, so a missing stamp means the writer did not run: stale, not skipped."""
    base = sport_dir if track.get("base") == "root" else os.path.join(sport_dir, "data")
    doc = read_json(os.path.join(base, track["summary"]))
    if not isinstance(doc, dict) or "updated_at" not in doc:
        return True
    try:
        stamp = datetime.datetime.fromisoformat(str(doc["updated_at"]))
    except ValueError:
        return True
    return stamp.tzinfo is None or now - stamp > datetime.timedelta(hours=max_age_hours)


def archive_event(ts, event, track, verdict, reason=None):
    f = verdict["final"]
    final = {key: f[key] for key in ("w", "l", "push", "void", "pending", "units")}
    final.update(roi=round(f["roi"], 4), clv=f["clv"], se=None if f["se"] is None else round(f["se"], 4))
    return {"ts": ts, "event": event, "id": track["id"], "title": track.get("title"), "rule": track.get("rule"),
            "summary": track["summary"], "stats": track["stats"], "need": track["need"], "reason": reason, "final": final,
            "roi_upper95": verdict["roi_upper95"], "first_seen": track.get("first_seen") or DEFAULT_FIRST_SEEN}


def write_lab_all(sport, sport_dir, cfg_dir, lab, arch_path, today):
    """Write lab_all.json: one record per hypothesis, covering active + retired + passed."""
    records = {}
    for ev in archive_events(arch_path):
        tid = ev["id"]
        f = ev.get("final") or {}
        k = int(f.get("w") or 0) + int(f.get("l") or 0)
        ev_type = ev["event"]
        if ev_type == "retired":
            status = "retired"
        elif ev_type == "auto_promoted":
            status = "auto_promoted"
        elif ev_type == "suspended":
            status = "suspended"
        elif ev_type == "fully_removed":
            status = "fully_removed"
        else:
            status = "passed"
        records[tid] = {
            "id": tid, "title": ev.get("title"), "rule": ev.get("rule"),
            "status": status,
            "need": ev.get("need"), "k": k,
            "units": f.get("units"), "roi": f.get("roi"), "clv": f.get("clv"),
            "first_seen": ev.get("first_seen"),
            "ready_at": ev["ts"] if ev_type == "ready" else (None if ev_type == "retired" else ev.get("ready_at")),
            "retired_at": ev["ts"] if ev_type == "retired" else None,
            "retire_reason": ev.get("reason") if ev_type == "retired" else None,
        }
    for track in lab.get("tests") or []:
        tid = track["id"]
        status = READY if track.get("status") == READY else "active"
        block = read_block(sport_dir, track)
        f = final_stats(track, block) if block else {}
        records[tid] = {
            "id": tid, "title": track.get("title"), "rule": track.get("rule"),
            "status": status, "need": track.get("need"),
            "k": f.get("k"), "units": f.get("units"), "roi": f.get("roi"), "clv": f.get("clv"),
            "first_seen": track.get("first_seen") or DEFAULT_FIRST_SEEN,
            "ready_at": track.get("ready_at"), "retired_at": None, "retire_reason": None,
        }
    out = {"sport": sport, "updated": today.isoformat(), "tests": list(records.values())}
    write_json(os.path.join(cfg_dir, "lab_all.json"), out)


def _discord_ping(url, msg):
    """POST a plain-text message to a Discord webhook. Never raises."""
    try:
        body = json.dumps({"content": msg}).encode()
        req = urllib.request.Request(
            url, data=body, method="POST",
            headers={"Content-Type": "application/json", "User-Agent": "prop-check-lab"})
        with urllib.request.urlopen(req, timeout=10):
            pass
    except Exception:
        pass


def _ping_ready(sport, ready_events):
    """Send a Discord ping for each hypothesis that just hit the pass bar. Never raises."""
    try:
        url = (os.environ.get("DISCORD_WEBHOOK_TEST", "") or
               os.environ.get("DISCORD_WEBHOOK_URL", "")).strip()
        if not url:
            return
        for ev in ready_events:
            f = ev["final"]
            k = f["w"] + f["l"]
            clv = f.get("clv")
            clv_line = (" · CLV {:+.1%}".format(clv)) if clv is not None else ""
            msg = (
                'Lab: "{title}" ({sport}) has hit the pass bar and is ready for Sharp review\n'
                "Rule: {rule}\n"
                "Result: {k} bets · {units:+.1f}u · {roi:+.1%} ROI{clv_line}\n"
                "Status: ready for Sharp review. Nothing is live; the Sharp promotes by hand."
            ).format(
                title=ev.get("title") or ev["id"],
                sport=sport.upper(),
                rule=ev.get("rule") or "",
                k=k,
                units=f["units"],
                roi=f["roi"],
                clv_line=clv_line,
            )
            _discord_ping(url, msg)
    except Exception:
        pass


def sync_pending(cfg_dir, ts, ready_tracks):
    """Make lab_promote_pending.json list exactly the tracks that are READY now (one entry per id, first-flagged `ts` kept)."""
    path = os.path.join(cfg_dir, PENDING_FILE)
    old = read_json(path, [])
    old = old if isinstance(old, list) else []
    by_id = {e["id"]: e for e in old if isinstance(e, dict) and "id" in e}
    pending = [by_id.get(t["id"]) or {
        "ts": ts, "id": t["id"], "title": t.get("title"), "rule": t.get("rule"), "ready_at": t.get("ready_at"),
        "has_rules_patch": bool((t.get("promote") or {}).get("rules_patch")),
        "note": "Ready for Sharp review. Nothing was applied; the Sharp promotes by hand."} for t in ready_tracks]
    if pending != old and (pending or os.path.exists(path)):
        write_json(path, pending)


def run(sport, root=REPO, now=None, stale=None):
    """One nightly pass. Returns the archive events written. Ids of tracks skipped for a stale summary are appended to `stale`."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    today = now.astimezone().date() if now.tzinfo else now.date()
    sport_dir = os.path.join(root, "sports", sport)
    cfg_dir = os.path.join(sport_dir, "config")
    lab_path, state_path = os.path.join(cfg_dir, "lab.json"), os.path.join(cfg_dir, "lab_state.json")
    arch_path = os.path.join(cfg_dir, "lab_retired.jsonl")
    lab = read_json(lab_path)
    if not isinstance(lab, dict) or not isinstance(lab.get("tests"), list):
        print("lab_retire: %s lab.json unreadable, nothing done" % sport)
        return []
    state = read_json(state_path, {}) or {}
    tracks_state = state.get("tracks") or {}
    already = retired_ids(arch_path)
    max_age_hours = lab.get("summary_max_age_hours")
    ts = now.isoformat(timespec="seconds")
    events, retiring, new_state, status_changed = [], [], {}, False
    for track in lab["tests"]:
        if track.get("no_auto_retire"):
            continue
        entry = tracks_state.get(track["id"], {})
        if max_age_hours and summary_is_stale(sport_dir, track, now, max_age_hours):
            print("lab_retire: %s %s summary is older than %sh, not judged" % (sport, track["id"], max_age_hours))
            new_state[track["id"]] = entry
            if stale is not None:
                stale.append(track["id"])
            continue
        block = read_block(sport_dir, track)
        if block is None:
            print("lab_retire: %s %s summary unreadable, skipped" % (sport, track["id"]))
            new_state[track["id"]] = entry
            continue
        verdict = evaluate(track, block)
        k = verdict["final"]["k"]
        changed = entry.get("k") != k
        reason = verdict["reason"] if verdict["verdict"] == "retire" else None
        if reason is None and (verdict["verdict"] != "skip" or verdict["reason"] is None) and is_stalled(track, k, entry, today):
            reason = STALLED
        streak = entry.get("fail_streak", 0) + 1 if reason else 0
        new_state[track["id"]] = {
            "fail_streak": streak, "k": k,
            "k_changed": today.isoformat() if changed else entry.get("k_changed", today.isoformat()),
        }
        if reason and streak >= STREAK_NEEDED and track["id"] not in already:
            retiring.append((track, verdict, reason))
        elif verdict["verdict"] == "ready":
            if track.get("status") != READY:
                track["status"], track["ready_at"] = READY, today.isoformat()
                events.append(archive_event(ts, "ready", track, verdict))
                status_changed = True
        elif track.get("status") == READY:
            track.pop("status")
            track.pop("ready_at", None)
            status_changed = True
            print("lab_retire: %s %s no longer passes, ready flag cleared" % (sport, track["id"]))
    for track, verdict, reason in retiring[:MAX_RETIRE_PER_RUN]:
        events.append(archive_event(ts, "retired", track, verdict, reason))
        lab["tests"].remove(track)
        new_state.pop(track["id"], None)
    if events:
        with open(arch_path, "a", encoding="utf-8", newline="\n") as fh:
            for ev in events:
                fh.write(json.dumps(ev, ensure_ascii=False, separators=(",", ":")) + "\n")
        retired_total = len(already) + sum(ev["event"] == "retired" for ev in events)
        lab["retired_count"] = retired_total
    if events or status_changed:
        lab["updated"] = today.isoformat()
        write_json(lab_path, lab)
    sync_pending(cfg_dir, ts, [t for t in lab["tests"] if t.get("status") == READY])
    _ping_ready(sport, [ev for ev in events if ev["event"] == "ready"])
    write_json(state_path, {"updated": ts, "tracks": new_state})
    try:
        write_lab_all(sport, sport_dir, cfg_dir, lab, arch_path, today)
    except Exception as e:
        print("lab_retire: lab_all.json write failed for %s: %s" % (sport, e))
    return events


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sport", required=True, choices=("nba", "nhl"))
    args = ap.parse_args(argv)
    stale = []
    for ev in run(args.sport, stale=stale):
        print("lab_retire: %s %s %s" % (args.sport, ev["event"], ev["id"]))
    if stale:
        print("lab_retire: %s STALE summaries, %d tracks not judged: %s" % (args.sport, len(stale), ", ".join(stale)), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
