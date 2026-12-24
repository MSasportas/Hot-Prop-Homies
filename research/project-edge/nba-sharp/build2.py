import json,glob,gzip,collections,numpy as np,pandas as pd
D='/home/user/Hot-Prop-Homies/sports/nba/data/'
def ip(p): return 100/(p+100) if p>0 else -p/(-p+100)
def fair(po,pu):
    a,b=ip(po),ip(pu);return a/(a+b),a+b-1
BK=['pinnacle','novig','prophetx','draftkings','fanduel','betmgm','espnbet','betonlineag','betrivers']
rows=[]
for f in sorted(glob.glob(D+'odds/*.json')):
    d=json.load(open(f))
    for fx in d['fetches']:
        if fx['read'] not in('B','C','D','A'): continue
        for mk,mv in fx['markets'].items():
            m=collections.defaultdict(dict)
            for o in mv['outcomes']: m[(o['pid'],o['line'])][o['side']]=o['price']
            ob={}
            for bk,bm in fx['others'].items():
                if mk in bm:
                    mm=collections.defaultdict(dict)
                    for o in bm[mk]['outcomes']: mm[(o['pid'],o['line'])][o['side']]=(o['price'])
                    ob[bk]=(mm,bm[mk].get('last_update'))
            for (pid,line),pp in m.items():
                if 'over' not in pp or 'under' not in pp: continue
                r=dict(date=d['date'],gid=fx['game_id'],read=fx['read'],mk=mk,pid=pid,line=line,at=fx['at'])
                for bk in BK:
                    if bk in ob and (pid,line) in ob[bk][0]:
                        q=ob[bk][0][(pid,line)]
                        if 'over' in q and 'under' in q:
                            fo,h=fair(q['over'],q['under']);r['f_'+bk]=fo;r['h_'+bk]=h;r['u_'+bk]=ob[bk][1]
                rows.append(r)
pd.DataFrame(rows).to_pickle('/tmp/books.pkl');print(len(rows))
