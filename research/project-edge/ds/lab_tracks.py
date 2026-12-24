import json,numpy as np,pandas as pd
from stats_lib import *
S='/home/user/Hot-Prop-Homies/sports/'
rows=[]
def add(sport,tid,w,l,units,clv=None,bets=None,src=''):
    k=w+l; roi=units/k if k else np.nan
    if bets:
        pl=np.array([b['pl'] if 'pl' in b else b.get('units') for b in bets],float); dts=[b.get('date','x') for b in bets]
        m,se,p,G=cluster_t(pl,dts); z=m/se if se==se and se>0 else np.nan; nights=G
    else:
        se=1.05/np.sqrt(k) if k else np.nan; z=roi/se if k else np.nan; nights=None; p=None
    rows.append(dict(sport=sport,track=tid,k=k,W=w,L=l,units=round(units,2),roi=roi,z=z,clv=clv,nights=nights,se_basis='bets list (max iid,night-cluster)' if bets else 'approx 1.05/sqrt(k) (summary only)',src=src))
d=json.load(open(S+'nhl/research/fwd/lab.json'))
for t,v in d.items():
    if isinstance(v,dict) and 'w' in v: add('NHL',t,v['w'],v['l'],v['units'],v.get('clv'),src='research/fwd/lab.json')
q=json.load(open(S+'nhl/research/fwd/q24.json'))['fwd']; add('NHL','q24 (Lab fwd, from 2026-11-09)',q['w'],q['l'],q['units'],q['clv_flags']['mean'],bets=[{'pl':b['pl'],'date':b['date']} for b in q['bets']],src='research/fwd/q24.json')
for f in ['lab_ah','lab_np']:
    d=json.load(open(S+f'nba/data/research/{f}.json'))
    for t,v in d.items():
        if t in('updated_at','active','from','note','tests'): continue
        if isinstance(v,dict) and 'w' in v: add('NBA',t,v['w'],v['l'],v['units'],v.get('clv'),bets=v.get('bets'),src=f)
d=json.load(open(S+'nba/data/research/lab_fast.json'))['total']; print('fast keys',list(d.keys())); 
bets=[b for n in json.load(open(S+'nba/data/research/lab_fast.json'))['nights'] for b in n['bets']]
add('NBA','fast_checks (X-reads only)',d['w'],d['l'],d['units'],None,bets=[{'pl':b['units'],'date':n['date']} for n in json.load(open(S+'nba/data/research/lab_fast.json'))['nights'] for b in n['bets']],src='lab_fast')
d=json.load(open(S+'nba/data/watch/threes_judge/summary.json'))['total']; add('NBA','threes_judge',d['w'],d['l'],d['units'],d.get('clv'),src='watch/threes_judge')
r=pd.DataFrame(rows); r.to_csv('tbl_lab_tracks.csv',index=False); pd.set_option('display.width',200); print(r.drop(columns=['src','se_basis']).round(3).to_string())
