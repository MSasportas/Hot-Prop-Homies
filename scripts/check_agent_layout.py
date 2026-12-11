#!/usr/bin/env python3
"""Deterministic check of the agent layout: a small core in .claude/agents/<name>.md, on-demand detail in .claude/agent-ref/.

  python scripts/check_agent_layout.py              structure, registration, size and reference checks
  python scripts/check_agent_layout.py --base REF   also proves nothing was lost versus the single-file agents at git REF
                                                   (every old section is byte-identical in the core or a ref file, except EDITED ones)
Exit 0 = pass. Stdlib only. Also run by sports/nhl/tests/test_agent_layout.py.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AG, REF = ROOT / ".claude" / "agents", ROOT / ".claude" / "agent-ref"
# name -> (model, core cap in bytes). The core is loaded on every activation, so it must not grow back.
AGENTS = {
    "brand-strategist": ("sonnet", 6144), "data-scientist": ("sonnet", 16384), "engineer": ("claude-sonnet-5-5", 20480),
    "nba-sharp": ("sonnet", 8192), "nhl-sharp": ("sonnet", 8192), "qa": ("claude-sonnet-5-5", 20480),
    "researcher": ("haiku", 16384), "ux-expert": ("sonnet", 12288),
}
SHARPS = ("nba-sharp", "nhl-sharp")
# Sections whose text was corrected on purpose in the restructure (stale refs, conflicts with CLAUDE.md or Matt's decisions).
EDITED = {("data-scientist", "## Sample gate rules"), ("researcher", "## Daily routine"), ("qa", "## 41."), ("qa", "## Sign-off Format"),
          ("nhl-sharp", "## Current rules"), ("nba-sharp", "## Current rules"), ("nhl-sharp", "## Rule change gate"),
          ("nba-sharp", "## Rule change gate"), ("nba-sharp", "## Open items"), ("qa", "## 6."), ("qa", "## Key Files"), ("nhl-sharp", "## Scope limits"),
          ("nba-sharp", "## Scope limits"), ("nba-sharp", "## Authority"), ("data-scientist", "## Authority"), ("data-scientist", "## Scope limits"), ("researcher", "## Key files"), ("nba-sharp", "## Identity"), ("researcher", "## Authority"), ("researcher", "## Scope limits"), ("engineer", "## Scope Limits"), ("brand-strategist", "## Context"), ("brand-strategist", "## Files to read")}
MUST_CONTAIN = {"nba-sharp": ["decided 2026-11-03"], "researcher": ["Anything else (code, scripts, workflows, pages) is committed only by the Engineer", "lab.json"], "data-scientist": ["lab.json", "leash.json"], "qa": ["NO SHIP", "Non-negotiable gates"], "nhl-sharp": ["08-rule-log.md"], "engineer": ["Never merge"], "ux-expert": ["Specs only"], "data-scientist": ["Do not edit or commit code"]}


def split(t):
    p = re.split(r"(?m)^(?=## )", t)
    return p[0], p[1:]


def head(s):
    return s.split("\n", 1)[0]


def norm(s):
    return s.rstrip("\n")


def snorm(s):
    return s.replace("NHL", "{SPORT}").replace("NBA", "{SPORT}")


def read(p):
    return p.read_bytes().decode("utf8")


def check(base=None):
    errs = []
    files = sorted(p.stem for p in AG.glob("*.md"))
    if files != sorted(AGENTS):
        errs.append(f"agents {files} != registered {sorted(AGENTS)}")
    for n, (model, cap) in AGENTS.items():
        p = AG / f"{n}.md"
        if not p.exists():
            continue
        raw = p.read_bytes()
        t = raw.decode("utf8")
        if raw.startswith(b"\xef\xbb\xbf"):
            errs.append(f"{n}: UTF-8 BOM")
        fm = re.match(r"---\n(.*?)\n---\n", t, re.S)
        meta = dict(re.findall(r"(?m)^(\w+): ?(.*)$", fm.group(1))) if fm else {}
        if meta.get("name") != n:
            errs.append(f"{n}: frontmatter name {meta.get('name')!r}")
        if meta.get("model") != model:
            errs.append(f"{n}: model {meta.get('model')!r}, expected {model!r}")
        if not meta.get("description"):
            errs.append(f"{n}: no description")
        if len(raw) > cap:
            errs.append(f"{n}: core is {len(raw)} B, cap {cap} B; move detail into .claude/agent-ref/{n}.md")
        for s in MUST_CONTAIN.get(n, []):
            if s not in t:
                errs.append(f"{n}: core lost mandatory text {s!r}")
        refs = set(re.findall(r"`(\.claude/agent-ref/[\w\-.]+\.md)`", t))
        has_ref = (REF / f"{n}.md").exists()
        if has_ref and f".claude/agent-ref/{n}.md" not in refs:
            errs.append(f"{n}: core does not point at its ref file")
        for r in refs:
            if not (ROOT / r).exists():
                errs.append(f"{n}: points at missing {r}")
        # every ref section is named in the core's index
        for r in [f"{n}.md"] + (["sharp-common.md"] if n in SHARPS else []):
            if (REF / r).exists():
                for s in split(read(REF / r))[1]:
                    h = head(s).lstrip("# ").strip()
                    if h.startswith("Historical rules snapshot"):
                        continue
                    if h.split(" (")[0].split(":")[0] not in t:
                        errs.append(f"{n}: ref section '{h}' ({r}) is not named in the core index")
    extra = {p.name for p in REF.glob("*")} - {f"{n}.md" for n in AGENTS} - {"sharp-common.md"}
    if extra:
        errs.append(f"unexpected files in agent-ref: {sorted(extra)}")
    if base:
        errs += check_base(base)
    return errs


def check_base(ref):
    errs = []
    for n in AGENTS:
        old = subprocess.check_output(["git", "show", f"{ref}:.claude/agents/{n}.md"], cwd=ROOT).decode("utf8").lstrip("﻿")
        _, osecs = split(old)
        new = {}
        for src in [AG / f"{n}.md", REF / f"{n}.md"]:
            if src.exists():
                for s in split(read(src))[1]:
                    new.setdefault(norm(s), []).append(s)
        common = [norm(s) for s in split(read(REF / "sharp-common.md"))[1]] if n in SHARPS else []
        sport = n[:3].upper()
        for s in osecs:
            h = head(s)
            pre = [e[1] for e in EDITED if e[0] == n and h.startswith(e[1])]
            if pre:
                if not any(head(k).startswith(pre[0]) or head(k).startswith("## Historical rules snapshot") and pre[0] == "## Current rules" for k in new):
                    errs.append(f"{n}: edited section '{h}' missing")
                continue
            if norm(s) in new:
                continue
            if n in SHARPS and snorm(norm(s)) in common:
                continue
            errs.append(f"{n}: section '{h}' was lost or changed")
    return errs


if __name__ == "__main__":
    b = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else None
    e = check(b)
    print("\n".join(e) if e else "agent layout OK")
    sys.exit(1 if e else 0)
