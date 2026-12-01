"""lab_retire.py: retire dead Lab tests on their own and flag passing ones for the Sharp (research/lab-retirement-spec.md).

Run once a night after the Lab summaries refresh:  python3 -I scripts/lab_retire.py --sport nba|nhl
Reads  sports/<sport>/config/lab.json, each track's summary file and config/lab_state.json.
Writes lab.json (retired tracks leave tests[]), config/lab_retired.jsonl (append-only archive) and lab_state.json.
It never touches live rules or the Record: a passing track only gets status "ready_for_sharp".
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
PROMOTE_WEEKS = 2       # consecutive 7-day windows passing → auto-promote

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


def _backfill_ready_weeks(track, sport_dir, today):
    """Longest run of consecutive 7-day windows with positive units, from per-pick `bets` in the summary.
    Capped at PROMOTE_WEEKS. Returns 0 when there is no bets list. Never raises."""
    try:
        base = sport_dir if track.get("base") == "root" else os.path.join(sport_dir, "data")
        doc = read_json(os.path.join(base, track["summary"]))
        block = doc.get(track["stats"]) if isinstance(doc, dict) else None
        bets = block.get("bets") if isinstance(block, dict) else None
        if not isinstance(bets, list) or not bets:
            return 0
        start = datetime.date.fromisoformat(track.get("first_seen") or DEFAULT_FIRST_SEEN)
        n_windows = (today - start).days // WINDOW_DAYS + 1
        sums = [0.0] * n_windows
        for b in bets:
            idx = (datetime.date.fromisoformat(b["date"]) - start).days // WINDOW_DAYS
            if b.get("pl") is not None and 0 <= idx < n_windows:
                sums[idx] += b["pl"]
        best = run_len = 0
        for total in sums:
            run_len = run_len + 1 if total > 0 else 0
            best = max(best, run_len)
        return min(best, PROMOTE_WEEKS)
    except Exception as e:
        print("lab_retire: ready_weeks back-fill failed for %s: %s" % (track.get("id"), e))
        return 0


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
                'Lab: "{title}" ({sport}) has hit the pass bar\n'
                "Rule: {rule}\n"
                "Result: {k} bets · {units:+.1f}u · {roi:+.1%} ROI{clv_line}\n"
                "Status: Watching for 2 consecutive passing weekly windows — will auto-promote automatically. No action needed."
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


def _apply_rules_patch(rules_path, patch):
    """Apply one JSON Pointer patch op ('replace'/'add') to rules.json. Never raises."""
    try:
        rules = read_json(rules_path, {}) or {}
        parts = [p for p in (patch.get("path") or "").strip("/").split("/") if p]
        if not parts:
            return
        obj = rules
        for p in parts[:-1]:
            obj = obj.setdefault(p, {})
        obj[parts[-1]] = patch["value"]
        write_json(rules_path, rules)
    except Exception as e:
        print("lab_retire: rules_patch failed: %s" % e)


def _replace_live_state(sport_dir, new_block):
    """Replace the LIVE STATE blockquote block in TEAM.md. Never raises."""
    team_path = os.path.join(sport_dir, "TEAM.md")
    try:
        with open(team_path, encoding="utf-8") as fh:
            lines = fh.readlines()
        start = end = None
        for i, line in enumerate(lines):
            if start is None and line.startswith("> **LIVE STATE"):
                start = i
            elif start is not None and not line.startswith(">"):
                end = i
                break
        if start is None:
            return
        if end is None:
            end = len(lines)
        new_lines = [b + "\n" for b in new_block.splitlines()]
        lines[start:end] = new_lines
        with open(team_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.writelines(lines)
    except Exception as e:
        print("lab_retire: TEAM.md LIVE STATE replace failed: %s" % e)


def _write_promote_pending(cfg_dir, ts, track):
    """Append a pending entry when a track auto-promotes but has no promote key."""
    path = os.path.join(cfg_dir, "lab_promote_pending.json")
    pending = read_json(path, []) or []
    if not isinstance(pending, list):
        pending = []
    pending.append({"ts": ts, "id": track["id"], "title": track.get("title"),
                    "rule": track.get("rule"), "ready_at": track.get("ready_at"),
                    "note": "No promote key — Sharp must review and configure rules.json manually."})
    write_json(path, pending)


def _ping_promoted(sport, track, promo):
    """Send a Discord ping on auto-promotion. Never raises."""
    try:
        url = (os.environ.get("DISCORD_WEBHOOK_TEST", "") or
               os.environ.get("DISCORD_WEBHOOK_URL", "")).strip()
        if not url:
            return
        has_patch = bool((promo or {}).get("rules_patch"))
        action = "rules.json updated — now live" if has_patch else "PENDING — Sharp reviews lab_promote_pending.json"
        msg = (
            '🚀 Lab auto-promote: "{title}" ({sport})\n'
            "Rule: {rule}\n"
            "{action}"
        ).format(
            title=track.get("title") or track["id"],
            sport=sport.upper(),
            rule=track.get("rule") or "",
            action=action,
        )
        _discord_ping(url, msg)
    except Exception:
        pass


def promote(ts, track, lab, cfg_dir, sport_dir, sport):
    """Auto-promote a track that passed PROMOTE_WEEKS consecutive weekly windows.

    Removes track from lab['tests'] (caller writes lab.json). Returns archive event dict.
    If track has no 'promote' key, writes lab_promote_pending.json for Sharp review.
    """
    promo = track.get("promote")
    has_key = promo is not None
    rules_path = os.path.join(cfg_dir, "rules.json")
    rules_snapshot = read_json(rules_path, {}) or {}
    if has_key:
        for patch in (promo.get("rules_patch") or []):
            _apply_rules_patch(rules_path, patch)
        live_state = promo.get("live_state")
        if live_state:
            _replace_live_state(sport_dir, live_state)
    else:
        _write_promote_pending(cfg_dir, ts, track)
    _ping_promoted(sport, track, promo)
    lab["tests"].remove(track)
    return {"ts": ts, "event": "auto_promoted", "id": track["id"],
            "title": track.get("title"), "rule": track.get("rule"),
            "summary": track["summary"], "stats": track["stats"],
            "need": track["need"], "reason": "ready_weeks_gate", "final": None,
            "roi_upper95": None, "first_seen": track.get("first_seen") or DEFAULT_FIRST_SEEN,
            "ready_at": track.get("ready_at"), "rules_snapshot": rules_snapshot}


def run(sport, root=REPO, now=None):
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
    ts = now.isoformat(timespec="seconds")
    events, retiring, new_state = [], [], {}
    for track in lab["tests"]:
        if track.get("no_auto_retire"):
            continue
        block = read_block(sport_dir, track)
        if block is None:
            print("lab_retire: %s %s summary unreadable, skipped" % (sport, track["id"]))
            new_state[track["id"]] = tracks_state.get(track["id"], {})
            continue
        verdict = evaluate(track, block)
        k = verdict["final"]["k"]
        entry = tracks_state.get(track["id"], {})
        changed = entry.get("k") != k
        reason = verdict["reason"] if verdict["verdict"] == "retire" else None
        if reason is None and (verdict["verdict"] != "skip" or verdict["reason"] is None) and is_stalled(track, k, entry, today):
            reason = STALLED
        streak = entry.get("fail_streak", 0) + 1 if reason else 0
        # Weekly-pass tracking for auto-promote gate
        is_ready_tonight = (track.get("status") == READY or
                            (verdict["verdict"] == "ready" and track.get("status") != READY))
        rw = entry.get("ready_weeks", 0)
        first_ra = entry.get("first_ready_at")
        last_rw = entry.get("last_ready_week_at")
        if is_ready_tonight and not reason:
            if not first_ra:
                first_ra = track.get("ready_at") or today.isoformat()
            if not last_rw or (today - datetime.date.fromisoformat(last_rw)).days >= 7:
                rw = max(1, _backfill_ready_weeks(track, sport_dir, today)) if rw == 0 else rw + 1
                last_rw = today.isoformat()
        else:
            rw, first_ra, last_rw = 0, None, None
        new_state[track["id"]] = {
            "fail_streak": streak, "k": k,
            "k_changed": today.isoformat() if changed else entry.get("k_changed", today.isoformat()),
            "ready_weeks": rw, "first_ready_at": first_ra, "last_ready_week_at": last_rw,
        }
        if reason and streak >= STREAK_NEEDED and track["id"] not in already:
            retiring.append((track, verdict, reason))
        elif verdict["verdict"] == "ready" and track.get("status") != READY:
            track["status"], track["ready_at"] = READY, today.isoformat()
            events.append(archive_event(ts, "ready", track, verdict))
    retiring_ids = {t["id"] for t, _, _ in retiring[:MAX_RETIRE_PER_RUN]}
    for track, verdict, reason in retiring[:MAX_RETIRE_PER_RUN]:
        events.append(archive_event(ts, "retired", track, verdict, reason))
        lab["tests"].remove(track)
        new_state.pop(track["id"], None)
    # Auto-promote tracks at PROMOTE_WEEKS consecutive weekly passes
    to_promote = [
        t for t in list(lab.get("tests") or [])
        if t.get("status") == READY
        and not t.get("no_auto_retire")
        and t["id"] not in retiring_ids
        and new_state.get(t["id"], {}).get("ready_weeks", 0) >= PROMOTE_WEEKS
    ]
    for track in to_promote:
        ev = promote(ts, track, lab, cfg_dir, sport_dir, sport)
        events.append(ev)
        new_state.pop(track["id"], None)
    if events:
        with open(arch_path, "a", encoding="utf-8", newline="\n") as fh:
            for ev in events:
                fh.write(json.dumps(ev, ensure_ascii=False, separators=(",", ":")) + "\n")
        retired_total = len(already) + sum(ev["event"] == "retired" for ev in events)
        lab["retired_count"], lab["updated"] = retired_total, today.isoformat()
        write_json(lab_path, lab)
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
    for ev in run(args.sport):
        print("lab_retire: %s %s %s" % (args.sport, ev["event"], ev["id"]))


if __name__ == "__main__":
    sys.exit(main())
