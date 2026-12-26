"""Upper bound for the number of four-sets."""
import gzip,json,sys
from pathlib import Path
from fractions import Fraction
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from check import system,blocks
from collections import Counter
from pred import *
from constraints import inequalities
def rows(m,lo,hi):
    yield from inequalities(m,lo,hi)
    yield from cuts(m)
    yield from flow(m)
    yield from strong(m,lo)
    yield from gaps(m)
    yield from intervals(m)
    yield from centerrows(m)
    yield from predecessors(m)
    yield from splitrows(m,lo)
    yield {(3,):455,():-4}
def verify():
    with gzip.open(here/'fours3-401-1511.gz','rt')as f:
        lo,hi,ray,u,lam,ds,alpha,_=json.load(f)
    assert (lo,hi,ray,alpha)==(401,1511,0,0)
    assert type(u)==int and u>0 and all(type(w)==int and w>=0 for w in lam)
    z=Counter()
    for w,row in zip(lam,rows(3,lo,hi),strict=True):
        for k,v in row.items():
            assert type(v)==int
            z[k]+=w*v
    for (U,G,_),D in zip(blocks(3,"pre"),ds,strict=True):
        assert all(len(d)==len(U) and all(type(x)==int for x in d) for d in D)
        for i,line in enumerate(G):
            for j,r in enumerate(line):
                w=sum(d[i]*d[j] for d in D)
                for k,v in r.items():
                    assert type(v)==int
                    z[k]-=w*v
    z[(4,)]-=1365*u*u
    x=Fraction(-z.pop(())-sum(min(0,v)for v in z.values()),u*u)
    print('Four-sets,',len(lam),'rows,',len(ds),'blocks, upper',x,'floor',int(x))
    assert x<70
    # The final row is 455*X3 - 4. Replace its constant by -t.
    w=Fraction(lam[-1],u*u)
    print("Weight for the triple cap",w)
    for t,limit in enumerate((67,67,68,68)):
        bound=x-(4-t)*w
        assert bound<limit+1
        print("At most",t,"triples, upper",bound,"four-set cap",limit)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
