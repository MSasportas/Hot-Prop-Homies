import json,glob,gzip,collections,pickle,os
import pandas as pd,numpy as np
D='/home/user/Hot-Prop-Homies/sports/nba/data/'
box=json.load(gzip.open(D+'state/box/players_2026-27.json.gz'))
STAT={'points':'pts','rebounds':'reb','assists':'ast','threes':'fg3m'}
act={}
for b in box:
    if b['dnp']: continue
    s={'pts':b['pts'],'reb':b['reb'],'ast':b['ast'],'fg3m':b['fg3m']}
    s['points_rebounds']=b['pts']+b['reb'];s['points_assists']=b['pts']+b['ast'];s['rebounds_assists']=b['reb']+b['ast'];s['pra']=b['pts']+b['reb']+b['ast']
    act[(b['game'],b['pid'])]=(s,b)
sched={}
for d,l in json.load(open(D+'state/schedule.json'))['days'].items():
    for g in l: sched[g['id']]=g
def ip(p): return 100/(p+100) if p>0 else -p/(-p+100)
def fair(po,pu):
    a,b=ip(po),ip(pu);return a/(a+b),a+b-1
rows=[]
def pairs(outs):
    m=collections.defaultdict(dict)
    for o in outs: m[(o['pid'],o['line'])][o['side']]=o['price']
    return m
for f in sorted(glob.glob(D+'odds/*.json')):
    d=json.load(open(f))
    for fx in d['fetches']:
        gid=fx['game_id']
        st=sched.get(gid)
        tip=pd.Timestamp(st['start']) if st else None
        at=pd.Timestamp(fx['at'])
        mtt=(tip-at).total_seconds()/60 if tip is not None else np.nan
        for mk,mv in fx['markets'].items():
            hr=pairs(mv['outcomes'])
            oth={}
            for bk,bm in fx['others'].items():
                if mk in bm: oth[bk]=pairs(bm[mk]['outcomes'])
            names={o['pid']:(o['name'],o['team']) for o in mv['outcomes']}
            for (pid,line),pp in hr.items():
                if 'over' not in pp or 'under' not in pp: continue
                fo,hold=fair(pp['over'],pp['under'])
                fairs={};lines={}
                for bk,bp in oth.items():
                    # book main line for pid = line of any entry with both sides nearest
                    c=[(k[1],v) for k,v in bp.items() if k[0]==pid and 'over' in v and 'under' in v]
                    for l2,v in c: lines.setdefault(bk,[]).append(l2)
                    if (pid,line) in bp and 'over' in bp[(pid,line)] and 'under' in bp[(pid,line)]:
                        fairs[bk]=fair(bp[(pid,line)]['over'],bp[(pid,line)]['under'])
                pin=fairs.get('pinnacle')
                others=[v[0] for k,v in fairs.items() if k!='hardrockbet']
                a=act.get((gid,pid))
                stat=a[0].get(STAT.get(mk,mk)) if a else None
                nm,tm=names[pid]
                rows.append(dict(date=d['date'],gid=gid,read=fx['read'],mtt=mtt,mk=mk,pid=pid,name=nm,team=tm,home=(tm==fx['home']),
                  line=line,po=pp['over'],pu=pp['under'],hold=hold,fo_hr=fo,pin_fo=pin[0] if pin else np.nan,pin_hold=pin[1] if pin else np.nan,
                  n_oth=len(others),med_fo=float(np.median(others)) if others else np.nan,mean_fo=float(np.mean(others)) if others else np.nan,
                  sd_fo=float(np.std(others)) if len(others)>1 else np.nan,
                  fair_fd=fairs.get('fanduel',(np.nan,))[0],fair_dk=fairs.get('draftkings',(np.nan,))[0],fair_nov=fairs.get('novig',(np.nan,))[0],
                  stat=stat,min=a[1]['min'] if a else None,played=a is not None,
                  other_lines=json.dumps({k:sorted(set(v)) for k,v in lines.items() if k in('pinnacle','draftkings','fanduel')})))
df=pd.DataFrame(rows)
df.to_pickle('/tmp/props.pkl')
print(len(df),df.groupby('read').size())
