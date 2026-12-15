"""Z49a/b NHL. Registered in HYPOTHESES.md Run 50. Usage (from sports/nhl): python -I research/code/run50/z49.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z49_results.txt"); FWD = "2026-12-15"; M = "shots"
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
days = t.load_days(); cells = []; gap = []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
        if not C or M not in (C.get("markets") or {}): continue
        hc = t.pairs(C["markets"][M]); pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M)); best = {}
        for (pid, line), q in hc.items():
            fo = t.fair(q)
            if fo is None: continue
            if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
        for pid, (_, line) in best.items():
            q = hc[(pid, line)]; fp = t.fair(pin.get((pid, line)))
            for s in ("over","under"):
                pr = q.get(s)
                if pr is None or not (-200 <= pr <= 200): continue
                e = dict(phold=(hold(pin[(pid,line)]) if fp is not None else None),ev=(t.side_p(fp,s)*t.dec(pr)-1 if fp is not None else None),hold=hold(q),day=day,gid=gid,pid=pid,line=line,side=s,price=pr,res=t.grade(gid,pid,M,line,s),close_pin=None)
                cells.append(e)
                if fp is not None and e['ev'] >= .02: gap.append(e)
out=["NHL Z49. nights %d fwd from %s"%(len(days),FWD)]
def both(tag,es,a):
    out.append(rep(tag+" disc",[e for e in es if e["day"]<FWD],a)); out.append(rep(tag+" fwd",[e for e in es if e["day"]>=FWD],a))
both("base gap>=2%",gap,.10)
both("Z49a gap>=5%",[e for e in gap if e["ev"]>=.05],.10)
both("Z49b HR tighter",[e for e in gap if e["hold"]<=e["phold"]],.05)
both("Z49b HR wider",[e for e in gap if e["hold"]>e["phold"]],.05)
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
