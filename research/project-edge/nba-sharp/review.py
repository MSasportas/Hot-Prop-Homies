import json,glob,gzip,numpy as np,pandas as pd
D='/home/user/Hot-Prop-Homies/sports/nba/data/'
r=json.load(open(D+'record.json'))
rows=[]
for n in r['nights']:
    for e in n['entries']:
        e=dict(e);e['date']=n['date'];rows.append(e)
b=pd.DataFrame(rows)
print(len(b),b.columns.tolist())
b['gid']=b.id.str.split(':').str[1];b['pid']=b.id.str.split(':').str[2];b['line']=b.id.str.split(':').str[4].astype(float);b['side']=b.id.str.split(':').str[5]
print(b.kind.value_counts().to_dict(), b.result.value_counts().to_dict())
box=pd.DataFrame(json.load(gzip.open(D+'state/box/players_2026-27.json.gz')))
STAT={'points':'pts','rebounds':'reb','assists':'ast','threes':'fg3m'}
bx=box.set_index(['game','pid'])
bad=[]
for i,x in b.iterrows():
    try: v=bx.loc[(x.gid,x.pid)][STAT[x.market]]
    except Exception: v=None
    if v is None or (isinstance(v,pd.Series)): continue
    w='W' if ((v>x.line) if x.side=='over' else (v<x.line)) else ('P' if v==x.line else 'L')
    if w!=x.result: bad.append((x.id,x.result,w,v))
print('grading mismatches',len(bad),bad[:5])
b=b[b.result.isin(['W','L'])].copy()
b['u']=b.units
def rule(x):
    return x
def sm(g): 
    n=len(g);return f"n={n} {int((g.result=='W').sum())}-{int((g.result=='L').sum())} {g.u.sum():+.2f}u roi={g.u.mean():+.3f}"
b['post']=b.date>='2026-12-11'
print('ALL',sm(b));print('pre Dec11',sm(b[~b.post]));print('post Dec11',sm(b[b.post]))
b['pr']=b.price
b['band']=pd.cut(b.price,[-201,-130,-109,109,200])
for k in ['market','side','window','band']:
    print('--',k)
    for v,g in b.groupby(k,observed=True): print(v,'| all',sm(g),'| post',sm(g[g.post]) if g.post.any() else '')
print(b.groupby(['market','side']).apply(lambda g:sm(g)))
print(b[b.post].groupby(['market','side']).apply(lambda g:sm(g)))
print('pulled',b.pulled.notna().sum(), sm(b[b.pulled.notna()]), 'not',sm(b[b.pulled.isna()]))
# price expected hit: breakeven
be=np.where(b.price>0,100/(b.price+100),-b.price/(-b.price+100))
b['be']=be
for nm,g in [('all',b),('post',b[b.post]),('pre',b[~b.post])]:
    p=g.be.values;
    pay=np.where(g.price>0,g.price/100,100/(-g.price))
    exp0=0;sd=np.sqrt((p*(1-p)*(pay+1)**2).sum())  # SD of units if true p=be
    print(nm,'n',len(g),'units',round(g.u.sum(),2),'SD under zero-edge',round(sd,2),'z',round(g.u.sum()/sd,2),'hit',round((g.result=='W').mean(),3),'needed',round(g.be.mean(),3))
# per-night and ten-bet blocks
b=b.sort_values(['date','id'])
print(b.groupby('date').u.sum().cumsum().round(2).to_string())
b.to_pickle('/tmp/bets.pkl')
