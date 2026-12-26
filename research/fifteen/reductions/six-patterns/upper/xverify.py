"""Upper bound on size with at most three triples."""
import gzip,json,sys
from pathlib import Path
from fractions import Fraction
from math import comb
from itertools import chain
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from check import system,blocks
from carry import carry,edge, integral, joincuts, axes,bands,swaps,chosen,fibers
from slacks import crossed
from collections import Counter
def verify():
    with gzip.open(here/'cross3-1381-1419.gz','rt')as f:
        lo,hi,ray,u,lam,ds,alpha,_=json.load(f)
    assert (lo,hi,alpha)==(1381,1419,0) and ray in (0,1)
    assert type(u)==int and u>0 and all(type(w)==int and w>=0 for w in lam)
    for filename,n in (("edges.json",6),("carry.json",8)):
        for key in json.loads((here/filename).read_text()):
            assert len(key)==n and all(type(i)==int for i in key)
    z=Counter()
    for w,row in zip(lam,chain(system(3,lo,hi,"bri"),axes(3),bands(3,lo,hi),swaps(3),joincuts(3,json.loads((here/"upperforms.json").read_text())),(w for _,w in fibers(3,chosen("upperfaces.json"))),integral(3,lo,hi),(edge(3,*k)for k in json.loads((here/"edges.json").read_text())),(carry(3,*k)for k in json.loads((here/"carry.json").read_text())),crossed(lo,hi),[{(3,):455,():-3}]),strict=True):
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
    assert x< (0 if ray else 1417)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
