"""Z51a/b NHL. Registered in HYPOTHESES.md Run 52. Usage (from sports/nhl): python -I research/code/run52/z51.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z51_results.txt"); FWD = "2026-12-20"; M = "shots"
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
days = t.load_days(); A = []; B = []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
        if not C or M not in (C.get("markets") or {}): continue
        hc = t.pairs(C["markets"][M]); pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M))
        def main(d):
            b = {}
            for (pid, line), q in d.items():
                fo = t.fair(q)
                if fo is not None and (pid not in b or abs(fo-.5) < b[pid][0]): b[pid] = (abs(fo-.5), line)
            return {p: v[1] for p, v in b.items()}
        hm, pm = main(hc), main(pin)
        for pid, hl in hm.items():
            if pid not in pm or hl == pm[pid]: continue
            s_, lst = ("over", A) if hl < pm[pid] else ("under", B)
            pr = hc[(pid, hl)].get(s_)
            if pr is not None and -200 <= pr <= 200:
                lst.append(dict(day=day,gid=gid,pid=pid,line=hl,side=s_,price=pr,res=t.grade(gid,pid,M,hl,s_),close_pin=None))
out=["NHL Z51. nights %d fwd from %s"%(len(days),FWD)]
def one(es):
    seen=set(); r=[]
    for e in es:
        k=(e["day"],e["pid"])
        if k not in seen: seen.add(k); r.append(e)
    return r
def both(tag,es,a):
    out.append(rep(tag+" disc",[e for e in es if e["day"]<FWD],a)); out.append(rep(tag+" fwd",[e for e in es if e["day"]>=FWD],a))
both("Z51a HR line low, over",one(A),.05)
both("Z51b HR line high, under",one(B),.05)
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
