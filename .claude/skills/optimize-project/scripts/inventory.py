#!/usr/bin/env python3
"""Read-only bounded inventory of tracked paths and instruction sizes. No file contents, network, or writes."""
import argparse
import json
import os
from pathlib import Path
import subprocess
from collections import defaultdict


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='.')
    args = parser.parse_args()
    try:
        root = Path(os.fsdecode(git(args.repo, 'rev-parse', '--show-toplevel').strip()))
        paths = git(root, 'ls-files', '-z').split(b'\0')
        head = git(root, 'rev-parse', 'HEAD').decode().strip()
        shallow = git(root, 'rev-parse', '--is-shallow-repository').decode().strip()
        dirty = bool(git(root, 'status', '--porcelain', '--untracked-files=normal'))
    except (OSError, subprocess.CalledProcessError):
        parser.exit(1, 'Git checkout unavailable; use targeted manual inventory.\n')
    groups = defaultdict(lambda: {'files': 0, 'bytes': 0})
    instructions, largest = [], []
    missing = 0
    for raw in sorted(set(paths) - {b''}):
        rel = os.fsdecode(raw)
        p = root / rel
        try:
            if p.is_symlink() or not p.is_file():
                missing += 1
                continue
            size = p.stat().st_size
        except OSError:
            missing += 1
            continue
        parts = Path(rel).parts
        group = parts[0] if len(parts) > 1 else '(root files)'
        groups[group]['files'] += 1
        groups[group]['bytes'] += size
        largest.append((size, rel))
        if p.name.upper() in {'CLAUDE.MD', 'AGENTS.MD', 'MEMORY.MD', 'SKILL.MD'} or (
            '.claude' in parts and (p.suffix.lower() == '.md' or p.name == 'settings.json')):
            instructions.append({'path': rel, 'bytes': size, 'rough_tokens_bytes_div_4': round(size / 4)})
    print(json.dumps({'head': head, 'shallow': shallow == 'true', 'dirty': dirty,
        'remote_freshness': 'not checked; verify separately', 'missing_or_nonregular_paths': missing,
        'top_groups': sorted(groups.items(), key=lambda kv: -kv[1]['bytes'])[:20],
        'largest_files': sorted(largest, reverse=True)[:15],
        'instruction_count': len(instructions), 'instruction_files_largest_40': sorted(instructions, key=lambda x: -x['bytes'])[:40],
        'note': 'Sizes are current materialized working-tree bytes, not Git history size. Token estimates are rough; loading and runtime usage not inferred.'}, indent=2))


if __name__ == '__main__':
    main()
