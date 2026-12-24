"""Load Record events into a pick table (read-only). Usage: import load; df=load.picks()"""
import json, collections, pandas as pd
R='/home/user/Hot-Prop-Homies'
def picks(sport):
    shown={}; graded=collections.defaultdict(list); pulled={}; locked={}; dup=0
    for l in open(f'{R}/sports/{sport}/data/record/events.jsonl'):
        e=json.loads(l); t=e['t']
        if t=='shown':
            if e['id'] in shown: dup+=1
            shown[e['id']]=e
        elif t in('graded','regraded'): graded[e['id']].append(e)
        elif t=='pulled': pulled[e['id']]=e
        elif t=='locked': locked[e['id']]=e
    rows=[]
    for i,e in shown.items():
        p=e['pick']; g=graded.get(i,[]); last=g[-1] if g else {}
        r={**{k:v for k,v in p.items() if not isinstance(v,(dict,list))},'sport':sport,'id':i,'slate':e['slate'],'shown_at':e['at']}
        r.update(g_result=last.get('result'),g_price=last.get('price'),g_units=last.get('units'),g_actual=last.get('actual'),n_grades=len(g),
                 pulled=i in pulled,pull_code=pulled.get(i,{}).get('code'),locked=i in locked)
        rows.append(r)
    return pd.DataFrame(rows),dup
