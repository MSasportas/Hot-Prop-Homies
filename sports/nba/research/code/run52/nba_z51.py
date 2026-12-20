"""z51na/nb NBA. Registered in HYPOTHESES.md Run 52b. Usage (from sports/nba): python -I research/code/run52/nba_z51.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z51_results.txt"); FWD = "2026-12-20"; MK = ("points","rebounds","assists","threes")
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
box = ah._load_box(); days = t.load_days(); A = []; B = []
def main(d):
    b = {}
    for (pid, line), q in d.items():
        fo = ah._fo(q)
        if fo is not None and (pid not in b or abs(fo-.5) < b[pid][0]): b[pid] = (abs(fo-.5), line)
    return {p: v[1] for p, v in b.items()}
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        C = {f["read"]: f for f in fs if f.get("read") in ("A","C")}.get("C")
        if not C: continue
        later = [x for x in fs if x["at"] > C["at"]]
        for m in MK:
            if m not in (C.get("markets") or {}): continue
            hc = ah._hr(C, m); pin = ah._bk(C, "pinnacle", m); hm, pm = main(hc), main(pin)
            for pid, hl in hm.items():
                if pid not in pm or hl == pm[pid]: continue
                s_, lst = ("over", A) if hl < pm[pid] else ("under", B)
                pr = hc[(pid, hl)].get(s_)
                if pr is not None and -200 <= pr <= 200:
                    cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, hl))), s_) if later else None
                    lst.append(dict(day=day,gid=gid,pid=pid,m=m,line=hl,side=s_,price=pr,res=ah._grade(box,gid,pid,m,hl,s_),close_pin=cl))
out=["NBA z51n. nights %d fwd from %s"%(len(days),FWD)]
def one(es):
    seen=set(); r=[]
    for e in es:
        k=(e["day"],e["pid"],e["m"])
        if k not in seen: seen.add(k); r.append(e)
    return r
def both(tag,es,a):
    out.append(rep(tag+" disc",[e for e in es if e["day"]<FWD],a)); out.append(rep(tag+" fwd",[e for e in es if e["day"]>=FWD],a))
both("z51na HR line low, over",one(A),.05)
both("z51nb HR line high, under",one(B),.05)
txt="\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
