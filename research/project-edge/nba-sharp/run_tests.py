import sys;sys.path.insert(0,'.')
from lib import *
import json,gzip
open(LOG,'w').close()
D='/home/user/Hot-Prop-Homies/sports/nba/data/'
box=pd.DataFrame(json.load(gzip.open(D+'state/box/players_2026-27.json.gz')))
# T13 feature: star absent last 2 team games
pl=box[~box.dnp].copy().sort_values(['pid','date'])
pl['cm']=pl.groupby('pid')['min'].transform(lambda x:x.expanding().mean())  # mean incl current -> use shift
pl['sm']=pl.groupby('pid')['min'].transform(lambda x:x.shift(1).expanding(min_periods=5).mean())
playedset=pl.groupby('game').pid.apply(set).to_dict()
tg=pl.groupby(['team','game']).date.first().reset_index().sort_values(['team','date'])
seq={t:list(zip(x.game,x.date)) for t,x in tg.groupby('team')}
lastmin=pl.sort_values('date').groupby('pid').apply(lambda x:list(zip(x.date,x['min'])))
smap={}
for t,l in seq.items():
    roster={}
    for i,(g,d) in enumerate(l):
        pg=l[i-2:i] if i>=2 else []
        stars=set()
        if len(pg)==2:
            prevplayed=playedset[pg[0][0]]|playedset[pg[1][0]]
            before=pl[(pl.team==t)&(pl.date<pg[0][1])]
            # star: season min avg >=28 before those 2 games, played in neither
            av=before.groupby('pid')['min'].agg(['mean','count'])
            st=av[(av['mean']>=28)&(av['count']>=5)].index
            stars={p for p in st if p not in prevplayed}
        smap[(g,t)]=len(stars)
df['stars_out']=[smap.get((g,t),np.nan) for g,t in zip(df.gid,df.team)]
S=sides(df)
C=S[(S.read=='C')&S.price.between(-200,200)].copy()
sing=C[C.mk.isin(['points','rebounds','assists','threes'])].copy()
cutE=sing[sing.date<SPLIT]
sing['em']=sing.t_p_margin-sing.o_p_margin
sing['exp_poss']=(sing.t_p_poss+sing.o_p_poss)/2
ok=(sing.t_p_n>=8)&(sing.o_p_n>=8)
pq=sing[(sing.date<SPLIT)&ok].exp_poss.quantile([.2,.8]).values
dq=sing[(sing.date<SPLIT)&ok&(sing.mk=='points')].o_p_opp_pts.quantile([.2,.8]).values
print('cuts',pq,dq)
R=[]
t=lambda *a,**k:R.append(test(*a,**k))
t('T1','b2b unders',sing[(sing.t_rest==1)&(sing.side=='under')])
t('T2','opp b2b, own rested, overs',sing[(sing.o_rest==1)&(sing.t_rest>=2)&(sing.side=='over')])
t('T3','3-in-4 unders',sing[(sing.t_g3in4==1)&(sing.side=='under')])
t('T4','return from absence unders',sing[(sing.missed>=2)&(sing.side=='under')])
t('T5','big fav starters under',sing[(sing.em>=8)&ok&(sing.strt_rate>=.7)&(sing.side=='under')])
t('T6','blowout bench overs',sing[(sing.em.abs()>=8)&ok&(sing.strt_rate<.3)&sing.a10_min.between(8,20)&(sing.side=='over')])
pm=sing.mk.isin(['points','threes'])
t('T7','high pace overs',sing[ok&pm&(sing.exp_poss>=pq[1])&(sing.side=='over')])
t('T8','low pace unders',sing[ok&pm&(sing.exp_poss<=pq[0])&(sing.side=='under')])
t('T9','weak D points overs',sing[ok&(sing.mk=='points')&(sing.o_p_opp_pts>=dq[1])&(sing.side=='over')])
t('T10','strong D points unders',sing[ok&(sing.mk=='points')&(sing.o_p_opp_pts<=dq[0])&(sing.side=='under')])
t('T11','minutes surge overs',sing[((sing.a3_min-sing.aS_min)>=4)&(sing.side=='over')])
t('T13','teammate star absent overs',sing[(sing.stars_out>=1)&sing.aS_min.between(15,32)&(sing.side=='over')])
cb=C[C.mk.isin(['points_rebounds','points_assists','rebounds_assists','pra'])]
t('T14','combo unders',cb[cb.side=='under'])
bands=[(-200,-150),(-149,-111),(-110,109),(110,200)]
for lo,hi in bands:
    for sd in('over','under'):
        t(f'T15_{lo}_{hi}_{sd[0]}',f'price band {lo}..{hi} {sd}',C[C.price.between(lo,hi)&(C.side==sd)])
for mk in ['points','rebounds','assists','threes']:
    for sd in('over','under'): t(f'T16_{mk[:3]}_{sd[0]}',f'{mk} {sd}',C[(C.mk==mk)&(C.side==sd)])
bk={'assists':[(0,2.5),(3.5,6.5),(7.5,99)],'rebounds':[(0,4.5),(5.5,9.5),(10.5,99)],'points':[(0,12.5),(13.5,20.5),(21.5,27.5),(28.5,99)],'threes':[(0,.5),(1.5,1.5),(2.5,2.5),(3.5,99)]}
for mk,l in bk.items():
    for lo,hi in l:
        for sd in('over','under'):
            t(f'T17_{mk[:3]}_{lo}-{hi}_{sd[0]}',f'{mk} line {lo}-{hi} {sd}',C[(C.mk==mk)&C.line.between(lo,hi)&(C.side==sd)])
P=C[C.pin_fair.notna()].copy();P['evp']=P.pin_fair/P.pip-1
for lo,hi in [(-9,-.08),(-.08,-.06),(-.06,-.04),(-.04,-.02),(-.02,0),(0,9)]:
    t(f'T18_{lo}_{hi}','EV vs Pin band',P[(P.evp>=lo)&(P.evp<hi)])
print(len(R))
C.to_pickle('/tmp/C.pkl')
