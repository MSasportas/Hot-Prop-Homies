import pandas as pd,numpy as np
from stats_lib import bh
f=pd.read_pickle('/tmp/exp_forensics.pkl'); D=pd.read_pickle('/tmp/exp_D.pkl'); D2=pd.read_pickle('/tmp/exp_D2.pkl'); E=pd.read_pickle('/tmp/exp_E.pkl'); H=pd.read_pickle('/tmp/exp_H.pkl')
cols=['family','cell','n','roi','p_two']
x=pd.concat([f.reindex(columns=cols),D[cols],D2[cols],E[cols],H[cols]],ignore_index=True); x.insert(0,'exp_no',range(1,len(x)+1)); x['p_two']=x.p_two.astype(float)
K=len(x); x['q_BH_prior600']=bh(x.p_two.values,600); x['q_BH_alone']=bh(x.p_two.values,0); x['bonf_600plusK']=np.minimum(1,x.p_two*(600+K))
x['survives_q10']=x.q_BH_prior600<0.10
x['note']=''
x.loc[x.cell.str.contains('PSEUDO'),'note']='MECHANICAL: close = the 45-min read of the same consensus; not a true close; does not count as evidence of edge'
x.loc[x.cell.str.contains('N11 control'),'note']='negative control (HR vig); significant LOSS expected, validates harness'
x.loc[x.family.eq('H')&x.cell.str.contains('slope=0'),'note']='tests whether the claimed edge carries any information'
x.to_csv('EXPERIMENTS.csv',index=False); print('K_new',K,x.groupby('family').size().to_dict(),'survivors',x[x.survives_q10][['exp_no','cell','p_two','q_BH_prior600']].to_string())
