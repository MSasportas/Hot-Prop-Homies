"""z48na/nb NBA. Registered in HYPOTHESES.md Run 49b. Usage (from sports/nba): python -I research/code/run49/nba_z48.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z48_results.txt"); FWD = "2026-12-14"; MK = ("points","rebounds","assists","threes")
def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def un(e): return (dec(e["price"])-1) if e["res"]=="W" else (-1.0 if e["res"]=="L" else 0.0)
def ci(es, a):
    g = collections.defaultdict(list)
    for e in es:
        if e["res"] in ("W","L"): g[(e["day"], e["gid"])].append(un(e))
    ks = list(g)
    if not ks: return None
    r = random.Random(7); v = []
    for _ in range(3000):
        s = [r.choice(ks) for _ in ks]; n = sum(len(g[k]) for k in s)
        if n: v.append(sum(sum(g[k]) for k in s)/n*100)
    v.sort(); return v[int(a/2*len(v))], v[int((1-a/2)*len(v))-1]
def rep(tag, es, a):
    g = [e for e in es if e["res"] in ("W","L")]; w = sum(e["res"]=="W" for e in g); u = sum(un(e) for e in g)
    c = ci(es, .10); cc = ci(es, a)
    cl = [e["close_pin"]*dec(e["price"])-1 for e in es if e.get("close_pin") is not None]
    return "%-26s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CIctrl %s CLV %s" % (tag, len(g), w, len(g)-w, u,
        ("%+.1f%%" % (u/len(g)*100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-", ("[%+.1f,%+.1f]" % cc) if cc else "-",
        ("%+.1f%%" % (sum(cl)/len(cl)*100)) if cl else "-")
box = ah._load_box(); days = t.load_days(); cells = []; gap = []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        C = {f["read"]: f for f in fs if f.get("read") in ("A","C")}.get("C")
        if not C: continue
        later = [x for x in fs if x["at"] > C["at"]]
        for m in MK:
            if m not in (C.get("markets") or {}): continue
            hc = ah._hr(C, m); pin = ah._bk(C, "pinnacle", m); best = {}
            for (pid, line), q in hc.items():
                fo = ah._fo(q)
                if fo is None: continue
                if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
            for pid, (_, line) in best.items():
                q = hc[(pid, line)]; pq = pin.get((pid, line)); fp = ah._fo(pq)
                for s in ("over","under"):
                    pr = q.get(s)
                    if pr is None or not (-200 <= pr <= 200): continue
                    cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), s) if later else None
                    e = dict(hold=dec(q['over'])**-1+dec(q['under'])**-1-1,day=day,gid=gid,pid=pid,m=m,line=line,side=s,price=pr,res=ah._grade(box,gid,pid,m,line,s),close_pin=cl)
                    cells.append(e)
                    if fp is not None and pq.get("over") is not None and pq.get("under") is not None and (fp if s=="over" else 1-fp)*dec(pr)-1 >= .02: gap.append(e)
import statistics
dh=[e["hold"] for e in cells if e["day"]<FWD]; med=statistics.median(dh); q33=sorted(dh)[len(dh)//3]
out = ["NBA z48n. nights %d fwd from %s median HR hold %.3f, bottom-third cut %.3f" % (len(days), FWD, med, q33)]
for nm,f in (("LOW",lambda e:e["hold"]<=med),("HIGH",lambda e:e["hold"]>med)):
    es=[e for e in gap if f(e)]
    out.append(rep("z48na gap %s disc"%nm,[e for e in es if e["day"]<FWD],.05)); out.append(rep("z48na gap %s fwd"%nm,[e for e in es if e["day"]>=FWD],.05))
for s in ("over","under"):
    es=[e for e in cells if e["side"]==s and e["hold"]<=q33]
    out.append(rep("z48nb %s lowhold disc"%s,[e for e in es if e["day"]<FWD],.05)); out.append(rep("z48nb %s lowhold fwd"%s,[e for e in es if e["day"]>=FWD],.05))
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
