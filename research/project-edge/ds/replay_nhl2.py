import pandas as pd,numpy as np,json
u=pd.read_pickle('/tmp/nhl_univ_raw.pkl'); s=pd.read_pickle('/tmp/nhl_shadow.pkl'); s=s[s.market=='shots']
s=s.drop_duplicates(['date','game_id','pid','line'])
u=u.merge(s[['date','game_id','pid','line','actual','r_over','r_under','o_model','c_model','start','pos','home','n_hist']],on=['date','game_id','pid','line'],how='left')
u['res']=np.where(u.side=='over',u.r_over,u.r_under)
def dec(a): return np.where(a>0,1+a/100,1+100/-a)
u['profit']=np.where(u.res=='W',dec(u.price.values)-1,np.where(u.res=='L',-1.0,np.nan))
off={1.5:.0179,2.5:.0158,3.5:.017}
u['model_cal_over']=(u.o_model+u.line.map(off)).clip(.001,.999)  # shadow open model (approximation of engine's read-time model)
u['model_side']=np.where(u.side=='over',u.model_cal_over,1-u.model_cal_over)
u['final']=.8*u.mfair+.2*u.model_side; u['final_ev']=u.final*dec(u.price.values)-1
be_=np.where(u.price>0,100/(u.price+100),-u.price/(-u.price+100)); u['be']=be_
u['step1']=u.line.isin([1.5,2.5,3.5])&(u.price>=-200)&(u.n_books>=4)&(u.gap_ev>=0.03-1e-9)&u.pin_ev.notna()&(u.pin_ev>=-1e-9)
u['guard']=(u.final_ev>=0.02-1e-9)&(u.model_side>=u.be-1e-9)
u['id']=u.date+':'+u.game_id.astype(str)+':'+u.pid.astype(str)+':'+u.line.astype(str)+':'+u.side
# flags from paper log
fl=[json.loads(l) for l in open('/home/user/Hot-Prop-Homies/sports/nhl/data/paper/events.jsonl')]
fl=[e for e in fl if e['t']=='flag']; fid={e['id']:e for e in fl}
print('flags',len(fl),'my step1 rows',u.step1.sum(),'unique ids step1',u[u.step1].id.nunique())
s1=u[u.step1]; mine=set(s1.id)
print('flags found by my step1:',len(set(fid)&mine),'flags missed by me:',len(set(fid)-mine),'extra ids by me (step1 only):',len(mine-set(fid)))
# gap match at flag read
m=s1.merge(pd.DataFrame(fl)[['id','read_at','gap_ev','market_fair','n_books']].rename(columns={'gap_ev':'f_gap','market_fair':'f_mf','n_books':'f_nb'}),on='id')
m=m[m.at==m.read_at]
print('matched at same read',len(m),'max |gap diff|',(m.gap_ev-m.f_gap).abs().max(),'nbooks diff',(m.n_books-m.f_nb).abs().max())
u.to_pickle('/tmp/nhl_univ.pkl')
miss=set(fid)-mine; print(sorted(miss)[:10])
print('---- fix match')
m=s1.merge(pd.DataFrame(fl)[['id','read_at','gap_ev','market_fair','n_books','final_ev']].rename(columns={'gap_ev':'f_gap','market_fair':'f_mf','n_books':'f_nb','final_ev':'f_fe'}),on='id')
m=m[m['at']==m.read_at]
print('matched at same read',len(m),'max |gap diff|',(m.gap_ev-m.f_gap).abs().max(),'nb diff',(m.n_books-m.f_nb).abs().max(),'final_ev diff mean/max',(m.final_ev-m.f_fe).abs().mean(),(m.final_ev-m.f_fe).abs().max())
# first qualifying read per id
f1=s1.sort_values('at').groupby('id').head(1)
f1['flagged']=f1.id.isin(fid)
print(f1.groupby('flagged').agg(n=('id','size'),guard=('guard','sum')))
print('unflagged step1 ids: guard pass by my approx:',f1[(~f1.flagged)&f1.guard].shape[0]); 
x=f1[(~f1.flagged)&f1.guard]; print(x[['id','at','price','gap_ev','final_ev','model_side','res']].head(15))
# per-player cap?  ids with same pid in same game
