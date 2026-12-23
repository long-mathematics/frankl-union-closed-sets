"""Integer contradiction in the conditional fifteen-point relaxation."""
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
from hostcuts import hostcuts
from unioncuts import direct,unioncuts
from inside import tagged,cond,interior
from compact import compact
from rankcross import insidecuts
from collections import Counter
def verify():
    lo,hi=1151,1299
    with gzip.open(here/'weights.json.gz','rt')as f:
        lam,ds=json.load(f)
    assert len(lam)==387271 and len(ds)==7874
    assert all(type(w)==int and w>=0 for w in lam)
    for filename,n in (("edges.json",6),("carry.json",8)):
        for key in json.loads((here/filename).read_text()):
            assert len(key)==n and all(type(i)==int for i in key)
    z=Counter()
    for w,row in zip(lam,chain(system(3,lo,hi,"bri"),axes(3),bands(3,lo,hi),swaps(3),joincuts(3,json.loads((here/"upperforms.json").read_text())),(w for _,w in fibers(3,chosen("upperfaces.json"))),integral(3,lo,hi),(edge(3,*k)for k in json.loads((here/"edges.json").read_text())),(carry(3,*k)for k in json.loads((here/"carry.json").read_text())),crossed(lo,hi),[{(3,):455,():-3}],hostcuts(),direct(),(row for _,row in unioncuts()),tagged(),cond(),insidecuts()),strict=True):
        for k,v in row.items():
            assert type(v)==int
            z[k]+=w*v
    for (U,G,_),D in zip(chain(blocks(3,"pre"),compact()),ds,strict=True):
        assert all(len(d)==len(U) and all(type(x)==int for x in d) for d in D)
        for i,line in enumerate(G):
            for j,r in enumerate(line):
                w=sum(d[i]*d[j] for d in D)
                for k,v in r.items():
                    assert type(v)==int
                    z[k]-=w*v

    print('Odd sizes',lo,'to',hi,'linear rows',len(lam),'Gram blocks',len(ds))
    constant=z.pop(())
    cost=sum(-v for v in z.values() if v<0)
    print('Constant',constant)
    print('Maximum loss on unit intervals',cost)
    print('Strict contradiction margin',constant-cost)
    assert constant>cost
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
