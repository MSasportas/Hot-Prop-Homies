"""Project Edge NHL Sharp c1. PRE-DECLARED before running:
 split: explore (E) = dates <= 2026-11-19, validation (V) = dates >= 2026-11-21 (2026-11-20 had no games; no gap rows).
 bet price = Hard Rock FIRST read of the day for that line (open), price gate >= -200, flat 1u, VOID excluded.
 screen = every (market-line group x side x feature level) cell listed in FEATURES; ALL cells counted as tests.
 promote to validation iff E: n>=150 and ROI>=+2%.  PASS iff V: n>=150, ROI>0, day-clustered 90% LB>0, and V mean clv(close fair - breakeven)>=0 baseline-adjusted
 (we report clv; baseline clv for a random bet is about -hold/2 so we also report clv minus the group's baseline).
 No thresholds changed after seeing results."""
import sys; sys.path.insert(0, '.')
from common import *
import itertools, json
df = load()
df['hour'] = df.start.str[11:13].astype(int) + df.start.str[14:16].astype(int)/60
df['dow'] = pd.to_datetime(df.date).dt.dayofweek
df['slate_n'] = df.groupby('date').gid.transform('nunique')
df['rest_adv'] = df.t_rest - df.o_rest
df['toi_d'] = df.toi5 - df.toi_s
df['grp'] = np.where(df.market == 'points', 'pts0.5', 'sog' + df.line.astype(str))
df = df[df.grp.isin(['pts0.5', 'sog1.5', 'sog2.5', 'sog3.5'])]
# goalie status: expanding starter share per team (no look-ahead)
g = df[df.gcown_name.notna()][['date', 'team', 'gcown_name']].drop_duplicates()
g = g.sort_values('date')
share = {}
hist = {}
for d, sub in g.groupby('date'):
    for _, r in sub.iterrows():
        h = hist.setdefault(r.team, {})
        tot = sum(h.values())
        share[(d, r.team, r.gcown_name)] = (h.get(r.gcown_name, 0) / tot if tot >= 10 else np.nan)
    for _, r in sub.iterrows():
        h = hist.setdefault(r.team, {}); h[r.gcown_name] = h.get(r.gcown_name, 0) + 1
df['own_share'] = [share.get((d, t, n), np.nan) for d, t, n in zip(df.date, df.team, df.gcown_name)]
df['opp_share'] = [share.get((d, t, n), np.nan) for d, t, n in zip(df.date, df.opp, df.gc_name)]
df['hold_q'] = df.groupby('grp').o_hold.transform(lambda s: pd.qcut(s, 3, labels=['lo', 'mid', 'hi'], duplicates='drop'))
FEATURES = {
 'pos=D': df.pos == 'D', 'pos=F': df.pos == 'F',
 'home': df.home, 'away': ~df.home,
 'team_b2b': df.t_b2b, 'opp_b2b': df.o_b2b, 'opp_b2b_not_team': df.o_b2b & ~df.t_b2b,
 'rest_adv>=1': df.rest_adv >= 1, 'rest_adv<=-1': df.rest_adv <= -1,
 'matinee(<17h)': df.hour < 17, 'late(>=21h ET)': df.hour >= 21,
 'weekend(Sat/Sun)': df.dow >= 5, 'Mon-Tue': df.dow.isin([0, 1]),
 'light_slate(<=5g)': df.slate_n <= 5, 'heavy_slate(>=10g)': df.slate_n >= 10,
 'open_pull=A': df.o_pull == 'A', 'open_pull=B': df.o_pull == 'B',
 'lineup_in_at_open': df.o_lineup == 'in', 'lineup_unknown_at_open': df.o_lineup == 'unknown',
 'hold_lo': df.hold_q == 'lo', 'hold_hi': df.hold_q == 'hi',
 'toi_up>=1min': df.toi_d >= 1, 'toi_down<=-1min': df.toi_d <= -1,
 'early_season(n_season<=15)': df.n_season <= 15,
 'opp_goalie_backup(<35% starts)': df.opp_share < 0.35, 'own_goalie_backup(<35%)': df.own_share < 0.35,
 'goalie_opp_changed_open_to_close': (df.go_name.notna() & df.gc_name.notna() & (df.go_name != df.gc_name)),
 'over_fair>=0.60': df.o_fair >= 0.60, 'over_fair<=0.40': df.o_fair <= 0.40,
}
rows = []
for grp, side in itertools.product(['pts0.5', 'sog1.5', 'sog2.5', 'sog3.5'], ['over', 'under']):
    base = df[df.grp == grp]
    bb = bets(base, side)
    bl = {sp: summ(bb[bb.split == sp]) for sp in 'EV'}
    for fname, mask in FEATURES.items():
        m = mask.reindex(bb.index).fillna(False).astype(bool)
        sub = bb[m]
        e, v = summ(sub[sub.split == 'E']), summ(sub[sub.split == 'V'])
        rows.append(dict(grp=grp, side=side, feat=fname, nE=e['n'], roiE=e['roi'], nV=v['n'], roiV=v['roi'], lbV=v['lb90'], clvV=v['clv'],
                         base_clvV=bl['V']['clv'], base_roiV=bl['V']['roi'], hitV=v['hit']))
res = pd.DataFrame(rows)
res['promoted'] = (res.nE >= 150) & (res.roiE >= 0.02)
res['pass'] = res.promoted & (res.nV >= 150) & (res.roiV > 0) & (res.lbV > 0) & (res.clvV - res.base_clvV >= 0)
res.to_csv('../screen_cells.csv', index=False)
print('cells (tests):', len(res), 'with nE>=150:', (res.nE >= 150).sum(), 'promoted:', res.promoted.sum(), 'PASS:', res['pass'].sum())
pd.set_option('display.width', 250, 'display.max_columns', 30, 'display.max_rows', 200)
print(res[res.promoted].round(3).to_string())
print('\nValidation-only positives (n>=150, ROI>0) for information:')
print(res[(res.nV >= 150) & (res.roiV > 0)].round(3).to_string())
print('\nbaseline')
