"""Upper bound on size with at most three triples."""
import gzip,json,sys
from pathlib import Path
from fractions import Fraction
from math import comb
from itertools import chain
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from check import system,blocks
from integer import integral, joincuts, axes,bands,swaps,chosen,fibers
from collections import Counter
def verify():
    with gzip.open(here/'is3-1401-1435.gz','rt')as f:
        lo,hi,ray,u,lam,ds,alpha,_=json.load(f)
    assert (lo,hi,alpha)==(1401,1435,0) and ray in (0,1)
    assert type(u)==int and u>0 and all(type(w)==int and w>=0 for w in lam)
    z=Counter()
    for w,row in zip(lam,chain(system(3,lo,hi,"bri"),axes(3),bands(3,lo,hi),swaps(3),joincuts(3,json.loads((here/"upperforms.json").read_text())),(w for _,w in fibers(3,chosen("upperfaces.json"))),integral(3,lo,hi),[{(3,):455,():-3}]),strict=True):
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
    if not ray:
        z[()]-=2*u*u
        for a in range(3,15):z[(a,)]-=comb(15,a)*u*u
    x=Fraction(-z.pop(())-sum(min(0,v)for v in z.values()),u*u)
    print('At most three triples,',len(lam),'rows',len(ds),'blocks, ray',ray,'upper',x,'odd ceiling',max(lo-2,2*((x-1)//2)+1))
    assert x< (0 if ray else 1421)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
