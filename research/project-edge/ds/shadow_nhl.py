import json,glob,pandas as pd,sys
R='/home/user/Hot-Prop-Homies'
def build():
    rows=[]
    for f in sorted(glob.glob(f'{R}/sports/nhl/data/shadow/*.json')):
        d=json.load(open(f)); 
        for r in d['rows']:
            o=r.get('open') or {}; c=r.get('close') or {}; res=r.get('result') or {}; x=r['ctx']
            rows.append(dict(date=d['date'],game_id=r['game_id'],market=r['market'],pid=r['pid'],name=r['name'],line=r['line'],src=r.get('src'),
              n_reads=r.get('n_reads'),home=x.get('home'),team=x.get('team'),opp=x.get('opp'),start=x.get('start'),pos=x.get('pos'),thin=x.get('thin'),
              b2b=x.get('team_b2b'),sitting=x.get('sitting'),toi_drop=x.get('toi_drop'),n_hist=x.get('n_hist'),
              o_at=o.get('at'),o_pull=o.get('pull'),o_over=o.get('over'),o_under=o.get('under'),o_fair=o.get('fair_over'),o_hold=o.get('hold'),o_model=o.get('model_p_over'),o_cons=o.get('cons_fair_over_med'),o_pin=o.get('pin_fair_over'),o_nb=o.get('cons_books'),o_rules=o.get('rules'),o_stale=o.get('stale'),o_hrvc=o.get('hr_vs_consensus'),
              c_at=c.get('at'),c_pull=c.get('pull'),c_over=c.get('over'),c_under=c.get('under'),c_fair=c.get('fair_over'),c_cons=c.get('cons_fair_over_med'),c_pin=c.get('pin_fair_over'),c_model=c.get('model_p_over'),c_rules=c.get('rules'),c_nb=c.get('cons_books'),
              actual=res.get('actual'),r_over=res.get('over'),r_under=res.get('under')))
    return pd.DataFrame(rows)
if __name__=='__main__':
    d=build(); d.to_pickle('/tmp/nhl_shadow.pkl'); print(d.shape); print(d.market.value_counts()); print(d.src.value_counts()); print(d.r_over.value_counts(dropna=False)); print(d.o_rules.value_counts(dropna=False).head(10)); print(d.groupby('date').size().tail(12))
