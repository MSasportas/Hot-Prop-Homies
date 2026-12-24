import sys;sys.path.insert(0,'.')
from lib import *
bk=pd.read_pickle('/tmp/books.pkl')
sharp=['pinnacle','novig','prophetx'];soft=['draftkings','fanduel','betmgm','espnbet','betonlineag','betrivers']
bk=bk[bk.read.isin(['B','C'])].copy()
at=pd.to_datetime(bk['at'],utc=True)
for s in sharp+soft:
    bad=~bk['h_'+s].between(0,0.15)
    age=(at-pd.to_datetime(bk['u_'+s],utc=True,errors='coerce')).dt.total_seconds()/60
    bk['age_'+s]=age
    bk.loc[bad,'f_'+s]=np.nan
    bk.loc[age>60,'f_'+s]=np.nan   # stale_min 60
sf=bk[['f_'+s for s in sharp]];tf=bk[['f_'+s for s in soft]]
bk['sf']=sf.mean(axis=1);bk['ns']=sf.notna().sum(axis=1);bk['tf']=tf.median(axis=1);bk['nt']=tf.notna().sum(axis=1)
m=df[['date','gid','read','mk','pid','line','po','pu','stat','played','name','team','mtt']].merge(bk[['date','gid','read','mk','pid','line','at','sf','ns','tf','nt']],on=['date','gid','read','mk','pid','line'])
m=m[(m.ns>=2)&(m.nt>=3)&m.mk.isin(['points','rebounds','assists','threes'])]
m['split']=m.sf-m.tf
x=m[m.split.abs()>=.03].copy();o=x.split>0
S=[]
for sd,mask in [('over',o),('under',~o)]:
    y=x[mask].copy();y['side']=sd;y['price']=y.po if sd=='over' else y.pu
    y['sfair']=y.sf if sd=='over' else 1-y.sf
    y['win']=(np.where(y.stat>y.line,1.0,np.where(y.stat<y.line,0.0,np.nan)) if sd=='over' else np.where(y.stat<y.line,1.0,np.where(y.stat>y.line,0.0,np.nan)))
    S.append(y)
y=pd.concat(S);y=y[y.played&y.price.between(-200,200)]
y['pip']=np.where(y.price>0,100/(y.price+100),-y.price/(-y.price+100))
y['units']=np.where(y.win==1,prof(y.price),np.where(y.win==0,-1.0,0.0));y['push']=y.win.isna()
y['evs']=y.sfair/y.pip-1
y=y[y.evs>=0].sort_values('at').drop_duplicates(['date','pid','mk','side'])
test('T20f','NP1 .03 ev, 60-min freshness',y)
for lo,hi,nm in [('2026-10-25','2026-11-15','Oct25-Nov15'),('2026-11-16','2026-12-07','Nov16-Dec7'),('2026-12-08','2026-12-23','Dec8-Dec23 (live window)')]:
    g=y[(y.date>=lo)&(y.date<=hi)];print(nm,summ(g))
print('by month',y.groupby(y.date.str[:7]).apply(lambda g:(len(g),round(g.units.sum(),1))).to_dict())
y.to_pickle('/tmp/np1.pkl')
