"""Z50a/b NHL. Registered in HYPOTHESES.md Run 50. Usage (from sports/nhl): python -I research/code/run51/z50.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z50_results.txt"); FWD = "2026-12-16"; M = "shots"
def hold(q): return t.be(q['over'])+t.be(q['under'])-1
def band(l): return "<=2.5" if l <= 2.5 else ("3.5" if l <= 3.5 else ">=4.5")
def ci(es, a):
    g = collections.defaultdict(list)
    for e in es:
        if e["res"] in ("W","L"): g[(e["day"], e["gid"])].append(t.units(e))
    ks = list(g)
    if not ks: return None
    r = random.Random(7); v = []
    for _ in range(3000):
        s = [r.choice(ks) for _ in ks]; n = sum(len(g[k]) for k in s)
        if n: v.append(sum(sum(g[k]) for k in s)/n*100)
    v.sort(); return v[int(a/2*len(v))], v[int((1-a/2)*len(v))-1]
def rep(tag, es, a):
    g = [e for e in es if e["res"] in ("W","L")]; w = sum(e["res"]=="W" for e in g); u = sum(t.units(e) for e in g)
    c = ci(es, .10); cc = ci(es, a)
    return "%-26s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CIctrl %s" % (tag, len(g), w, len(g)-w, u,
        ("%+.1f%%" % (u/len(g)*100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-", ("[%+.1f,%+.1f]" % cc) if cc else "-")
days = t.load_days(); cells = []; best_b = []; worst_b = []
OTH = ("betmgm","betonlineag","draftkings","espnbet","fanduel","novig","pinnacle","prophetx")
OPP = {"over":"under","under":"over"}
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
        if not C or M not in (C.get("markets") or {}): continue
        hc = t.pairs(C["markets"][M]); oth = {b: t.pairs((((C.get("others") or {}).get(b)) or {}).get(M)) for b in OTH}; best = {}
        for (pid, line), q in hc.items():
            fo = t.fair(q)
            if fo is None: continue
            if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
        for pid, (_, line) in best.items():
            q = hc[(pid, line)]
            for s in ("over","under"):
                ps = [o[(pid,line)][s] for o in oth.values() if (pid,line) in o and o[(pid,line)].get(s) is not None]
                if len(ps) < 4 or q.get(s) is None: continue
                d = t.dec(q[s])
                for tag, cond, bs, lst in (("best", d > max(t.dec(p) for p in ps), s, best_b), ("worst", d < min(t.dec(p) for p in ps), OPP[s], worst_b)):
                    pr = q.get(bs)
                    if cond and pr is not None and -200 <= pr <= 200:
                        lst.append(dict(day=day,gid=gid,pid=pid,line=line,side=bs,price=pr,res=t.grade(gid,pid,M,line,bs),close_pin=None))
                        cells.append(1)
out=["NHL Z50. nights %d fwd from %s"%(len(days),FWD)]
def one(es):
    seen=set(); r=[]
    for e in es:
        k=(e["day"],e["pid"])
        if k not in seen: seen.add(k); r.append(e)
    return r
def both(tag,es,a):
    out.append(rep(tag+" disc",[e for e in es if e["day"]<FWD],a)); out.append(rep(tag+" fwd",[e for e in es if e["day"]>=FWD],a))
both("Z50a HR best price",one(best_b),.05)
both("Z50b HR worst, opp side",one(worst_b),.05)
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
