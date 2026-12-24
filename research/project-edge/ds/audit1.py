import sys; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import load, pandas as pd, numpy as np, json
def dec(a): return 1+a/100 if a>0 else 1+100/-a
def be(a): return 100/(a+100) if a>0 else -a/(-a+100)
out=[]
for s in['nhl','nba']:
    d,_=load.picks(s)
    d['dec']=d.price.map(dec)
    d['u_re']=np.where(d.g_result=='W',d.dec-1,np.where(d.g_result=='L',-1,0.0))
    d['be_re']=d.price.map(be)
    print('==',s,len(d))
    print('graded price != shown price:',(d.g_price!=d.price).sum())
    print('units mismatch (graded units vs recomputed @graded price):')
    d['dec_g']=d.g_price.map(dec); d['u_g']=np.where(d.g_result=='W',d.dec_g-1,np.where(d.g_result=='L',-1,0.0))
    bad=d[(d.g_units-d.u_g).abs()>0.006]; print(len(bad)); print(bad[['id','price','g_price','g_result','g_units','u_g']].head(10))
    print('breakeven field mismatch >0.001:',((d.breakeven-d.be_re).abs()>0.001).sum())
    print('price worse than -200:',(d.price<-200).sum(),' g_price<-200:',(d.g_price<-200).sum())
    # result vs actual vs line
    def chk(r):
        if r.g_result=='VOID' or pd.isna(r.g_actual): return None
        if r.g_actual==r.line: return 'PUSH'
        over=r.g_actual>r.line
        return 'W' if (over==(r.side=='over')) else 'L'
    d['res_re']=d.apply(chk,axis=1)
    m=d[d.res_re.notna()&(d.res_re!=d.g_result)]; print('result vs actual/line mismatch:',len(m)); print(m[['id','line','side','g_actual','g_result','res_re']])
    print('pushes (actual==line):',(d.res_re=='PUSH').sum())
    print('units total (recorded):',d.g_units.sum().round(3),' recomputed:',d.u_g.sum().round(3))
    # duplicates
    k=['slate','player','market']
    dd=d[d.duplicated(k,keep=False)].sort_values(k); print('same player/market/slate multiple picks:',len(dd)); print(dd[k+['line','side','price','g_result']].head(12))
    k2=['slate','player','market','line','side']; print('exact dup bets:',d.duplicated(k2).sum())
    # record.json check
    rj=json.load(open(f'{load.R}/sports/{s}/data/record.json')); h=rj['summary']['headline']; print('record.json headline',{k:h[k] for k in['w','l','push','void','units','n']},rj['generated_at'] if 'generated_at' in rj else '')
    g=d[d.g_result.isin(['W','L'])]; print('mine: W',(g.g_result=='W').sum(),'L',(g.g_result=='L').sum(),'units',g.g_units.sum().round(2),'void',(d.g_result=='VOID').sum())
    # slate vs shown_at / start; shown after start?
    d['start_dt']=pd.to_datetime(d.start,utc=True); d['shown_dt']=pd.to_datetime(d.shown_at,utc=True); d['price_dt']=pd.to_datetime(d.price_at,utc=True)
    print('shown after start:',(d.shown_dt>d.start_dt).sum(),' price_at after start:',(d.price_dt>d.start_dt).sum(), ' price_at != shown_at:',(d.price_at!=d.shown_at).sum())
    print('lead min median:',((d.start_dt-d.shown_dt).dt.total_seconds()/60).describe().round(1).to_dict())
    d.to_pickle(f'/tmp/{s}_picks.pkl')
