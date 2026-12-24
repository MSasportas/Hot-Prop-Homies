"""Rule review + stale-event follow. Pre-declared: EV buckets <0,[0,3),[3,6),>=6 (pct) using open-read consensus median fair (>=4 books) and Pinnacle fair;
 logloss comparisons HR fair vs cons median vs Pinnacle (all open reads, rows with >=4 cons books); stale follow thresholds 0.03 and 0.05 on first stale event."""
import sys; sys.path.insert(0,'.')
from common import *
df = load()
df = df[(df.cons_med.notna()) & (df.cons_n >= 4)].copy()
print('rows with cons (>=4 books):', len(df), df.split.value_counts().to_dict())
def ll(p, y):
    p = np.clip(p, 1e-4, 1-1e-4); return -(y*np.log(p)+(1-y)*np.log(1-p)).mean()
tests = 0
for sp in 'EV':
    s = df[df.split == sp]; sp_pin = s[s.pin.notna()]
    print(sp, 'logloss HR %.4f cons_med %.4f | on pin rows: HR %.4f pin %.4f cons %.4f  (n=%d/%d)' % (
        ll(s.o_fair, s.over_w), ll(s.cons_med, s.over_w), ll(sp_pin.o_fair, sp_pin.over_w), ll(sp_pin.pin, sp_pin.over_w), ll(sp_pin.cons_med, sp_pin.over_w), len(s), len(sp_pin)))
    tests += 2
# EV bucket analysis
out = []
for ref in ('cons_med', 'pin'):
    for side in ('over', 'under'):
        b = bets(df[df[ref].notna()], side)
        f = b[ref] if side == 'over' else 1 - b[ref]
        b['ev'] = f * (b.price.map(dec) + 1) - 1
        for lo, hi, nm in [(-9, 0, '<0'), (0, .03, '0-3'), (.03, .06, '3-6'), (.06, 9, '>=6')]:
            for sp in 'EV':
                s = b[(b.ev >= lo) & (b.ev < hi) & (b.split == sp)]
                r = summ(s); out.append(dict(ref=ref, side=side, ev=nm, sp=sp, n=r['n'], roi=r['roi'], lb90=r['lb90'], hit=r['hit'], mean_ev=s.ev.mean(), clv=r['clv']))
                
o = pd.DataFrame(out); tests += 16 * 1  # 16 cells x split pairs (E,V) counted as 16 rules
pd.set_option('display.width', 200, 'display.max_rows', 100)
print(o.round(3).to_string())
o.to_csv('../consensus_ev_buckets.csv', index=False)
# all sides pooled EV>=3 (Gap-step-1 premise)
for ref in ('cons_med', 'pin'):
    allb = []
    for side in ('over', 'under'):
        b = bets(df[df[ref].notna()], side); f = b[ref] if side == 'over' else 1 - b[ref]
        b['ev'] = f * (b.price.map(dec) + 1) - 1; allb.append(b)
    a = pd.concat(allb)
    for thr in (0.03,):
        for sp in 'EV':
            s = a[(a.ev >= thr) & (a.split == sp)]
            print(ref, '>=%.2f' % thr, sp, {k: round(float(v), 3) for k, v in summ(s).items()}, 'mean claimed EV %.3f' % s.ev.mean())
tests += 4
# stale follow
rows = []
for _, r in df.iterrows():
    ev = r.stale_ev
    if not isinstance(ev, list) or not ev: continue
    e = ev[0]
    mv = e['cons_to'] - e['cons_from']
    rows.append(dict(date=r.date, split=r.split, gid=r.gid, mv=mv, over=e['over'], under=e['under'], over_w=r.over_w, grp=r.market))
st = pd.DataFrame(rows)
print('stale rows', len(st))
for thr in (0.03, 0.05):
    for sp in 'EV':
        s = st[(st.mv.abs() >= thr) & (st.split == sp)].copy()
        s['side_over'] = s.mv > 0
        s['price'] = np.where(s.side_over, s.over, s.under)
        s = s[s.price >= -200]
        s['win'] = np.where(s.side_over, s.over_w, 1 - s.over_w)
        s['units'] = np.where(s.win == 1, s.price.map(dec), -1.0)
        s['be'] = s.price.map(lambda p: 100/(p+100) if p > 0 else -p/(-p+100)); s['clv'] = 0
        print('stale follow thr', thr, sp, {k: round(float(v), 3) for k, v in summ(s).items() if k in ('n','roi','lb90','hit','be','units')})
    tests += 2
print('TESTS in this file:', tests)
