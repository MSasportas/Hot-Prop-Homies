import sys; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np,json
from stats_lib import *
from scipy import stats
OUT='/mnt/project-files/research/project-edge/ds/'
EXP=[]   # (family,label,n,p,roi)
def reg(fam,c):
    EXP.append(dict(family=fam,**c))
P={}
for s in['nhl','nba']:
    d=pd.read_pickle(f'/tmp/{s}_picks.pkl'); d['res']=d.g_result; d['profit']=d.g_units
    d=d[d.res.isin(['W','L'])].copy(); d['y']=(d.res=='W').astype(int); d['night']=d.slate
    d['month']=d.slate.str[:7]; d['dec']=dec(d.price); d['be']=be(d.price)
    d['band']=pd.cut(d.price,[-201,-135,-110,-100.5,109.5,1000],labels=['-200..-136','-135..-111','-110..-101','+100..+109','+110+']) if False else pd.cut(d.price,[-201,-131,-109,0,119,1000],labels=['<=-131 (heavy fav)','-130..-110','-109..-100 (juice)','+100..+119','+120+'])
    P[s]=d
# NHL edge bucket by final_ev / gap_ev; NBA by final_ev / ev_vs_pin
n=P['nhl']; n['edge']=pd.cut(n.gap_ev,[-1,.04,.06,.10,5],labels=['gap 3-4%','gap 4-6%','gap 6-10%','gap 10%+'])
n['nb']=pd.cut(n.n_books,[0,4,5,6,20],labels=['4','5','6','7+'])
b=P['nba']; b['edge']=pd.cut(b.ev_vs_pin.fillna(b.final_ev),[-5,0,.02,.05,5],labels=['evPin<=0','0-2%','2-5%','5%+'])
b['nb']=pd.cut(b.n_books,[0,5,7,9,30],labels=['<=5','6-7','8-9','10+'])
# ---- Family A
A=[]
def add(lst,fam,d,label): c=cell(d,label); lst.append(c); reg(fam,c); return c
add(A,'A',n,'NHL gap_guard ALL'); add(A,'A',n[n.market=='shots'],'NHL gap_guard shots'); add(A,'A',n[n.market=='points'],'NHL gap_guard points')
add(A,'A',b[b.rule=='pin_solo'],'NBA pin_solo ALL')
for m in['rebounds','points','assists','threes']: add(A,'A',b[(b.rule=='pin_solo')&(b.market==m)],f'NBA pin_solo {m}')
add(A,'A',b[b.rule=='np1'],'NBA np1')
pd.DataFrame(A).to_csv(OUT+'tbl_A_live_rule_edge.csv',index=False)
# ---- Family F decomposition
F=[]
def decomp(s,d):
    for col in['month','market','side','band','edge','nb']:
        for k,g in d.groupby(col,observed=True):
            if len(g)>=10: add(F,'F',g,f'{s.upper()} | {col} = {k}')
    if s=='nba':
        for col in['rule','read']:
            for k,g in d.groupby(col):
                if len(g)>=10: add(F,'F',g,f'NBA | {col} = {k}')
    else:
        for col in['read_pull','line','tier','home']:
            for k,g in d.groupby(col):
                if len(g)>=10: add(F,'F',g,f'NHL | {col} = {k}')
decomp('nhl',n); decomp('nba',b)
# market x side
for s,d in P.items():
    for (m,sd),g in d.groupby(['market','side']):
        if len(g)>=10: add(F,'F',g,f'{s.upper()} | market x side = {m} {sd}')
Fd=pd.DataFrame(F); Fd.to_csv(OUT+'tbl_F_decomposition.csv',index=False)
# weekly / daily units series
for s,d in P.items():
    w=d.groupby('slate').agg(n=('y','size'),units=('profit','sum')).reset_index(); w['cum']=w.units.cumsum(); w.to_csv(OUT+f'series_{s}_daily.csv',index=False)
