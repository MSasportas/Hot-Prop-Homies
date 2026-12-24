import json,gzip,pandas as pd,numpy as np
D='/home/user/Hot-Prop-Homies/sports/nba/data/'
df=pd.read_pickle('/tmp/props.pkl')
box=pd.DataFrame(json.load(gzip.open(D+'state/box/players_2026-27.json.gz')))
tb=pd.DataFrame(json.load(gzip.open(D+'state/box/teams_2026-27.json.gz')))
tb['d']=pd.to_datetime(tb['date'])
tb=tb.sort_values(['team','d','game']).reset_index(drop=True)
tb['poss']=tb.fga+0.44*tb.fta+tb.tov-tb.oreb
# opponent stats merged
o=tb[['game','team','pts','poss','reb','ast','fg3m']].rename(columns={'team':'opp','pts':'opp_pts','poss':'opp_poss','reb':'opp_reb','ast':'opp_ast','fg3m':'opp_fg3m'})
tb=tb.merge(o,on=['game','opp'])
tb['margin']=tb.pts-tb.opp_pts
g=tb.groupby('team')
for c in ['pts','opp_pts','poss','margin','opp_reb','opp_ast','opp_fg3m']:
    tb['p_'+c]=g[c].transform(lambda s:s.shift(1).expanding().mean())
tb['p_n']=g.cumcount()
tb['prev_d']=g['d'].shift(1);tb['prev2_d']=g['d'].shift(2);tb['prev3_d']=g['d'].shift(3)
tb['rest']=(tb.d-tb.prev_d).dt.days
tb['g4']=((tb.d-tb.prev3_d).dt.days<=3).astype(float)  # 4 games in 4 nights incl this? <=3 days since 3 games ago
tb['g3in4']=((tb.d-tb.prev2_d).dt.days<=3).astype(float)
tf=tb[['game','team','rest','g3in4','p_pts','p_opp_pts','p_poss','p_margin','p_n','p_opp_reb','p_opp_ast','p_opp_fg3m']]
tf=tf.rename(columns={c:'t_'+c for c in tf.columns if c not in('game','team')})
# opp features
of=tf.rename(columns={'team':'opp'});of=of.rename(columns={c:c.replace('t_','o_') for c in of.columns if c.startswith('t_')})
box['d']=pd.to_datetime(box['date'])
box['pra']=box.pts+box.reb+box.ast
box=box.sort_values(['pid','d','game'])
box['pl']=box.dnp.astype(int)
gp=box.groupby('pid')
pl=box[~box.dnp].copy()
pl=pl.sort_values(['pid','d'])
gq=pl.groupby('pid')
for s in ['pts','reb','ast','fg3m','pra','min']:
    pl['a10_'+s]=gq[s].transform(lambda x:x.shift(1).rolling(10,min_periods=5).mean())
    pl['a3_'+s]=gq[s].transform(lambda x:x.shift(1).rolling(3,min_periods=3).mean())
    pl['aS_'+s]=gq[s].transform(lambda x:x.shift(1).expanding(min_periods=5).mean())
pl['np']=gq.cumcount()
pl['strt_rate']=gq['starter'].transform(lambda x:x.shift(1).expanding(min_periods=3).mean().astype(float))
pl['prev_game_d']=gq['d'].shift(1)
# team games missed before this game: team games between prev_game_d and d
tg=tb[['team','d']].drop_duplicates()
def missed(r):
    return 0
tdates={t:np.sort(x.d.values) for t,x in tg.groupby('team')}
mis=[]
for team,d,pg in zip(pl.team,pl.d,pl.prev_game_d):
    arr=tdates[team]
    if pd.isna(pg): mis.append(np.nan);continue
    mis.append(int(((arr>np.datetime64(pg))&(arr<np.datetime64(d))).sum()))
pl['missed']=mis
keep=['pid','game','a10_pts','a10_reb','a10_ast','a10_fg3m','a10_pra','a10_min','a3_min','aS_min','aS_pts','aS_reb','aS_ast','aS_fg3m','aS_pra','a3_pts','a3_reb','a3_ast','a3_fg3m','np','strt_rate','missed','starter','pos']
pl=pl[keep].rename(columns={'game':'gid','starter':'starter_f'})
df=df.merge(pl,on=['pid','gid'],how='left')
# team/opp
gm=tb[['game','team','opp']].rename(columns={'game':'gid'})
df=df.merge(tf.rename(columns={'game':'gid'}),on=['gid','team'],how='left')
df=df.merge(gm,on=['gid','team'],how='left')
df=df.merge(of.rename(columns={'game':'gid'}),on=['gid','opp'],how='left')
df.to_pickle('/tmp/feat.pkl')
print(df.shape,df.t_rest.notna().mean(),df.a10_pts.notna().mean(),df.opp.notna().mean())
