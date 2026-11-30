"""X37n-a/b (NBA): Hard Rock points line moves alone -> same player's assists at Hard Rock stale.
Registered in HYPOTHESES.md Run 37 before any run. Usage (from sports/nba): python -I research/code/run37/nba_x37.py"""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_x37_results.txt")
OPP = {"over": "under", "under": "over"}
SRC, TGT = "points", "assists"
FWD_FROM = "2026-11-28"


def cons(f, m, k):
    qs = [x for x in (ah._fo(ah._bk(f, b, m).get(k)) for b in (f.get("others") or {})) if x is not None]
    return statistics.median(qs) if len(qs) >= 3 else None


def hr(f, m):
    return ah._hr(f, m) if m in (f.get("markets") or {}) else {}


def main_line(hd, pid):
    best = None
    for (p, l), q in hd.items():
        fv = ah._fo(q)
        if p != pid or fv is None:
            continue
        d = abs(fv - 0.5)
        if best is None or d < best[0]:
            best = (d, l)
    return best[1] if best else None


def build(days, box):
    XA, XB = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f.get("read") in ("A", "B", "C", "D")}
            if "A" not in R or "C" not in R:
                continue
            A, C = R["A"], R["C"]
            sa, sc = hr(A, SRC), hr(C, SRC)
            ta, tc = hr(A, TGT), hr(C, TGT)
            seen = set()
            for k in sorted(sc):
                pid, _ = k
                if pid in seen or k not in sa:
                    continue
                fa, fc = ah._fo(sa[k]), ah._fo(sc[k])
                if fa is None or fc is None:
                    continue
                dh = fc - fa
                if dh >= 0.02:
                    S = "over"
                elif dh <= -0.02:
                    S = "under"
                else:
                    continue
                tl = main_line(tc, pid)
                if tl is None or (pid, tl) not in ta:
                    continue
                tk = (pid, tl)
                pa, pc = ah._fo(ta[tk]), ah._fo(tc[tk])
                if pa is None or pc is None or abs(pc - pa) >= 0.005:
                    continue
                seen.add(pid)
                later = [x for x in fs if x["at"] > C["at"]]
                cl = cons(later[-1], TGT, tk) if later else None
                for lst, side in ((XA, S), (XB, OPP[S])):
                    p = tc[tk][side]
                    if p is None or not (-200 <= p <= 200):
                        continue
                    lst.append(dict(day=day, gid=gid, pid=pid, m=TGT, line=tl, side=side, price=p,
                                    res=ah._grade(box, gid, pid, TGT, tl, side),
                                    close_pin=ah._side_p(cl, side) if cl is not None else None))
    return XA, XB


def main():
    days = t.load_days()
    box = ah._load_box()
    XA, XB = build(days, box)
    out = ["X37 NBA: HR points move >=2 pts A->C alone, same player's assists at HR unchanged. Nights %d (%s..%s)." % (len(days), min(days), max(days)),
           "Forward counts only nights registered after this commit; rows dated >= %s are on disk at registration and are shown descriptively." % FWD_FROM]
    for tag, es in (("X37n-a follow assists", XA), ("X37n-b fade assists", XB)):
        out.append("")
        out.append(t.line(tag + " all", es))
        for s in ("over", "under"):
            out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " nights>=" + FWD_FROM, [e for e in es if e["day"] >= FWD_FROM]))
    txt = "\n".join(out)
    print(txt)
    open(OUT, "w").write(txt + "\n")


main()
