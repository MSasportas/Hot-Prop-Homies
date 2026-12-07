"""clv_store.py: the closing-line-value files, data/clv/<slate>.jsonl (DS spec P1 section 4.4).

One row per graded-eligible pick, written by each sport's scripts/clv.py and rebuilt from the stored reads every run, so the
file is reproducible. Derived data only: the Record (data/record/) is never touched.
"""
import json
import os


def read_rows(clv_dir):
    """{pick id: clv row} over every slate file. Empty when there are none yet."""
    out = {}
    try:
        names = sorted(os.listdir(clv_dir))
    except OSError:
        return out
    for name in names:
        if not name.endswith(".jsonl"):
            continue
        with open(os.path.join(clv_dir, name), encoding="utf-8") as fh:
            for line in fh:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                out[row.get("id")] = row
    return out


def write_slate(clv_dir, slate, rows):
    """Replace one slate's file with `rows` (sorted by id). Writes only when the content changed. -> True if written."""
    os.makedirs(clv_dir, exist_ok=True)
    path = os.path.join(clv_dir, "%s.jsonl" % slate)
    text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in sorted(rows, key=lambda r: r["id"]))
    try:
        with open(path, encoding="utf-8") as fh:
            if fh.read() == text:
                return False
    except OSError:
        pass
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return True
