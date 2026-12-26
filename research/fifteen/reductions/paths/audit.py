"""Check the local rows by directly counting incidences in small union closures."""
import json,sys
from pathlib import Path
from math import comb,lcm
from collections import Counter
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from system import setup
if not __debug__:raise RuntimeError('enable assertions')
for name in ['P3','D3']:
    data=json.loads((HERE/(name+'.json')).read_text())
    n=len(data['weights']); r=15-n;full=2**n-1
    top=32767
    masks=[]
    for s in range(1<<n):
        masks.append(min(sum(1<<p[i] for i in range(n) if s>>i&1) for p in data['permutations']))
    size=Counter(masks)
    rows=setup(name,audit=True)
    keys=set().union(*rows)
    def label(x):return (1,(x>>n).bit_count(),masks[x&full])
    def den(v):
        if not v:return 1
        if v[0]==1:return comb(r,v[1])*size[v[2]]
        _,(_,a,s),(_,i,t),h=v
        assert s in (0,full)
        return comb(r,a)*comb(a,h)*comb(r-a,i-h)*size[t]
    scale=lcm(*map(den,keys))
    for add in [[],[7<<n, (3<<n)|3, (24<<n)|12],[(15<<n), (120<<n), (9<<n)|20, (112<<n)|1]]:
        F={0}
        for x in data['triples']+add+[top^(1<<j) for j in range(15)]:
            F|={x|z for z in F}
        counts=Counter(label(x)for x in F)
        counts[()]=1
        for x in F:
            if (x&full) not in (0,full):continue
            for y in F:
                a,b=label(x),label(y)
                if b[2] in (0,full) and b<a:continue
                counts[2,a,b,((x&y)>>n).bit_count()]+=1
        vals={k:counts[k]*(scale//den(k)) for k in keys}
        assert max(vals.values())==scale
        for row in rows:
            assert sum(vals[k]*w for k,w in row.items())<=0,(name,row)
        print('Audit',name,len(F),'members,',len(rows),'local inequalities')
