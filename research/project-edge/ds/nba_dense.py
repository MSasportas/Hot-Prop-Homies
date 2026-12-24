"""NBA dense-universe mechanism tests (family H, added after D/E; counted in EXPERIMENTS): slope of realised profit on claimed EV.
H1: shadow `reads` rows (every HR main line/side at every read, gap_ev vs consensus market fair, n_books>=4), first read per id, validate+holdout (>=2026-11-23): slope=1?, slope=0?
H2: shadow `solo` rows, slope of profit on ev_vs_pin (price vs Pinnacle fair after the move): slope=1?, slope=0?"""
import sys,json,glob,gzip; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np
from stats_lib import *
from scipy import stats
S='/home/user/Hot-Prop-Homies/sports/nba/data/'
b=pd.DataFrame(json.load(gzip.open(S+'state/box/players_2026-27.json.gz'))); b=b[~b.dnp]; stat={'points':'pts','rebounds':'reb','assists':'ast','threes':'fg3m'}
def grade(df):
    df=df[df.market.isin(stat)].copy(); df['actual']=np.nan
    for m,c in stat.items():
        x=b[['date','pid',c]].rename(columns={c:'act','date':'slate'}); mm=df.market==m
        df.loc[mm,'actual']=df[mm].merge(x,on=['slate','pid'],how='left').act.values
    df=df[df.actual.notna()&(df.actual!=df.line)].copy()
    df['res']=np.where((df.actual>df.line)==(df.side=='over'),'W','L'); df['profit']=np.where(df.res=='W',dec(df.price.values)-1,-1.0); return df
rd=[];so=[]
for f in sorted(glob.glob(S+'shadow/*.json')):
    d=json.load(open(f))
    for rr in d.get('reads',[]):
        for r in rr['rows']: r=dict(r); r['slate']=d['slate']; rd.append(r)
    for r in d.get('solo',[]): r=dict(r); r['slate']=d['slate']; so.append(r)
rd=pd.DataFrame(rd); print('reads rows',len(rd))
rd=rd[(rd.n_books>=4)&rd.gap_ev.notna()&(rd.price>=-200)&rd.read.isin(['B','C','D'])]   # same reads the engine acts on
rd['id']=rd.slate+rd.game_id.astype(str)+rd.pid+rd.market+rd.line.astype(str)+rd.side
rd=grade(rd.sort_values('at')).drop_duplicates('id')
so=pd.DataFrame(so); so=so[so.price>=-200]; so['id']=so.slate+so.game_id.astype(str)+so.pid+so.market+so.line.astype(str)+so.side; so=grade(so.sort_values('at')).drop_duplicates('id')
def slope(x,y,g):
    X=np.column_stack([np.ones(len(x)),x]); bb=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@bb; gi=pd.factorize(g)[0]; Sg=np.zeros((gi.max()+1,2)); np.add.at(Sg,gi,X*e[:,None]); G=len(Sg)
    Xi=np.linalg.inv(X.T@X); V=Xi@(Sg.T@Sg)@Xi*G/(G-1); return bb,np.sqrt(np.diag(V)),G
out=[];exp=[]
for name,df,col in[('H1 NBA consensus gap (reads B/C/D, n_books>=4)',rd,'gap_ev'),('H2 NBA ev_vs_pin (solo candidates)',so,'ev_vs_pin')]:
    for per,x in[('explore',df[df.slate<='2026-11-22']),('validate+holdout',df[df.slate>='2026-11-23'])]:
        x=x[x[col].notna()]; bb,se,G=slope(x[col].values,x.profit.values,x.slate.values)
        r=dict(test=name,period=per,n=len(x),nights=G,mean_claimed=x[col].mean(),realised_roi=x.profit.mean(),slope=bb[1],se=se[1],lo95=bb[1]-1.96*se[1],hi95=bb[1]+1.96*se[1],intercept=bb[0],p_eq1=2*stats.t.sf(abs((bb[1]-1)/se[1]),G-1),p_eq0=2*stats.t.sf(abs(bb[1]/se[1]),G-1)); out.append(r)
        if per.startswith('validate'):
            exp.append(dict(family='H',cell=name+' slope=1',n=len(x),roi=np.nan,p_two=r['p_eq1'])); exp.append(dict(family='H',cell=name+' slope=0',n=len(x),roi=np.nan,p_two=r['p_eq0']))
o=pd.DataFrame(out); o.to_csv('/mnt/project-files/research/project-edge/ds/tbl_H_nba_dense_slope.csv',index=False); print(o.round(4).to_string())
pd.DataFrame(exp).to_pickle('/tmp/exp_H.pkl')
for nm,df,col in[('reads',rd,'gap_ev'),('solo',so,'ev_vs_pin')]:
    df=df[df.slate>='2026-11-23'].copy(); df['bk']=pd.cut(df[col],[-1,-.10,-.05,-.02,0,.02,.05,1]); g=df.groupby('bk',observed=True).agg(n=('profit','size'),claimed=(col,'mean'),roi=('profit','mean')); print(nm); print(g.round(4))
