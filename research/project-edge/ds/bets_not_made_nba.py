"""NBA bets-not-made (family E). Universe = shadow `solo` rows (Hard Rock lines where Pinnacle moved >= min_move between reads; the pin_solo
candidate set BEFORE the EV gate). Graded from box score (dnp => dropped). Cells S1-S8 pre-declared in PREREG.md:
S1 ev_vs_pin>=0 (the live rule replay) ; S2 ev_vs_pin<0 (rejected: HR worse than Pinnacle fair) ; S3 ev in [-3%,0) near-miss ; S4 ev>=2% ;
S5 rule-pass & |pin move|>=4pts ; S6 rule-pass over ; S7 rule-pass under ; S8 rule-pass, price worse than -130 excluded (<=+/-... heavy-fav test).
One row per (game,pid,market,line,side): first read where the cell's condition holds. Primary = validate+holdout (>=2026-11-23)."""
import sys,json,glob,gzip; sys.path.insert(0,'/mnt/project-files/research/project-edge/ds')
import pandas as pd,numpy as np
from stats_lib import *
OUT='/mnt/project-files/research/project-edge/ds/'
rows=[]
for f in sorted(glob.glob('/home/user/Hot-Prop-Homies/sports/nba/data/shadow/*.json')):
    d=json.load(open(f))
    for r in d.get('solo',[]): r=dict(r); r['slate']=d['slate']; rows.append(r)
s=pd.DataFrame(rows); print(len(s),s.slate.min(),s.slate.max(),s.rule.value_counts().to_dict() if 'rule' in s else '')
b=pd.DataFrame(json.load(gzip.open('/home/user/Hot-Prop-Homies/sports/nba/data/state/box/players_2026-27.json.gz')))
b=b[~b.dnp]; stat={'points':'pts','rebounds':'reb','assists':'ast','threes':'fg3m'}
s=s[s.market.isin(stat)&s.price.notna()].copy(); s['actual']=np.nan
bb=b.set_index(['date','pid'])
def actual(r):
    try: return bb.loc[(r.slate,r.pid),stat[r.market]]
    except KeyError: return np.nan
# box game date = slate date; vectorised join
for m,c in stat.items():
    x=b[['date','pid',c]].rename(columns={c:'act','date':'slate'}); mm=s.market==m
    s.loc[mm,'actual']=s[mm].merge(x,on=['slate','pid'],how='left').act.values
s=s[s.actual.notna()].copy(); print('with box result',len(s))
s['res']=np.where(s.actual==s.line,'P',np.where((s.actual>s.line)==(s.side=='over'),'W','L')); s=s[s.res.isin(['W','L'])]
s['profit']=np.where(s.res=='W',dec(s.price.values)-1,-1.0); s['night']=s.slate; s['id']=s.slate+s.game_id.astype(str)+s.pid+s.market+s.line.astype(str)+s.side
s=s[(s.price>=-200)&(s.hold_max.isna() if 'hold_max' in s else True)] if False else s[s.price>=-200]
s=s.sort_values('at'); s['move']=(s.pin_after-s.pin_before).abs()
cells={'S1 ev_vs_pin>=0 (rule replay)':s.ev_vs_pin>=0,'S2 ev_vs_pin<0 (rejected)':s.ev_vs_pin<0,'S3 near-miss ev -3..0%':(s.ev_vs_pin<0)&(s.ev_vs_pin>=-0.03),
 'S4 ev_vs_pin>=2%':s.ev_vs_pin>=0.02,'S5 rule-pass & pin move>=4pts':(s.ev_vs_pin>=0)&(s.move>=0.04),'S6 rule-pass over':(s.ev_vs_pin>=0)&(s.side=='over'),
 'S7 rule-pass under':(s.ev_vs_pin>=0)&(s.side=='under'),'S8 rule-pass price -130 or better excluded (juiced favs out)':(s.ev_vs_pin>=0)&(s.price>-130)}
out=[]
for k,m in cells.items():
    x=s[m].drop_duplicates('id')
    for per,sub in [('explore',x[x.slate<='2026-11-22']),('validate+holdout (PRIMARY)',x[x.slate>='2026-11-23']),('validate',x[(x.slate>='2026-11-23')&(x.slate<='2026-12-08')]),('holdout',x[x.slate>='2026-12-09'])]:
        c=cell(sub,k+' | '+per); c['period']=per; c['key']=k; out.append(c)
o=pd.DataFrame(out); prim=o[o.period.str.startswith('validate+holdout')].copy(); prim['q_BH_with_prior600']=bh(prim.p_two.values,600)
o=o.merge(prim[['cell','q_BH_with_prior600']],on='cell',how='left'); o.to_csv(OUT+'tbl_E_bets_not_made_nba.csv',index=False)
print(o[['key','period','n','hit','BE','units','roi','roi_lo95','roi_hi95','p_two','q_BH_with_prior600']].round(3).to_string())
prim['family']='E'; prim[['family','cell','n','roi','p_two']].to_pickle('/tmp/exp_E.pkl')
# gap slope for NBA: profit on ev_vs_pin, first read per id, all solo rows
u=s.drop_duplicates('id'); 

