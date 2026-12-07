"""lab_retire.py: retire dead Lab tests on their own and flag passing ones for the Sharp (research/lab-retirement-spec.md;
DS spec P1 section 2: the fast gate, Matt 2026-12-07 "aggressive when a rule looks good").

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

import pc_stats

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

Z_FULL = 1.645              # one-sided 95%
Z_EARLY = 2.33              # one-sided 99%
MIN_K = 30                  # fewer graded bets than this is never judged
PENDING_MAX = 0.25          # skip a run while more than this share of graded bets is still open
VOID_MAX = 0.5              # voids above this share of graded bets is a data-quality problem, not a verdict
STREAK_NEEDED = 2           # consecutive nightly fails before a retirement
MAX_RETIRE_PER_RUN = 5
DEFAULT_VAR0_PER_BET = 0.91     # decimal - 1 of a -110 bet: the null variance per bet when a summary carries no `var0`
CAP_MULT = 2                # a track still undecided at this many times `need` is retired
STALL_AGE_DAYS = 45
STALL_IDLE_DAYS = 21
DEFAULT_FIRST_SEEN = "2026-11-12"     # the Lab config date: tracks without first_seen started then
READY = "ready_for_sharp"
PENDING_FILE = "lab_promote_pending.json"

NOTE_EXPLORATORY = "exploratory, not independently validated"
NOTE_NO_CLOSE = "exploratory, no closing-line data yet"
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


def block_nights(block):
    """Distinct nights with a graded bet, when the summary lists its bets with dates; else None."""
    bets = block.get("bets")
    if isinstance(bets, list) and bets and all(isinstance(b, dict) and b.get("date") for b in bets):
        return len({b["date"] for b in bets})
    n = block.get("nights")
    return n if isinstance(n, int) else None


def block_var0(block, k):
    """Null variance of the units: sum of (decimal - 1) over graded bets. Exact when the exporter wrote `var0`; else k x the
    -110 value. -> (var0, "exact"|"approx")"""
    v = block.get("var0")
    if isinstance(v, (int, float)) and v > 0:
        return float(v), "exact"
    return k * DEFAULT_VAR0_PER_BET, "approx"


def block_clv_close(block):
    """The true-close CLV block {n, mean, sd, src} (EV per 1u vs the de-vigged closing line), or None when there is none."""
    c = block.get("clv_close")
    if isinstance(c, dict) and isinstance(c.get("mean"), (int, float)) and int(c.get("n") or 0) > 0:
        return c
    return None


def final_stats(track, block, nights_seen=0):
    """Graded-bet numbers for a track. A fade track (a pass means the bet side loses) is mirrored: units flip, the exporter
    writes `clv_close` already computed from the faded side's price. `clv` is the true-close CLV mean only: the read-time
    consensus CLV a summary may carry (`clv`, `clv_flags`) is circular (our signal IS the consensus) and counts for nothing."""
    w, l = int(block.get("w") or 0), int(block.get("l") or 0)
    k = w + l
    sign = -1 if track.get("direction") == "fade" else 1
    units = sign * float(block.get("units") or 0)
    var0, var0_src = block_var0(block, k)
    close = block_clv_close(block)
    m = int(close["n"]) if close else 0
    nights = block_nights(block)
    return {"w": w, "l": l, "push": int(block.get("push") or 0), "void": int(block.get("void") or 0),
            "pending": int(block.get("pending") or 0), "units": round(units, 2), "k": k,
            "roi": units / k if k else 0.0, "se": 1 / math.sqrt(k) if k else None,
            "var0": var0, "var0_src": var0_src, "z_roi": units / math.sqrt(var0) if var0 else 0.0,
            "nights": max(nights or 0, nights_seen), "m": m, "cover": m / k if k else 0.0,
            "clv": close["mean"] if close else None, "clv_sd": close.get("sd") if close else None,
            "clv_src": close.get("src") if close else None}


def fast_gate(track, f, gate, k_active):
    """The READY test (DS spec P1 2.2 + CEO transition). -> {pass, reasons, mode, t_clv, t_req, z_roi, K}.
    Full bar: >= min_k bets on >= min_nights nights, units > 0, enough true closes, mean CLV >= clv_min_mean and
    t_clv >= t_req. Until a track has `clv_min_m` true closes ("transition"): units > 0, z_roi >= t_req and ROI >=
    transition_min_roi, tagged "exploratory, no closing-line data yet". A closing line read at read time never counts."""
    k = f["k"]
    t_req = pc_stats.t_required(k_active, gate, k)
    out = {"pass": False, "reasons": [], "mode": None, "t_clv": None, "t_req": round(t_req, 4),
           "z_roi": round(f["z_roi"], 4), "K": k_active}
    bad = out["reasons"]
    if track.get("filter"):
        bad.append("filter_track")          # a skip-filter, not a bet rule: the Sharp decides filters by hand
    if k < gate["min_k"]:
        bad.append("min_k")
    if f["nights"] < gate["min_nights"]:
        bad.append("min_nights")
    if not (f["units"] > 0 and f["z_roi"] >= gate["roi_z_min"]):
        bad.append("units")
    if f["m"] >= gate["clv_min_m"]:
        out["mode"] = "full"
        sd = min(max(f["clv_sd"] or gate["clv_sd_default"], gate["clv_sd_floor"]), gate["clv_sd_cap"])
        out["t_clv"] = round(f["clv"] / (sd / math.sqrt(f["m"])), 4)
        if f["cover"] < gate["clv_min_cover"]:
            bad.append("cover")
        if f["clv"] < gate["clv_min_mean"]:
            bad.append("clv_mean")
        if out["t_clv"] < t_req:
            bad.append("t_clv")
    else:
        out["mode"] = "no_close_data"
        if f["z_roi"] < t_req:
            bad.append("z_roi")
        if f["roi"] < gate["transition_min_roi"]:
            bad.append("roi")
    out["pass"] = not bad
    return out


def evaluate(track, block, gate, k_active=1, check_ready=True, nights_seen=0):
    """One night's verdict for a track: {"verdict": retire|ready|keep|skip, "reason", "final", "roi_upper95", "gate"}.
    `retire` here is the single-night condition; run() applies the two-night streak. READY is only judged when `check_ready`
    (the track is READY now, or has crossed a new look)."""
    f = final_stats(track, block, nights_seen)
    k, need = f["k"], track["need"]
    out = {"verdict": "skip", "reason": None, "final": f, "roi_upper95": None, "gate": None}
    if k < MIN_K:
        return out
    if f["pending"] > PENDING_MAX * k:
        out["reason"] = "pending"
        return out
    if f["void"] > VOID_MAX * k:
        out["reason"] = "data_quality"
        return out
    out["roi_upper95"] = round(f["roi"] + Z_FULL * f["se"], 4)
    clv_ok_to_retire = f["clv"] is None or f["clv"] <= 0
    if k >= need and f["roi"] + Z_FULL * f["se"] < 0 and clv_ok_to_retire:
        return dict(out, verdict="retire", reason=FAIL_FULL)
    if k >= max(MIN_K, math.ceil(need / 2)) and f["roi"] + Z_EARLY * f["se"] < 0 and clv_ok_to_retire:
        return dict(out, verdict="retire", reason=FAIL_EARLY)
    if check_ready or k >= CAP_MULT * need:
        out["gate"] = fast_gate(track, f, gate, k_active)
        if out["gate"]["pass"]:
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


def archive_event(ts, event, track, verdict, reason=None, note=None):
    f = verdict["final"]
    final = {key: f[key] for key in ("w", "l", "push", "void", "pending", "units")}
    final.update(roi=round(f["roi"], 4), clv=f["clv"], se=None if f["se"] is None else round(f["se"], 4),
                 z_roi=round(f["z_roi"], 4), nights=f["nights"], clv_m=f["m"])
    return {"ts": ts, "event": event, "id": track["id"], "title": track.get("title"), "rule": track.get("rule"),
            "summary": track["summary"], "stats": track["stats"], "need": track["need"], "reason": reason, "note": note, "final": final,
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
            clv_line = (" · beat the closing line by {:+.1%} on {} bets".format(clv, f["clv_m"])) if clv is not None else ""
            msg = (
                'Lab: "{title}" ({sport}) looks good and is ready for Sharp review\n'
                "Rule: {rule}\n"
                "Result: {k} bets over {nights} nights · {units:+.1f}u · {roi:+.1%} ROI{clv_line}\n"
                "Status: {note}. Nothing is live; the Sharp promotes by hand."
            ).format(
                title=ev.get("title") or ev["id"],
                sport=sport.upper(),
                rule=ev.get("rule") or "",
                k=k,
                nights=f["nights"],
                units=f["units"],
                roi=f["roi"],
                clv_line=clv_line,
                note=ev["note"],
            )
            _discord_ping(url, msg)
    except Exception:
        pass


def promotion_note(gate, verdict):
    """How the Sharp should read a READY flag: always exploratory; tagged again while there is no closing-line data."""
    if verdict["gate"]["mode"] == "no_close_data":
        return NOTE_NO_CLOSE
    return NOTE_EXPLORATORY


def pending_entry(ts, track, verdict, note):
    f, g = verdict["final"], verdict["gate"]
    return {"ts": ts, "id": track["id"], "title": track.get("title"), "rule": track.get("rule"), "ready_at": track.get("ready_at"),
            "has_rules_patch": bool((track.get("promote") or {}).get("rules_patch")),
            "k": f["k"], "nights": f["nights"], "units": f["units"], "roi": round(f["roi"], 4), "z_roi": g["z_roi"],
            "clv_mean": None if f["clv"] is None else round(f["clv"], 4), "clv_m": f["m"], "t_clv": g["t_clv"],
            "t_req": g["t_req"], "K": g["K"], "src": f["clv_src"], "mode": g["mode"], "note": note,
            "next": "Ready for Sharp review. Nothing was applied; the Sharp promotes by hand."}


def sync_pending(cfg_dir, ts, ready, held=()):
    """Make lab_promote_pending.json list exactly the tracks that are READY now (one entry per id, first-flagged `ts` kept,
    the numbers refreshed). ready: [(track, verdict, note)]. A READY track that was not judged tonight (stale or unreadable
    summary) keeps its last entry: `held` ids."""
    path = os.path.join(cfg_dir, PENDING_FILE)
    old = read_json(path, [])
    old = old if isinstance(old, list) else []
    by_id = {e["id"]: e for e in old if isinstance(e, dict) and "id" in e}
    pending = []
    for track, verdict, note in ready:
        entry = pending_entry(ts, track, verdict, note)
        entry["ts"] = (by_id.get(track["id"]) or entry)["ts"]
        pending.append(entry)
    pending += [by_id[i] for i in held if i in by_id]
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
    if not isinstance(lab, dict) or not isinstance(lab.get("tests"), list) or not isinstance(lab.get("gate"), dict):
        print("lab_retire: %s lab.json unreadable or has no gate block, nothing done" % sport)
        return []
    gate = lab["gate"]
    state = read_json(state_path, {}) or {}
    tracks_state = state.get("tracks") or {}
    already = retired_ids(arch_path)
    max_age_hours = lab.get("summary_max_age_hours")
    ts = now.isoformat(timespec="seconds")
    events, retiring, new_state, status_changed, ready_now, held = [], [], {}, False, [], []
    blocks = {t["id"]: read_block(sport_dir, t) for t in lab["tests"]}
    k_active = max(1, sum(1 for b in blocks.values() if b and int(b.get("w") or 0) + int(b.get("l") or 0) >= gate["k_active_min_bets"]))
    for track in lab["tests"]:
        if track.get("no_auto_retire"):
            continue
        entry = tracks_state.get(track["id"], {})
        if max_age_hours and summary_is_stale(sport_dir, track, now, max_age_hours):
            print("lab_retire: %s %s summary is older than %sh, not judged" % (sport, track["id"], max_age_hours))
            new_state[track["id"]] = entry
            held.append(track["id"])
            if stale is not None:
                stale.append(track["id"])
            continue
        block = blocks[track["id"]]
        if block is None:
            print("lab_retire: %s %s summary unreadable, skipped" % (sport, track["id"]))
            new_state[track["id"]] = entry
            held.append(track["id"])
            continue
        k_now = int(block.get("w") or 0) + int(block.get("l") or 0)
        look = pc_stats.last_look(k_now, gate)
        grew_on_a_new_day = entry.get("k") is not None and k_now > entry["k"] and entry.get("k_changed") != today.isoformat()
        nights_seen = int(entry.get("nights_seen") or 0) + (1 if grew_on_a_new_day else 0)
        check_ready = track.get("status") == READY or look != entry.get("look")
        verdict = evaluate(track, block, gate, k_active, check_ready, nights_seen)
        k = verdict["final"]["k"]
        changed = entry.get("k") != k
        reason = verdict["reason"] if verdict["verdict"] == "retire" else None
        if reason is None and (verdict["verdict"] != "skip" or verdict["reason"] is None) and is_stalled(track, k, entry, today):
            reason = STALLED
        streak = entry.get("fail_streak", 0) + 1 if reason else 0
        new_state[track["id"]] = {
            "fail_streak": streak, "k": k, "nights_seen": nights_seen,
            "look": look if check_ready else entry.get("look"),
            "k_changed": today.isoformat() if changed else entry.get("k_changed", today.isoformat()),
        }
        if reason and streak >= STREAK_NEEDED and track["id"] not in already:
            retiring.append((track, verdict, reason))
        elif verdict["verdict"] == "ready":
            note = promotion_note(gate, verdict)
            ready_now.append((track, verdict, note))
            if track.get("status") != READY:
                track["status"], track["ready_at"] = READY, today.isoformat()
                events.append(archive_event(ts, "ready", track, verdict, note=note))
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
    sync_pending(cfg_dir, ts, [r for r in ready_now if r[0] in lab["tests"]], held)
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
