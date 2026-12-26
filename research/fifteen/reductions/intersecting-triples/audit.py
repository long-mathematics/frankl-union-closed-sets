"""Diagnostics on explicit union closures. These examples have frequent points."""
import sys,json
from math import comb,lcm,perm
from collections import Counter
from functools import cache
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if not __debug__:raise RuntimeError('Enable assertions')
import system,large

@cache
def pair_sum(a,b,c,d,t):
    # Numbers of available points with bit patterns 11,00,10,01.
    # Choose the first oriented pair and recurse on remaining points.
    if t==0:return 1
    value=0
    if a and b:value+=a*b*pair_sum(a-1,b-1,c,d,t-1)
    if c and d:value-=c*d*pair_sum(a,b,c-1,d-1,t-1)
    return value

for n in range(3,12):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                d=n-a-b-c
                for t in range(1,n//2+1):
                    assert pair_sum(a,b,c,d,t)==sum((-1)**j*comb(t,j)*perm(a,t-j)*perm(b,t-j)*perm(c,j)*perm(d,j) for j in range(t+1))
print('Pair coefficients verified through 11 exterior points')

def run(name,marked):
    d=json.loads((HERE/(name+'.json')).read_text())
    n=len(d['weights'])
    r=15-n-int(marked)
    b=2**n-1
    top=(1<<15)-1
    anchors=(0,b,2*b+1) if marked else (0,b)
    if marked:
        rows,_,_=system.setup(name,5,True)
    else:
        rows=large.core.setup(name,0,3,audit=True)
        large.addrows(rows,large.planes(name,0,3,23,True))
        large.addrows(rows,large.transport(name,0,3))
        large.addrows(rows,large.apex(name))
    shift=15-r
    low=(1<<shift)-1
    action=[min((s&~b)|sum(1<<j for i,j in enumerate(p) if s>>i&1) for p in d['permutations']) for s in range(low+1)]
    size=Counter(action)
    def label(x):return 1,(x>>shift).bit_count(),action[x&low]
    keys=set().union(*rows)
    def den(k):
        if not k or k==(699,):return 1
        if k[0]==1:return comb(r,k[1])*size[k[2]]
        if marked:_,h,x,y=k
        else:_,x,y,h=k
        a,i=x[1],y[1]
        assert x[2] in anchors
        return comb(r,a)*comb(a,h)*comb(r-a,i-h)*size[y[2]]
    scale=lcm(*map(den,keys))
    for extra in [[],[7<<shift, (3<<shift)|3, (24<<shift)|12],
                  [15<<shift,120<<shift,(9<<shift)|5,(112<<shift)|1]]:
        family={0}
        forced=[] if marked else [(top^b)|x for x in range(b+1)]
        for a in d['triples']+extra+forced+[top^(1<<j) for j in range(15)]:
            family|={a|v for v in family}
        if marked:assert not any((v&low)==b+1 for v in family)
        counts=Counter(map(label,family))
        counts[()]=1
        for a in family:
            if (a&low) not in anchors:continue
            x=label(a)
            for i in family:
                y=label(i)
                if y[2] in anchors and y<x:continue
                h=((a&i)>>shift).bit_count()
                counts[(2,h,x,y) if marked else (2,x,y,h)]+=1
        val={k:counts[k]*(scale//den(k))for k in keys}
        assert min(val.values())>=0 and max(val.values())==scale
        for row in rows:
            assert sum(c*val[k] for k,c in row.items())<=0,(name,row)
        print(name,'marked' if marked else 'full',len(family),'members,',len(rows),'local inequalities')
for name in ('D2','P2'):
    for marked in (True,False):run(name,marked)
