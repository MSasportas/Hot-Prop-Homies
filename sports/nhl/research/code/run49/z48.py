"""Z48a/b NHL. Registered in HYPOTHESES.md Run 49. Usage (from sports/nhl): python -I research/code/run49/z48.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z48_results.txt"); FWD = "2026-12-14"; M = "shots"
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
                e = dict(hold=hold(q),day=day,gid=gid,pid=pid,line=line,side=s,price=pr,res=t.grade(gid,pid,M,line,s),close_pin=None)
                cells.append(e)
                if fp is not None and t.side_p(fp,s)*t.dec(pr)-1 >= .02: gap.append(e)
import statistics
dh=[e["hold"] for e in cells if e["day"]<FWD]; med=statistics.median(dh); q33=sorted(dh)[len(dh)//3]
out = ["NHL Z48. nights %d fwd from %s median HR hold %.3f, bottom-third cut %.3f" % (len(days), FWD, med, q33)]
for nm,f in (("LOW",lambda e:e["hold"]<=med),("HIGH",lambda e:e["hold"]>med)):
    es=[e for e in gap if f(e)]
    out.append(rep("Z48a gap %s disc"%nm,[e for e in es if e["day"]<FWD],.05)); out.append(rep("Z48a gap %s fwd"%nm,[e for e in es if e["day"]>=FWD],.05))
for s in ("over","under"):
    es=[e for e in cells if e["side"]==s and e["hold"]<=q33]
    out.append(rep("Z48b %s lowhold disc"%s,[e for e in es if e["day"]<FWD],.05)); out.append(rep("Z48b %s lowhold fwd"%s,[e for e in es if e["day"]>=FWD],.05))
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
