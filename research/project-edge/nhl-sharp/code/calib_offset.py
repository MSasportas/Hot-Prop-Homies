"""Descriptive: is HR's proportional de-vig over prob biased vs outcomes (compare engine offsets 0.0179/0.0158/0.017)? Close-read fair too. Not a betting test."""
import sys; sys.path.insert(0,'.')
from common import *
df = load()
for grp, m, l in [('sog1.5','shots',1.5),('sog2.5','shots',2.5),('sog3.5','shots',3.5),('pts0.5','points',0.5)]:
    s = df[(df.market==m)&(df.line==l)]
    for nm, col in (('open','o_fair'),('close','c_fair')):
        d = s.over_w - s[col]; se = d.std()/np.sqrt(len(d))
        # day-cluster se
        g = d.groupby(s.date).agg(['sum','count']); mu = d.mean(); res = g['sum']-mu*g['count']; sec = np.sqrt((res**2).sum()*len(g)/(len(g)-1))/len(d)
        print(grp, nm, 'n=%d mean(actual-fair_over)=%+.4f  iid se %.4f  day-cluster se %.4f' % (len(d), mu, se, sec))
