#!/usr/bin/env python3
"""Bounded, searchable activation log for specialist agents (the "spawn log"). Stdlib only, no AI calls, never committed.

  spawn_log.py add --task T --agent qa --activation-id a52c... --status done [--ref-files qa.md] [--runtime-model M --model-source harness|self_report]
                   [--tool-uses N] [--duration-ms N] [--sha SHA --verdict SHIP|NO SHIP --depth light|full]
  spawn_log.py search [--task T] [--agent A] [--activation-id I] [--sha S]
  spawn_log.py attest --activation-id I --sha SHA --verdict SHIP --depth light|full   print the QA attestation line for the PR body (needs the log entry)

Log: $HPH_SPAWN_LOG or <repo>/.claude/spawn-log.jsonl (gitignored; one line per activation; no git commits per event).
Cap 256 KB; past that the file rotates to .1 (one backup), so the total is bounded at ~512 KB.
Fields are a fixed whitelist of short values. File contents, prompts and secrets are never recorded.
runtime_model_verified stays null unless --model-source harness: the subagent saying "I am X" is a self-report and is stored as such.
"""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = Path(os.environ.get("HPH_SPAWN_LOG") or ROOT / ".claude" / "spawn-log.jsonl")
CAP = 256 * 1024
ID_RX = re.compile(r"^a[0-9a-f]{16}$")  # shape of the harness agentId
SHA_RX = re.compile(r"^[0-9a-f]{40}$")
SECRET_RX = re.compile(r"(?i)(api[_-]?key|secret|token|webhook|password|bearer|hooks\.discord|sk-[a-z0-9]{10})")
VERDICTS = ("SHIP", "NO SHIP")


def blob(agent):
    """git blob hash of the agent core = the instruction version the activation ran under."""
    p = ROOT / ".claude" / "agents" / f"{agent}.md"
    return subprocess.run(["git", "hash-object", str(p)], capture_output=True, text=True, check=True).stdout.strip() if p.exists() else None


def configured_model(agent):
    p = ROOT / ".claude" / "agents" / f"{agent}.md"
    m = re.search(r"(?m)^model:\s*(\S+)", p.read_text(encoding="utf8")) if p.exists() else None
    return m.group(1) if m else None


def rows():
    out = []
    for f in (LOG.with_name(LOG.name + ".1"), LOG):
        if f.exists():
            for ln in f.read_text(encoding="utf8").splitlines():
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
    return out


def add(a):
    if not ID_RX.match(a.activation_id):
        sys.exit("activation id must look like a harness agentId (a + 16 hex)")
    if a.sha and not SHA_RX.match(a.sha):
        sys.exit("sha must be a full 40-hex commit")
    if a.verdict and a.verdict not in VERDICTS:
        sys.exit("verdict must be SHIP or NO SHIP")
    if a.verdict and a.agent != "qa":
        sys.exit("only qa records a verdict")
    refs = []
    for r in (a.ref_files or "").split(","):
        r = r.strip()
        if r:
            if not (ROOT / ".claude" / "agent-ref" / r).exists():
                sys.exit(f"unknown ref file {r}")
            refs.append(r)
    rec = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "task": a.task, "agent": a.agent, "activation_id": a.activation_id,
        "configured_model": configured_model(a.agent),
        "runtime_model": a.runtime_model, "runtime_model_verified": (a.runtime_model if a.model_source == "harness" else None),
        "model_source": a.model_source if a.runtime_model else None,
        "instruction_version": blob(a.agent), "ref_files": refs, "status": a.status,
        "tool_uses": a.tool_uses, "duration_ms": a.duration_ms, "reviewed_sha": a.sha, "verdict": a.verdict, "depth": a.depth,
    }
    for k, v in rec.items():
        if isinstance(v, str) and (len(v) > 120 or SECRET_RX.search(v)):
            sys.exit(f"field {k} is too long or looks like a secret; not logged")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    if LOG.exists() and LOG.stat().st_size > CAP:
        os.replace(LOG, LOG.with_name(LOG.name + ".1"))
    with LOG.open("a", encoding="utf8") as f:
        f.write(json.dumps(rec, separators=(",", ":")) + "\n")
    print(json.dumps(rec))


def search(a):
    for r in rows():
        if all(getattr(a, k) is None or r.get(f) == getattr(a, k) for k, f in (("task", "task"), ("agent", "agent"), ("activation_id", "activation_id"), ("sha", "reviewed_sha"))):
            print(json.dumps(r))


def attest(a):
    hit = [r for r in rows() if r["activation_id"] == a.activation_id and r["agent"] == "qa" and r.get("reviewed_sha") == a.sha and r.get("verdict") == a.verdict and r.get("depth") == a.depth]
    if not hit:
        sys.exit("no matching qa entry in the spawn log; record it first with add")
    r = hit[-1]
    att = {"agent": "qa", "activation_id": r["activation_id"], "reviewed_sha": r["reviewed_sha"], "verdict": r["verdict"], "depth": r["depth"],
           "instruction_version": r["instruction_version"], "model_source": r["model_source"]}
    print("<!-- qa-attestation: " + json.dumps(att, separators=(",", ":")) + " -->")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("add")
    for n in ("task", "agent", "activation-id", "status"):
        x.add_argument("--" + n, required=True)
    x.add_argument("--ref-files"); x.add_argument("--runtime-model"); x.add_argument("--model-source", choices=("harness", "self_report"))
    x.add_argument("--tool-uses", type=int); x.add_argument("--duration-ms", type=int); x.add_argument("--sha"); x.add_argument("--verdict"); x.add_argument("--depth", choices=("light", "full"))
    y = s.add_parser("search")
    for n in ("task", "agent", "activation-id", "sha"):
        y.add_argument("--" + n)
    z = s.add_parser("attest")
    for n in ("activation-id", "sha", "verdict", "depth"):
        z.add_argument("--" + n, required=True)
    a = p.parse_args()
    if a.cmd == "add" and a.runtime_model and not a.model_source:
        sys.exit("--runtime-model needs --model-source harness|self_report")
    {"add": add, "search": search, "attest": attest}[a.cmd](a)


if __name__ == "__main__":
    main()
