"""Independent re-implementation of Gap+Guard step 1 from raw NHL odds files (shots, lines 1.5/2.5/3.5), pulls B and C.
Own code (does not import the repo). Output /tmp/nhl_univ.pkl : one row per (read, player, line, side)."""
import json,glob,pandas as pd,datetime as dt,statistics
R='/home/user/Hot-Prop-Homies/sports/nhl/data'
def be(a): return 100/(a+100) if a>0 else -a/(-a+100)
def dec(a): return 1+a/100 if a>0 else 1+100/-a
def iso(s): return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
def pairs(mk):
    o={}
    for x in mk.get('outcomes',[]) or []:
        if x.get('pid') is None or x.get('line') is None: continue
        p=o.setdefault((x['pid'],x['line']),{'over':None,'under':None,'name':x.get('name'),'team':x.get('team')}); p[x['side']]=x['price']
    return o
rows=[]
for f in sorted(glob.glob(R+'/odds/*.json')):
    d=json.load(open(f))
    for fe in d['fetches']:
        if fe['pull'] not in('B','C') or 'others' not in fe: continue
        at=iso(fe['at'])
        hr=pairs(fe['markets'].get('shots') or {})
        oth={}
        for book,mks in (fe.get('others') or {}).items():
            mk=(mks or {}).get('shots')
            if not mk: continue
            lu=mk.get('last_update')
            if not lu or (at-iso(lu)).total_seconds()/60>=60: continue
            for k,p in pairs(mk).items():
                if p['over'] is None or p['under'] is None: continue
                h=be(p['over'])+be(p['under'])-1
                if not(0<=h<=0.15): continue
                oth.setdefault(k,{})[book]=be(p['over'])/(be(p['over'])+be(p['under']))
        for (pid,line),p in hr.items():
            if p['over'] is None or p['under'] is None: continue
            fo=oth.get((pid,line),{})
            n=len(fo); med=statistics.median(fo.values()) if n else None; pin=fo.get('pinnacle')
            for side in('over','under'):
                price=p[side]; mf=None if med is None else (med if side=='over' else 1-med)
                pf=None if pin is None else (pin if side=='over' else 1-pin)
                rows.append(dict(date=d['date'],game_id=fe['game_id'],pull=fe['pull'],at=fe['at'],pid=pid,name=p['name'],team=p['team'],line=line,side=side,price=price,
                    hr_hold=be(p['over'])+be(p['under'])-1,n_books=n,mfair=mf,gap_ev=None if mf is None else mf*dec(price)-1,pin_ev=None if pf is None else pf*dec(price)-1,
                    pin_fair=pf,disp=(statistics.pstdev(fo.values()) if n>1 else None)))
df=pd.DataFrame(rows)
df.to_pickle('/tmp/nhl_univ_raw.pkl'); print(df.shape)
