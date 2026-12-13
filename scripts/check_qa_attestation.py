#!/usr/bin/env python3
"""QA gate: a PR may merge only with a QA attestation tied to its exact head commit. Stdlib only, no AI calls.

  check_qa_attestation.py --head SHA --body-file F --files-file F [--agent-file .claude/agents/qa.md] [--base-blob HASH]
Exit 0 = pass. The attestation is a line in the PR body:
  <!-- qa-attestation: {"agent":"qa","activation_id":"a...","reviewed_sha":"<40hex>","verdict":"SHIP","depth":"full","instruction_version":"<blob>"} -->
EVERY PR needs the attestation (no PR type bypasses QA). Passes when the body carries a QA attestation whose
reviewed_sha equals the PR head, verdict is SHIP, activation_id has the harness agentId shape, and instruction_version is
the qa core's git blob at head or base, and depth is "light" or "full" ("light" only if every changed file is under docs/ or ideas/).
Any push after QA invalidates it (sha no longer matches).
LIMIT: this proves the verdict is bound to the exact commit and carries an activation id. It cannot prove the id is real; that
evidence is the harness agentId in the session's tool result, kept in the spawn log (scripts/spawn_log.py).
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

DOCS_ONLY = re.compile(r"^(docs|ideas)/")
ATT = re.compile(r"<!--\s*qa-attestation:\s*(\{.*?\})\s*-->", re.S)


def verdict(head, body, files, versions):
    ms = ATT.findall(body)
    if not ms:
        return False, "no qa-attestation in the PR body: QA has not signed off on this change"
    try:
        a = json.loads(ms[-1])
    except ValueError:
        return False, "qa-attestation is not valid JSON"
    if a.get("agent") != "qa":
        return False, "attestation agent must be qa"
    if not re.fullmatch(r"a[0-9a-f]{16}", str(a.get("activation_id", ""))):
        return False, "attestation lacks a harness-shaped activation_id (role simulation leaves none)"
    if a.get("reviewed_sha") != head:
        return False, f"QA reviewed {str(a.get('reviewed_sha'))[:10]} but PR head is {head[:10]}: re-run QA on the current head"
    if a.get("verdict") != "SHIP":
        return False, f"QA verdict is {a.get('verdict')}"
    docs_only = bool(files) and all(DOCS_ONLY.match(f) for f in files)
    if a.get("depth") not in ("light", "full"):
        return False, 'attestation needs depth "light" or "full"'
    if a["depth"] == "light" and not docs_only:
        return False, "light QA is only allowed when every changed file is under docs/ or ideas/; this PR needs full QA"
    if a.get("instruction_version") not in versions:
        return False, "instruction_version is not the current qa core (head or base)"
    return True, f"QA SHIP ({a['depth']}) on {head[:10]} by activation {a['activation_id']}"


def blob(args):
    out = set()
    p = Path(args.agent_file)
    if p.exists():
        out.add(subprocess.run(["git", "hash-object", str(p)], capture_output=True, text=True, check=True).stdout.strip())
    if args.base_blob:
        out.add(args.base_blob)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--head", required=True); ap.add_argument("--body-file", required=True); ap.add_argument("--files-file", required=True)
    ap.add_argument("--agent-file", default=".claude/agents/qa.md"); ap.add_argument("--base-blob")
    a = ap.parse_args()
    files = [l.strip() for l in Path(a.files_file).read_text().splitlines() if l.strip()]
    ok, msg = verdict(a.head, Path(a.body_file).read_text(encoding="utf8"), files, blob(a))
    print(("PASS: " if ok else "FAIL: ") + msg)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
