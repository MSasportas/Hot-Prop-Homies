"""L36a (points) and L36b (shots + Pinnacle filter): exchange consensus as the fair vs Hard Rock, NHL.
Registered in sports/nhl/research/HYPOTHESES.md (Run 39; code folder run36) before any run. LL5 (shots, forward) extended.
Usage (from sports/nhl): python -I research/code/run36/x36_exchange.py ."""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "x36_results.txt")
EXCH = ("novig", "prophetx")
FWD = "2026-11-30"

def exch_fair(f, m, k):
    qs = []
    for b in EXCH:
        q = t.fair(t.pairs(((f.get("others") or {}).get(b) or {}).get(m)).get(k))
        if q is not None: qs.append(q)
    return statistics.mean(qs) if qs else None

def pin_fair(f, m, k):
    return t.fair(t.pairs(((f.get("others") or {}).get("pinnacle") or {}).get(m)).get(k))

def close_pin(fs, C, m, k, s):
    later = [x for x in fs if x["at"] > C["at"]]
    if not later: return None
    pf = pin_fair(later[-1], m, k)
    return t.side_p(pf, s)

def build(days):
    out = {}
    for m in ("points", "shots"):
        for tag in ("", "_pinfilter"):
            out[m + tag] = []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {}
            for f in fs:
                if f.get("pull") in ("B", "C"): R[f["pull"]] = f
            for m in ("points", "shots"):
                seen = set()
                for rd in ("B", "C"):
                    if rd not in R: continue
                    F = R[rd]
                    if m not in (F.get("markets") or {}): continue
                    hr = t.pairs(F["markets"][m])
                    for k in sorted(hr):
                        pid, line = k
                        if pid in seen: continue
                        ref = exch_fair(F, m, k)
                        if ref is None: continue
                        best = None
                        for s in ("over", "under"):
                            p = hr[k].get(s)
                            if p is None or not (-200 <= p <= 200): continue
                            ev = t.side_p(ref, s) * t.dec(p) - 1
                            if ev >= 0.02 and (best is None or ev > best[0]): best = (ev, s)
                        if not best: continue
                        ev, s = best; seen.add(pid)
                        price = hr[k][s]
                        row = dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=price,
                                   res=t.grade(gid, pid, m, line, s), close_pin=close_pin(fs, F, m, k, s))
                        out[m].append(row)
                        pf = t.side_p(pin_fair(F, m, k), s)
                        if pf is not None and pf >= 1 / t.dec(price):
                            out[m + "_pinfilter"].append(row)
    return out

def main():
    days = t.load_days(); X = build(days)
    out = ["NHL X36 (exchange fair). Nights %d (%s..%s). Forward from %s." % (len(days), min(days), max(days), FWD)]
    for tag, key in (("L36a points (reads B/C)", "points"), ("L36b shots + Pinnacle filter", "shots_pinfilter"),
                     ("ref LL5 shots (no Pinnacle filter)", "shots")):
        es = X[key]
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")

main()
