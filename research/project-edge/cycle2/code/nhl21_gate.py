"""NHL-21 gate: count qualifying bets from PRICES ONLY (no results touched). Dates <= 2026-12-22."""
import json, glob, math
from scipy.stats import poisson
from scipy.optimize import brentq
D = '/home/user/Hot-Prop-Homies/sports/nhl/data/'
def fair2(a, b):
    pa = (100/(a+100) if a > 0 else -a/(-a+100)); pb = (100/(b+100) if b > 0 else -b/(-b+100)); return pa/(pa+pb)
def skel(lh, la, N=20):
    ph = [poisson.pmf(i, lh) for i in range(N)]; pa = [poisson.pmf(i, la) for i in range(N)]
    return lambda f: sum(ph[i]*pa[j] for i in range(N) for j in range(N) if f(i-j))
def model(T_pt, p_over, p_home):
    pt = T_pt
    mu = brentq(lambda m: 1 - poisson.cdf(math.floor(pt), m) - p_over, 0.5, 15)
    def home(x):
        lh = x*mu; S = skel(lh, mu-lh); return S(lambda d: d > 0) + 0.5*S(lambda d: d == 0)
    x = brentq(lambda x: home(x) - p_home, 0.05, 0.95)
    return skel(x*mu, (1-x)*mu)
def be(p): return 100/(p+100) if p > 0 else -p/(-p+100)
def cands():
    out = []
    for f in sorted(glob.glob(D + 'featured/*.json')):
        d = f[-15:-5]
        if d > '2026-12-22': continue
        j = json.load(open(f)); seen = set()
        for s in j['snaps']:
            for gid, g in s['games'].items():
                if gid in seen: continue
                hr = g['books'].get('hardrockbet')
                if not hr or not all(k in hr for k in ('h2h', 'spreads', 'totals')): continue
                try:
                    h2 = {o['name']: o['price'] for o in hr['h2h']['outcomes']}
                    sp = hr['spreads']['outcomes']; tt = {o['name']: o for o in hr['totals']['outcomes']}
                    names = list(h2)
                    seen.add(gid)
                    out.append((d, gid, g['away'], g['home'], h2, sp, tt, s['at']))
                except Exception: pass
    return out
if __name__ == '__main__':
    import collections
    c = cands(); print('games with HR h2h+spread+total, first snap', len(c))
    n = collections.Counter(); ng = 0
    rows = []
    for d, gid, aw, hm, h2, sp, tt, at in c:
        # home name = the team in spreads with point +/-1.5 mapping: need names; skip if cannot map
        if len(sp) != 2 or abs(abs(sp[0].get('point', 0)) - 1.5) > 1e-9: continue
        ng += 1
    print('with main 1.5 spread', ng)

ABBR = {'Anaheim Ducks':'ANA','Boston Bruins':'BOS','Buffalo Sabres':'BUF','Calgary Flames':'CGY','Carolina Hurricanes':'CAR','Chicago Blackhawks':'CHI','Colorado Avalanche':'COL','Columbus Blue Jackets':'CBJ','Dallas Stars':'DAL','Detroit Red Wings':'DET','Edmonton Oilers':'EDM','Florida Panthers':'FLA','Los Angeles Kings':'LAK','Minnesota Wild':'MIN','Montreal Canadiens':'MTL','Montréal Canadiens':'MTL','Nashville Predators':'NSH','New Jersey Devils':'NJD','New York Islanders':'NYI','New York Rangers':'NYR','Ottawa Senators':'OTT','Philadelphia Flyers':'PHI','Pittsburgh Penguins':'PIT','San Jose Sharks':'SJS','Seattle Kraken':'SEA','St. Louis Blues':'STL','St Louis Blues':'STL','Tampa Bay Lightning':'TBL','Toronto Maple Leafs':'TOR','Utah Mammoth':'UTA','Utah Hockey Club':'UTA','Vancouver Canucks':'VAN','Vegas Golden Knights':'VGK','Washington Capitals':'WSH','Winnipeg Jets':'WPG'}
def bets_prices():
    out = []
    for d, gid, aw, hm, h2, sp, tt, at in cands():
        try:
            hn = [n for n in h2 if ABBR.get(n) == hm][0]; an = [n for n in h2 if ABBR.get(n) == aw][0]
            ov, un = tt['Over'], tt['Under']
            S = model(ov['point'], fair2(ov['price'], un['price']), fair2(h2[hn], h2[an]))
            spd = {o['name']: o for o in sp}
            if abs(abs(spd[hn]['point']) - 1.5) > 1e-9: continue
            fh = fair2(spd[hn]['price'], spd[an]['price'])
            hp = spd[hn]['point']
            ph = S(lambda x: x >= 2) if hp < 0 else 1 - S(lambda x: x <= -2)
            for nm, imp, fr, side in ((hn, ph, fh, 'home'), (an, 1 - ph - 0, 1 - fh, 'away')):
                pass
            pa = 1 - ph  # complement: spread sides are complements except no pushes at 1.5
            for side, imp, fr, o in (('home', ph, fh, spd[hn]), ('away', pa, 1 - fh, spd[an])):
                if imp - fr >= 0.04 and o['price'] >= -200:
                    out.append(dict(date=d, gid=gid, home=hm, away=aw, side=side, point=o['point'], price=o['price'], gap=imp - fr))
        except Exception as e:
            continue
    return out
if __name__ == '__main__':
    b = bets_prices()
    E = [x for x in b if x['date'] <= '2026-11-19']; V = [x for x in b if x['date'] >= '2026-11-21']
    print('qualifying bets pooled', len(b), 'E', len(E), 'V', len(V))
