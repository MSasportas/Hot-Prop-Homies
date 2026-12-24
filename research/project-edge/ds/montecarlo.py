import sys; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np
from scipy.stats import norm
from stats_lib import *
rng=np.random.default_rng(2026)
def mdd(c):
    c=np.concatenate([[0],c]); pk=np.maximum.accumulate(c); return (pk-c).max()
rows=[]
for s in['nhl','nba']:
    d=pd.read_pickle(f'/tmp/{s}_g.pkl').sort_values('shown_at').reset_index(drop=True)
    gm=pd.factorize(d.game_id.astype(str))[0]; nt=pd.factorize(d.slate)[0]; dec_=d.dec.values; decm=d.slate>='2026-12-01'
    obs_u=d.profit.values; cum=np.cumsum(obs_u); o_dd=mdd(cum); o_tot=cum[-1]; o_dec=obs_u[decm.values].sum(); o_decn=int(decm.sum())
    # worst consecutive-L run, worst 40-bet window
    res=(d.res=='L').values; run=0;best=0
    for r in res: run=run+1 if r else 0; best=max(best,run)
    hyp={'H_BE (zero edge at posted price)':d.be.values,'H_claimed (rule p)':d.p.values}
    if s=='nhl': hyp['H_mkt_fair (consensus fair, no edge claim beyond market)']=(d.market_fair_pct/100).values
    for hn,q in hyp.items():
        for rho in[0.0,0.15,0.30]:
            N=20000; z=norm.ppf(np.clip(q,1e-4,1-1e-4))
            G=rng.standard_normal((N,gm.max()+1)); Nn=rng.standard_normal((N,nt.max()+1)); E=rng.standard_normal((N,len(d)))
            rn=0.02; lat=np.sqrt(rho)*G[:,gm]+np.sqrt(rn)*Nn[:,nt]+np.sqrt(max(1-rho-rn,1e-9))*E
            win=lat<z; prof=np.where(win,dec_-1,-1.0); cs=np.cumsum(prof,axis=1)
            c0=np.concatenate([np.zeros((N,1)),cs],axis=1); dd=(np.maximum.accumulate(c0,axis=1)-c0).max(axis=1)
            dec_sum=prof[:,decm.values].sum(axis=1); tot=cs[:,-1]
            rows.append(dict(sport=s.upper(),hyp=hn,rho_game=rho,sim_mean_units=tot.mean(),obs_total=o_tot,p_total_le_obs=(tot<=o_tot).mean(),obs_maxDD=o_dd,sim_median_maxDD=np.median(dd),p_maxDD_ge_obs=(dd>=o_dd).mean(),obs_dec_units=o_dec,obs_dec_n=o_decn,p_dec_le_obs=(dec_sum<=o_dec).mean(),sim_dec_mean=dec_sum.mean()))
r=pd.DataFrame(rows); r.to_csv('/mnt/project-files/research/project-edge/ds/tbl_G_montecarlo.csv',index=False)
print(r.round(3).to_string())
for s in['nhl','nba']:
    d=pd.read_pickle(f'/tmp/{s}_g.pkl').sort_values('shown_at'); c=d.profit.cumsum().values; pk=np.maximum.accumulate(np.concatenate([[0],c]))[1:]; i=np.argmax(pk-c); j=np.argmax(c[:i+1]) if i>0 else 0
    print(s,'maxDD',round((pk-c).max(),2),'peak after bet',np.argmax(c[:i+1])+1,d.slate.iloc[np.argmax(c[:i+1])],'trough bet',i+1,d.slate.iloc[i],'peak cum',round(c[:i+1].max(),2))
