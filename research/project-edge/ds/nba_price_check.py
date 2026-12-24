import json,pandas as pd,collections,os
R='/home/user/Hot-Prop-Homies/sports/nba/data/odds/'
d=pd.read_pickle('/tmp/nba_picks.pkl'); res=collections.Counter(); bad=[]
cache={}
for _,r in d.iterrows():
    f=R+r.slate+'.json'
    if not os.path.exists(f): res['no_odds_file']+=1; continue
    if f not in cache: cache[f]=json.load(open(f))['fetches']
    hit=None
    for fe in cache[f]:
        if str(fe['game_id'])!=str(r.game_id): continue
        if fe.get('at')!=r.price_at and fe.get('at')!=r.shown_at: continue
        mk=(fe['markets'].get(r.market) or {}).get('outcomes',[])
        for o in mk:
            if str(o.get('pid'))==str(r.pid) and o['side']==r.side and o['line']==r.line: hit=o['price']; break
        if hit is not None: break
    if hit is None: res['no_match']+=1; bad.append(r.id)
    elif hit==r.price: res['match']+=1
    else: res['MISMATCH']+=1; bad.append((r.id,r.price,hit))
print(res); print(bad[:10])
