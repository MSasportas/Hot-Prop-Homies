"""Does the consensus gap predict realised ROI at HR price? NHL shots, first B/C read per (game,player,line,side), n_books>=4, any gap.
Tests (family D2): slope of profit on gap_ev = 1 (consensus fair unbiased) ; slope = 0 (gap carries no information)."""
import sys; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np
from stats_lib import *
from scipy import stats
u=pd.read_pickle('/tmp/nhl_univ.pkl'); u=u[(u.date>='2026-10-19')&u.line.isin([1.5,2.5,3.5])&(u.price>=-200)&u.res.isin(['W','L'])&(u.n_books>=4)&u.gap_ev.notna()].sort_values('at').drop_duplicates('id')
print(len(u),u.date.nunique())
def slope(x,y,g):
    X=np.column_stack([np.ones(len(x)),x]); b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; gi=pd.factorize(g)[0]; S=np.zeros((gi.max()+1,2)); np.add.at(S,gi,X*e[:,None]); G=len(S)
    Xi=np.linalg.inv(X.T@X); V=Xi@(S.T@S)@Xi*G/(G-1); return b,np.sqrt(np.diag(V)),G
rows=[]
for per,x in [('all',u),('explore',u[u.date<='2026-11-15']),('validate+holdout',u[u.date>='2026-11-16'])]:
    b,se,G=slope(x.gap_ev.values,x.profit.values,x.date.values)
    p1=2*stats.t.sf(abs((b[1]-1)/se[1]),G-1); p0=2*stats.t.sf(abs(b[1]/se[1]),G-1)
    rows.append(dict(period=per,n=len(x),nights=G,slope=b[1],se=se[1],lo95=b[1]-1.96*se[1],hi95=b[1]+1.96*se[1],intercept=b[0],p_slope_eq_1=p1,p_slope_eq_0=p0,mean_gap=x.gap_ev.mean(),realised_roi=x.profit.mean()))
r=pd.DataFrame(rows); print(r.round(4).to_string()); r.to_csv('/mnt/project-files/research/project-edge/ds/tbl_D2_gap_slope.csv',index=False)
u['gb']=pd.cut(u.gap_ev,[-1,-.10,-.05,-.02,0,.015,.03,.05,1],labels=['<-10%','-10..-5','-5..-2','-2..0','0..1.5%','1.5..3%','3..5%','5%+'])
b=u.groupby('gb',observed=True).apply(lambda g: pd.Series(dict(n=len(g),claimed_ev=g.gap_ev.mean(),realised_roi=g.profit.mean(),hit=(g.res=='W').mean(),be=be(g.price.values).mean(),roi_se=cluster_t(g.profit.values,g.date.values)[1]))).reset_index()
b['real_minus_claimed']=b.realised_roi-b.claimed_ev; print(b.round(4).to_string()); b.to_csv('/mnt/project-files/research/project-edge/ds/tbl_D2_gap_buckets.csv',index=False)
# by side, devig sensitivity: over-hold devig alternative for step1-like rows is not available in raw; note
for sd in['over','under']:
    x=u[u.side==sd]; bb,se,G=slope(x.gap_ev.values,x.profit.values,x.date.values); print(sd,len(x),'slope',bb[1].round(3),'se',se[1].round(3),'int',bb[0].round(3),'mean gap',x.gap_ev.mean().round(4),'roi',x.profit.mean().round(4))
r['family']='D2'; r['cell']='NHL gap slope=1 '+r.period; r['p_two']=r.p_slope_eq_1; r['roi']=np.nan
r2=r.copy(); r2['cell']='NHL gap slope=0 '+r2.period; r2['p_two']=r2.p_slope_eq_0
pd.concat([r[r.period=='validate+holdout'],r2[r2.period=='validate+holdout']])[['family','cell','n','roi','p_two']].to_pickle('/tmp/exp_D2.pkl')
