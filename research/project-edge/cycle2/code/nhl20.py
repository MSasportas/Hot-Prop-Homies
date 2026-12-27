"""NHL-20 T1/T2. Read-only. Dates <= 2026-12-22 only (clean holdout 12-25+ never loaded)."""
import json, math, sys, glob
import numpy as np, pandas as pd
sys.path.insert(0, '/mnt/project-files/research/project-edge/nhl-sharp/code')
import common as C
from scipy.stats import norm
K = 1015
orig = C.load
def load():
    import builtins
    out = []
    df = None
    # re-implement guard for ungraded rows, restrict dates
    C_glob = glob.glob
    files = [f for f in sorted(C_glob(C.D + 'shadow/*.json')) if f[-15:-5] <= '2026-12-22']
    C.glob = type('g', (), {'glob': staticmethod(lambda p: files)})
    return None
# simple: temporarily patch glob.glob inside common
import glob as _g
_real = _g.glob
_g.glob = lambda p: [f for f in _real(p) if 'shadow' not in f or f[-15:-5] <= '2026-12-22']
df = C.load(); _g.glob = _real
sch = json.load(open(C.D + 'state/schedule.json'))['games']
played = {}
for g in sch.values():
    for t in (g['away'], g['home']): played.setdefault(t, set()).add(g['date'])
from datetime import date, timedelta
def d3(team, d):
    dd = date.fromisoformat(d)
    return sum(1 for k in (1, 2, 3) if (dd - timedelta(k)).isoformat() in played.get(team, ())) >= 2
df['d3t'] = [d3(t, d) for t, d in zip(df.team, df.date)]
df['d3o'] = [d3(t, d) for t, d in zip(df.opp, df.date)]
df['lab'] = np.where(df.market == 'shots', 'sog' + df.line.astype(str), 'pts' + df.line.astype(str))
df = df[df.lab.isin(['sog1.5', 'sog2.5', 'sog3.5', 'pts0.5'])]
df = df[df.src == 'live'] if False else df
masks = {'M1': df.d3t, 'M2': df.d3o, 'M3': df.d3t & ~df.d3o}
print('rows', len(df), 'd3t share', df.d3t.mean().round(3), 'd3o', df.d3o.mean().round(3))
rows = []
for lab in ['sog1.5', 'sog2.5', 'sog3.5', 'pts0.5']:
    for side in ['over', 'under']:
        b = C.bets(df[df.lab == lab], side)
        base_clv = b.clv.mean()
        for m, mk in masks.items():
            bm = b[mk.loc[b.index]]
            r = {'cell': f'{lab}|{side}|{m}', 'base_clv': base_clv}
            for sp in ['E', 'V']:
                x = bm[bm.split == sp]
                r['n' + sp] = len(x)
            if r['nE'] < 150:
                r['status'] = 'dropped n<150 E'; rows.append(r); continue
            for sp in ['E', 'V']:
                s = C.summ(bm[bm.split == sp]); r.update({k + sp: s[k] for k in ('roi', 'lb90', 'clv')})
            r['promoted'] = r['roiE'] >= 0.02
            if r['promoted'] and r['nV'] >= 150:
                s = C.summ(bm[bm.split == 'V']); z = s['roi'] / s['se']; r['pV'] = 1 - norm.cdf(z)
                r['pass'] = bool(s['roi'] > 0 and s['lb90'] > 0 and s['clv'] >= base_clv)
            rows.append(r)
R = pd.DataFrame(rows); pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(R.round(3).to_string())
R.to_csv('/mnt/project-files/research/project-edge/cycle2/nhl20_T1.csv', index=False)
# T2
t2 = []
for lab in ['sog1.5', 'sog2.5', 'sog3.5', 'pts0.5']:
    d = df[df.lab == lab].copy(); d['res'] = d.over_w - d.o_fair
    for m, mk in masks.items():
        for sp in ['E', 'V']:
            x = d[d.split == sp]; mm = mk.loc[x.index]
            a, o = x[mm], x[~mm]
            def clus(z):
                g = z.groupby(z.index.map(lambda i: x.date.loc[i])).agg(['sum', 'count']); mu = z.mean()
                res = g['sum'] - mu * g['count']; return mu, math.sqrt((res**2).sum() * len(g) / max(len(g) - 1, 1)) / len(z)
            if len(a) < 30: t2.append(dict(cell=f'{lab}|{m}|{sp}', n=len(a), note='n<30')); continue
            ma, sa = clus(a.res); mo, so = clus(o.res)
            t2.append(dict(cell=f'{lab}|{m}|{sp}', n=len(a), diff=ma - mo, z=(ma - mo) / math.hypot(sa, so)))
T2 = pd.DataFrame(t2); print(T2.round(3).to_string()); T2.to_csv('/mnt/project-files/research/project-edge/cycle2/nhl20_T2.csv', index=False)
