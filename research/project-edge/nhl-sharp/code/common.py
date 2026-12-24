"""Shared loader for Project Edge NHL Sharp cycle 1. Read-only on the repo."""
import json, glob, math
import numpy as np, pandas as pd
D = '/home/user/Hot-Prop-Homies/sports/nhl/data/'
EXPLORE_END = '2026-11-19'   # explore: dates <= this; validation: dates >= 2026-11-21 (frozen before any test)
VAL_START = '2026-11-21'

def dec(p):  # American -> profit per 1u on win
    return p / 100 if p > 0 else 100 / -p

def load():
    out = []
    for f in sorted(glob.glob(D + 'shadow/*.json')):
        d = json.load(open(f))
        for r in d['rows']:
            o, c, x, res = r['open'], r['close'], r['ctx'], r['result']
            if res['over'] == 'VOID' or res['actual'] is None:
                continue
            row = dict(date=d['date'], gid=r['game_id'], pid=r['pid'], market=r['market'], line=r['line'], src=r['src'],
                       home=x['home'], team=x['team'], opp=x['opp'], start=x['start'], pos=x['pos'],
                       t_rest=x['team_rest_days'], o_rest=x['opp_rest_days'], t_b2b=x['team_b2b'], o_b2b=x['opp_b2b'],
                       toi5=x['toi_last5'], toi_s=x['toi_season'], n_hist=x['n_hist'], n_season=x['n_season'],
                       actual=res['actual'],
                       o_over=o['over'], o_under=o['under'], o_fair=o['fair_over'], o_hold=o['hold'], o_pull=o['pull'], o_at=o['at'],
                       c_over=c['over'], c_under=c['under'], c_fair=c['fair_over'], c_pull=c['pull'],
                       o_lineup=o.get('lineup'), c_lineup=c.get('lineup'),
                       cons_med=o.get('cons_fair_over_med'), pin=o.get('pin_fair_over'), hr_vs=o.get('hr_vs_consensus'),
                       cons_n=o.get('cons_books'),
                       go_name=(o.get('goalie_opp') or {}).get('name'), go_stat=(o.get('goalie_opp') or {}).get('status'),
                       gown_name=(o.get('goalie_own') or {}).get('name'), gown_stat=(o.get('goalie_own') or {}).get('status'),
                       gc_name=(c.get('goalie_opp') or {}).get('name'), gcown_name=(c.get('goalie_own') or {}).get('name'),
                       cons_c=c.get('cons_fair_over_med'), stale_ev=r.get('stale_events'))
            row['over_w'] = 1 if res['over'] == 'W' else 0
            out.append(row)
    df = pd.DataFrame(out)
    df['split'] = np.where(df.date <= EXPLORE_END, 'E', np.where(df.date >= VAL_START, 'V', 'gap'))
    return df

def bets(df, side, at='o'):
    """Return frame of bets on `side` at open ('o') or close ('c') price, price gate -200, units + fair prob at close."""
    d = df.copy()
    price = d[f'{at}_over'] if side == 'over' else d[f'{at}_under']
    win = d.over_w if side == 'over' else 1 - d.over_w
    d['price'] = price
    d = d[d.price >= -200]
    win = win.loc[d.index]
    d['units'] = np.where(win == 1, d.price.map(dec), -1.0)
    d['win'] = win
    d['side'] = side
    cf = d.c_fair if side == 'over' else 1 - d.c_fair
    d['close_fair'] = cf
    d['be'] = d.price.map(lambda p: 100/(p+100) if p > 0 else -p/(-p+100))
    d['clv'] = d.close_fair - d.be   # close fair prob minus price breakeven
    return d

def summ(b, key='date'):
    n = len(b)
    if n < 2: return dict(n=n, roi=np.nan, lb90=np.nan, hit=np.nan, clv=np.nan, units=0)
    roi = b.units.mean()
    g = b.groupby(key).units.agg(['sum', 'count'])
    # cluster-robust SE of mean (ratio estimator)
    resid = g['sum'] - roi * g['count']
    se = math.sqrt((resid**2).sum() * len(g) / max(len(g)-1, 1)) / n
    return dict(n=n, roi=roi, se=se, lb90=roi - 1.645*se, hit=b.win.mean(), be=b.be.mean(), clv=b.clv.mean(), units=b.units.sum())
