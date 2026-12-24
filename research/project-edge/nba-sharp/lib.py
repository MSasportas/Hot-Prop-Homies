import pandas as pd,numpy as np,json,datetime
df=pd.read_pickle('/tmp/feat.pkl')
SPLIT='2026-12-01'
def prof(p): return np.where(p>0,p/100,100/(-p))
def sides(d):
    """long format: one row per side"""
    o=d.copy();o['side']='over';o['price']=o.po;o['opp_price']=o.pu;o['fair']=o.fo_hr
    o['win']=np.where(o.stat>o.line,1.0,np.where(o.stat<o.line,0.0,np.nan))
    u=d.copy();u['side']='under';u['price']=u.pu;u['opp_price']=u.po;u['fair']=1-u.fo_hr
    u['win']=np.where(u.stat<u.line,1.0,np.where(u.stat>u.line,0.0,np.nan))
    s=pd.concat([o,u],ignore_index=True)
    s=s[s.played]  # DNP = void
    s['pin_fair']=np.where(s.side=='over',s.pin_fo,1-s.pin_fo)
    s['med_fair']=np.where(s.side=='over',s.med_fo,1-s.med_fo)
    s['units']=np.where(s.win==1,prof(s.price),np.where(s.win==0,-1.0,0.0))
    s['push']=s.win.isna()
    s['pip']=np.where(s.price>0,100/(s.price+100),-s.price/(-s.price+100))
    return s
LOG='/mnt/project-files/research/project-edge/nba-sharp/tests.jsonl'
def summ(s):
    s=s[~s.push]
    n=len(s)
    if n==0: return dict(n=0)
    u=s.units.sum();roi=u/n
    nights=s.groupby('date').units.sum()
    # cluster SE by night
    se=np.sqrt(((nights-nights.mean()*0)**2).sum()-0)/n if False else None
    g=s.groupby('date').units.agg(['sum','count'])
    resid=g['sum']-roi*g['count']
    se=np.sqrt((resid**2).sum())/n if n>1 else np.nan
    return dict(n=n,w=int(s.win.sum()),units=round(u,2),roi=round(roi,4),se=round(se,4),z=round(roi/se,2) if se else None)
def test(tid,desc,s,note='',log=True):
    ex=s[s.date<SPLIT];va=s[s.date>=SPLIT]
    r=dict(id=tid,desc=desc,all=summ(s),explore=summ(ex),validate=summ(va),note=note,ts=datetime.datetime.utcnow().isoformat()[:19])
    if log:
        with open(LOG,'a') as f: f.write(json.dumps(r)+'\n')
    a,e,v=r['all'],r['explore'],r['validate']
    print(f"{tid:10s} ALL n={a.get('n')} roi={a.get('roi')} z={a.get('z')} | EXP n={e.get('n')} roi={e.get('roi')} z={e.get('z')} | VAL n={v.get('n')} roi={v.get('roi')} z={v.get('z')}  {desc[:70]}")
    return r
