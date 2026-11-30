"""X37a/b (NHL, reads B->C after the amendment in HYPOTHESES.md Run 37): Hard Rock shots line moves alone -> same player's points at Hard Rock stale.
Registered in HYPOTHESES.md Run 37 before any run. Usage: python -I research/code/run37/nhl_x37.py <sports/nhl dir>"""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "nhl_x37_results.txt")
OPP = {"over": "under", "under": "over"}
SRC, TGT = "shots", "points"
FWD_FROM = "2026-11-28"


def cons(f, m, k):
    qs = []
    for b, v in (f.get("others") or {}).items():
        x = t.fair(t.pairs((v or {}).get(m)).get(k))
        if x is not None:
            qs.append(x)
    return statistics.median(qs) if len(qs) >= 3 else None


def main_line(hd, pid):
    best = None
    for (p, l), q in hd.items():
        fv = t.fair(q)
        if p != pid or fv is None:
            continue
        d = abs(fv - 0.5)
        if best is None or d < best[0]:
            best = (d, l)
    return best[1] if best else None


def build(days):
    XA, XB = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C", "D")}
            if "B" not in P or "C" not in P:
                continue
            A, C = P["B"], P["C"]
            ma, mc = A.get("markets") or {}, C.get("markets") or {}
            if SRC not in ma or SRC not in mc or TGT not in ma or TGT not in mc:
                continue
            sa, sc = t.pairs(ma[SRC]), t.pairs(mc[SRC])
            ta, tc = t.pairs(ma[TGT]), t.pairs(mc[TGT])
            seen = set()
            for k in sorted(sc):
                pid, _ = k
                if pid in seen or k not in sa:
                    continue
                fa, fc = t.fair(sa[k]), t.fair(sc[k])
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
                pa, pc = t.fair(ta[tk]), t.fair(tc[tk])
                if pa is None or pc is None or abs(pc - pa) >= 0.005:
                    continue
                seen.add(pid)
                later = [x for x in fs if x["at"] > C["at"]]
                cl = cons(later[-1], TGT, tk) if later else None
                for lst, side in ((XA, S), (XB, OPP[S])):
                    p = tc[tk][side]
                    if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX):
                        continue
                    lst.append(dict(day=day, gid=gid, pid=pid, m=TGT, line=tl, side=side, price=p,
                                    res=t.grade(gid, pid, TGT, tl, side),
                                    close_pin=t.side_p(cl, side) if cl is not None else None))
    return XA, XB


def main():
    days = t.load_days()
    XA, XB = build(days)
    out = ["X37 NHL: HR shots move >=2 pts A->C alone, same player's points at HR unchanged. Nights %d (%s..%s)." % (len(days), min(days), max(days)),
           "Forward counts only nights registered after this commit; rows dated >= %s are on disk at registration and are shown descriptively." % FWD_FROM]
    for tag, es in (("X37a follow points", XA), ("X37b fade points", XB)):
        out.append("")
        out.append(t.line(tag + " all", es))
        for s in ("over", "under"):
            out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " nights>=" + FWD_FROM, [e for e in es if e["day"] >= FWD_FROM]))
    txt = "\n".join(out)
    print(txt)
    open(OUT, "w").write(txt + "\n")


main()
