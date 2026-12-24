"""NHL bets-not-made. Cells N1-N14 pre-declared in PREREG.md (family D).
Universe: own re-implementation of Gap+Guard step 1 on raw odds (replay_nhl*.py), pulls B/C, shots lines 1.5/2.5/3.5, price >= -200,
one row per (game, player, line, side) = the first B/C read in which the cell's condition holds. Graded at that read's HR price, flat 1u,
result from shadow log. Primary evaluation = validate+holdout (slate >= 2026-11-16); explore (<= 2026-11-15) reported only.
Guard in N1/N2 = approximation (shadow open model prob, frozen offsets). Date >= 2026-10-19 (Pinnacle present)."""
import sys; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np
from stats_lib import *
OUT='/mnt/project-files/research/project-edge/ds/'
u=pd.read_pickle('/tmp/nhl_univ.pkl'); u=u[(u.date>='2026-10-19')&u.line.isin([1.5,2.5,3.5])&(u.price>=-200)&u.res.isin(['W','L'])].copy()
u['slate']=u.date; u['gap']=u.gap_ev
u=u.sort_values('at')
pin_ok=u.pin_ev.notna()&(u.pin_ev>=0)
base=(u.n_books>=4)&pin_ok
cells={
 'N1 step1 + guard (rule replay)':u.step1&u.guard,
 'N2 step1 but guard veto':u.step1&~u.guard,
 'N3 near-miss gap 1.5-3% (books>=4, pin ok)':base&(u.gap>=0.015)&(u.gap<0.03),
 'N4 gap>=3% but only 2-3 books':(u.gap>=0.03)&u.n_books.between(2,3)&pin_ok,
 'N5 gap>=3%, >=4 books, pin disagrees/missing':(u.gap>=0.03)&(u.n_books>=4)&~pin_ok,
 'N6 step1 over':u.step1&(u.side=='over'),
 'N7 step1 under':u.step1&(u.side=='under'),
 'N8 step1 line 1.5':u.step1&(u.line==1.5),
 'N9 step1 line 2.5':u.step1&(u.line==2.5),
 'N10 step1 line 3.5':u.step1&(u.line==3.5),
 'N11 control gap<0 (books>=4, pin present)':(u.n_books>=4)&u.pin_ev.notna()&(u.gap<0),
 'N12 step1 gap 3-5%':u.step1&(u.gap<0.05),
 'N13 step1 gap 5-10%':u.step1&(u.gap>=0.05)&(u.gap<0.10),
 'N14 step1 gap 10%+':u.step1&(u.gap>=0.10)}
out=[];EXP=[]
for k,m in cells.items():
    x=u[m].drop_duplicates('id')
    for per,sub in [('explore',x[x.date<='2026-11-15']),('validate+holdout (PRIMARY)',x[x.date>='2026-11-16']),('validate',x[(x.date>='2026-11-16')&(x.date<='2026-12-05')]),('holdout',x[x.date>='2026-12-06'])]:
        c=cell(sub,k+' | '+per); c['period']=per; c['key']=k; out.append(c)
o=pd.DataFrame(out)
prim=o[o.period.str.startswith('validate+holdout')].copy(); prim['q_BH_with_prior600']=bh(prim.p_two.values,600); prim['q_BH_alone']=bh(prim.p_two.values,0); prim['bonf600']=np.minimum(1,prim.p_two*(600+len(prim)))
o=o.merge(prim[['cell','q_BH_with_prior600','q_BH_alone','bonf600']],on='cell',how='left'); o.to_csv(OUT+'tbl_D_bets_not_made_nhl.csv',index=False)
pd.set_option('display.width',250)
print(o[['key','period','n','hit','BE','units','roi','roi_lo95','roi_hi95','p_two','q_BH_with_prior600']].round(3).to_string())
print('validation coverage: step1 ids with result',u[u.step1].id.nunique())
prim['family']='D'; prim[['family','cell','n','roi','p_two']].to_pickle('/tmp/exp_D.pkl')
