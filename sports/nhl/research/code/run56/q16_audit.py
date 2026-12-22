import json,sys,random,collections
j=json.load(open(sys.argv[1])); B=[b for b in j['bets']['Q1b'] if b['pull']=='A' and b['side']=='under' and b['date']>='2026-10-30']
print('fields',list(B[0]))
def s(b):
    g=[x for x in b if x.get('pl') is not None]
    if not g: return 'n 0'
    c=collections.defaultdict(list)
    for x in g:c[(x['date'],x['game'])].append(x['pl'])
    k=list(c);r=random.Random(5);v=sorted((lambda q:sum(q)/len(q))([p for a in r.choices(k,k=len(k)) for p in c[a]]) for _ in range(1500))
    cl=[x['clv'] for x in b if x.get('clv') is not None]
    return 'n %d W %d %+.1fu ROI %+.1f%% CI90 [%+.1f,%+.1f] CLV %+.1f%% nights %d'%(len(g),sum(x['pl']>0 for x in g),sum(x['pl'] for x in g),100*sum(x['pl'] for x in g)/len(g),100*v[75],100*v[1424],100*sum(cl)/len(cl) if cl else 0,len({x['date'] for x in g}))
print('ALL',s(B))
for d in('2026-12-13','2026-12-14','2026-12-15','2026-12-19','2026-12-21'):print('cumulative through',d,s([b for b in B if b['date']<=d]))
for a,z in(('2026-10-30','2026-11-14'),('2026-11-15','2026-11-30'),('2026-12-01','2026-12-21')):print(a,z,s([b for b in B if a<=b['date']<=z]))
c=collections.Counter((b['date'],b['game'],b['pid']) for b in B);print('repeat player-nights',sum(v>1 for v in c.values()),'of',len(c))
first={}
for b in B:first.setdefault((b['date'],b['game'],b['pid']),b)
print('one per player-night',s(list(first.values())))
print('nights with bets',len({b['date'] for b in B}), 'per night',collections.Counter(b['date'][:7] for b in B))
