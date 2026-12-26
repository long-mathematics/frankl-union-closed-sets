"""Lower bound for the number of four-sets."""
import gzip,json,sys
from pathlib import Path
from fractions import Fraction
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from check import system,blocks
from diags import axes
from itertools import chain
from collections import Counter
from pred import *
from constraints import inequalities
def verify():
    with gzip.open(here/'low4-425-1379.gz','rt')as f:
        lo,hi,ray,u,lam,ds,alpha,_=json.load(f)
    assert (lo,hi,ray,alpha)==(425,1379,0,0)
    assert type(u)==int and u>0 and all(type(w)==int and w>=0 for w in lam)
    z=Counter()
    for w,row in zip(lam,chain(system(4,lo,hi,"bri"),axes(4)),strict=True):
        for k,v in row.items():
            assert type(v)==int
            z[k]+=w*v
    for (U,G,_),D in zip(blocks(4,"pre"),ds,strict=True):
        assert all(len(d)==len(U) and all(type(x)==int for x in d) for d in D)
        for i,line in enumerate(G):
            for j,r in enumerate(line):
                w=sum(d[i]*d[j] for d in D)
                for k,v in r.items():
                    assert type(v)==int
                    z[k]-=w*v
    z[(4,)]+=1365*u*u
    x=Fraction(-z.pop(())-sum(min(0,v)for v in z.values()),u*u)
    print("Four-sets without triples,",len(lam),"rows",len(ds),"blocks, lower",-x,"minimum",-int(x//1))
    assert x< -5
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