# ---- Family B calibration
B=[]
for s,d in P.items():
    d=d[d.p.notna()]; y=d.y.values; p=d.p.values
    # in-the-large: residual mean, night-cluster
    r=y-p; m,se,pv,G=cluster_t(r,d.slate.values)
    c=dict(cell=f'{s.upper()} calibration-in-large (mean y - p)',n=len(d),obs=y.mean(),exp=p.mean(),diff=m,se=se,p_two=pv,nights=G); B.append(c); reg('B',c)
    # slope: logistic y ~ a + b*logit(p)  (ML via Newton), CI via cluster-agnostic Wald (iid; flagged)
    lp=np.log(p/(1-p)); bpar,bse=logit_cluster(y,lp,d.slate.values)
    c=dict(cell=f'{s.upper()} calibration slope (logit y ~ logit p)',n=len(d),slope=bpar[1],slope_lo=bpar[1]-1.96*bse[1],slope_hi=bpar[1]+1.96*bse[1],intercept=bpar[0],p_two=2*stats.norm.sf(abs((bpar[1]-1)/bse[1])),note='p tests slope=1'); B.append(c); reg('B',c)
    # reliability bins
    d=d.copy(); d['pbin']=pd.qcut(d.p,5,duplicates='drop'); rb=d.groupby('pbin',observed=True).agg(n=('y','size'),mean_p=('p','mean'),mean_be=('be','mean'),hit=('y','mean'),units=('profit','sum')).reset_index(); rb['pbin']=rb.pbin.astype(str); rb.to_csv(OUT+f'tbl_B_reliability_{s}.csv',index=False)
    # expected units under p vs realised
    eu=(p*d.dec.values-1).sum(); print(s,'claimed EV units (sum p*dec-1)=',round(eu,2),'realised',round(d.profit.sum(),2),'  Brier(p)',round(((y-p)**2).mean(),4),'Brier(BE)',round(((y-d.be.values)**2).mean(),4),'Brier(0.5)',0.25)
pd.DataFrame(B).to_csv(OUT+'tbl_B_calibration.csv',index=False)
# NHL: model vs market fair
nn=P['nhl']; mf=nn.market_fair_pct/100
print('NHL: mean market fair',mf.mean().round(4),'mean final p',nn.p.mean().round(4),'mean BE',nn.be.mean().round(4),'hit',nn.y.mean().round(4))
print('NHL: claimed gap_ev mean',nn.gap_ev.mean().round(4),' realised ROI',nn.profit.mean().round(4))
bb=P['nba']; print('NBA: mean p',bb.p.mean().round(4),'mean BE',bb.be.mean().round(4),'hit',bb.y.mean().round(4),' mean claimed final_ev',bb.final_ev.mean().round(4),'realised ROI',bb.profit.mean().round(4))
# ---- Family C: CLV
C=[]
clv=pd.read_pickle('/tmp/nba_clv.pkl'); g=clv[clv.clv_ev_pin.notna()]
m,se,pv,G=cluster_t(g.clv_ev_pin.values,g.slate.values); c=dict(cell='NBA CLV vs Pinnacle fair close (EV, covered bets)',n=len(g),mean=m,se=se,lo95=m-1.96*se,hi95=m+1.96*se,p_two=pv,coverage=len(g)/215,nights=G); C.append(c); reg('C',c)
m2,se2,pv2,G2=cluster_t(g.clv_hr_move.values,g.slate.values); print('NBA HR own-price move mean',m2,se2)
ev=[json.loads(l) for l in open('/home/user/Hot-Prop-Homies/sports/nhl/data/paper/events.jsonl')]
gid=set(x.split('|')[-1] for x in P['nhl'].gg_id.dropna()); cl=pd.DataFrame([e for e in ev if e['t']=='close']); cl=cl[cl.clv.notna()&cl.id.isin(gid)].drop_duplicates('id'); cl['night']=cl.id.str[:10]
m,se,pv,G=cluster_t(cl.clv.values,cl.night.values); c=dict(cell='NHL shots PSEUDO-close (45-min read) CLV, paper log',n=len(cl),mean=m,se=se,lo95=m-1.96*se,hi95=m+1.96*se,p_two=pv,coverage=len(cl)/134,nights=G,note='not a true close'); C.append(c); reg('C',c)
ev2=[json.loads(l) for l in open('/home/user/Hot-Prop-Homies/sports/nhl/data/paper_watch/points/events.jsonl')]
cl2=pd.DataFrame([e for e in ev2 if e['t']=='close']); cl2=cl2[cl2.clv.notna()&cl2.id.isin(gid)].drop_duplicates('id'); cl2['night']=cl2.id.str[:10]
m,se,pv,G=cluster_t(cl2.clv.values,cl2.night.values); c=dict(cell='NHL points PSEUDO-close CLV, paper_watch',n=len(cl2),mean=m,se=se,lo95=m-1.96*se,hi95=m+1.96*se,p_two=pv,coverage=len(cl2)/44,nights=G,note='not a true close'); C.append(c); reg('C',c)
pd.DataFrame(C).to_csv(OUT+'tbl_C_clv.csv',index=False)
pd.DataFrame(EXP).to_pickle('/tmp/exp_forensics.pkl')
print(pd.DataFrame(A)[['cell','n','W','L','hit','BE','gap_pp','units','roi','roi_lo95','roi_hi95','p_two']].round(3).to_string())
print(pd.DataFrame(B).round(4).to_string()); print(pd.DataFrame(C).round(4).to_string())
for s in P: P[s].to_pickle(f'/tmp/{s}_g.pkl')
