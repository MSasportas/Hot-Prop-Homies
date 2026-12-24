"""Price-band (favourite-longshot) screen, calibration, record review. Pre-declared bands on the bet's own price:
 [-200,-150), [-150,-120), [-120,+100), [+100,+150), [+150,+inf). Same promote/pass rules as prereg_and_screen.py."""
import sys; sys.path.insert(0,'.')
from common import *
import json, itertools
pd.set_option('display.width', 220, 'display.max_rows', 200)
df = load(); df['grp'] = np.where(df.market == 'points', 'pts0.5', 'sog' + df.line.astype(str))
df = df[df.grp.isin(['pts0.5','sog1.5','sog2.5','sog3.5'])]
bands = [(-200,-150),(-150,-120),(-120,100),(100,150),(150,9999)]
rows = []
for grp, side in itertools.product(['pts0.5','sog1.5','sog2.5','sog3.5'], ['over','under']):
    b = bets(df[df.grp == grp], side)
    for lo, hi in bands:
        s = b[(b.price >= lo) & (b.price < hi)]
        e, v = summ(s[s.split=='E']), summ(s[s.split=='V'])
        rows.append(dict(grp=grp, side=side, band=f'{lo}..{hi}', nE=e['n'], roiE=e['roi'], nV=v['n'], roiV=v['roi'], lbV=v['lb90'], hitV=v['hit'], beV=v.get('be')))
r = pd.DataFrame(rows)
r['promoted'] = (r.nE>=150)&(r.roiE>=0.02); r['pass'] = r.promoted&(r.nV>=150)&(r.roiV>0)&(r.lbV>0)
r.to_csv('../price_band_cells.csv', index=False)
print('price-band cells (tests):', len(r), 'promoted', r.promoted.sum(), 'pass', r['pass'].sum())
print(r[r.promoted].round(3).to_string())
print(r[(r.nV>=150)&(r.roiV>0)].round(3).to_string())
# calibration of HR de-vigged over fair vs outcome
print('\nCALIBRATION mean HR open fair_over vs actual over rate (E / V) and under-side ROI baseline')
for grp in ['pts0.5','sog1.5','sog2.5','sog3.5']:
    for sp in 'EV':
        s = df[(df.grp==grp)&(df.split==sp)]
        print(grp, sp, 'n=%d fair_over %.4f actual %.4f diff %+.4f  (over_w sd-err %.4f)' % (len(s), s.o_fair.mean(), s.over_w.mean(), s.over_w.mean()-s.o_fair.mean(), (s.over_w.std()/np.sqrt(len(s)))))
# record review
rec = json.load(open(D+'record.json'))
ents = []
for n in rec['nights'] + rec.get('older', []):
    if isinstance(n, dict):
        for e in n.get('entries', []):
            if e.get('kind') == 'single': ents.append(dict(date=n['date'], **{k: e.get(k) for k in ('market','bet','price','result','units','rule','player')}))
E = pd.DataFrame(ents); print('\nRecord singles', len(E), E.result.value_counts().to_dict() if len(E) else '')
if len(E):
    E['side'] = E.bet.str.extract(r'^(Over|Under)'); E['line'] = E.bet.str.extract(r'(\d\.\d)').astype(float)
    E = E[E.result.isin(['W','L'])]
    for key in (['market'], ['side'], ['market','side'], ['market','line'], ['rule']):
        g = E.groupby(key).agg(n=('units','size'), units=('units','sum'), hit=('result', lambda x:(x=='W').mean()), avgp=('price','mean'))
        g['roi'] = g.units/g.n; print(g.round(3).to_string()); print()
ev = [json.loads(l) for l in open(D+'paper/events.jsonl')]
fl = {e['id']: e for e in ev if e['t']=='flag'}; gr = {e['id']: e for e in ev if e['t']=='grade'}; cl = {e['id']: e for e in ev if e['t']=='close'}
rr = []
for i, f in fl.items():
    g = gr.get(i)
    if g and g['result'] in ('W','L'):
        rr.append(dict(id=i, market=f['market'], line=f['line'], side=f['side'], pull=f['read_pull'], price=f['price'], fev=f['final_ev'], gev=f['gap_ev'], units=g['units'], clv=(cl.get(i) or {}).get('clv'), guard=f['guard'], date=f['slate'], n_books=f['n_books']))
R = pd.DataFrame(rr); R['win'] = (R.units>0).astype(int)
print('flags graded', len(R), 'units %.2f roi %.3f mean claimed final_ev %.3f mean gap_ev %.3f mean CLV %.4f (n clv %d)' % (R.units.sum(), R.units.mean(), R.fev.mean(), R.gev.mean(), R.clv.mean(), R.clv.notna().sum()))
R['fev_b'] = pd.cut(R.fev, [0,.03,.05,.08,1])
print(R.groupby('fev_b', observed=True).agg(n=('units','size'), roi=('units','mean'), hit=('win','mean'), clv=('clv','mean'), claimed=('fev','mean')).round(3))
for k in ('pull','side','line','market'):
    print(R.groupby(k).agg(n=('units','size'), roi=('units','mean'), hit=('win','mean'), clv=('clv','mean'), claimed=('fev','mean')).round(3))
R['pb'] = pd.cut(R.price, [-300,-120,100,150,1000])
print(R.groupby('pb', observed=True).agg(n=('units','size'), roi=('units','mean'), clv=('clv','mean'), claimed=('fev','mean')).round(3))
# cum by half
R = R.sort_values('date'); h = len(R)//2
print('first half roi %.3f n %d | second half roi %.3f n %d' % (R.units[:h].mean(), h, R.units[h:].mean(), len(R)-h))
vet = [e for e in ev if e['t']=='veto']; print('vetoes logged', len(vet))
