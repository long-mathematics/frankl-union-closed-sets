"""Unscaled signed sums of integer rows and Gram squares."""
import json,sys,gzip
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from constraints import *
from gaps import cuts,flow,strong,gaps
def system(m,lo,hi):
    yield from inequalities(m,lo,hi)
    yield from cuts(m)
    yield from flow(m)
    yield from strong(m,lo)
    yield from gaps(m)
if not __debug__:raise SystemExit('Assertions required')
from fractions import Fraction as F
def refine(m,lo,hi,lam,dirs,den,num,target):
 y=json.loads((Path(__file__).resolve().parent/f'adjust{m}.json').read_text()) if m==4 else [0]*len(dirs[0])
 assert len(y)==len(dirs[0]) and all(type(u)==int for u in y)
 T=sizes(n,m)
 start=len(list(model(n,m,lo)))
 h=lam[start:start+2*len(T)+1]
 assert len(h)==len(list(more(m,lo,hi)))
 q=h[-1]
 w={a:F(h[2*i]-h[2*i+1],comb(n,a)) for i,a in enumerate(T)}
 for u,d in zip(y,dirs[0],strict=True):
  for a,x in zip(T[:-1],d,strict=True):w[a]+=2*u*x
 c=sum(h[1::2])+w[0]+w[n]
 S=T[1:-1]
 norm=sum(x*x for x in y)
 beta=min(w[a] for a in S)
 assert lo<=target<=hi and target%2==1 and q+beta+norm>=0
 def margin(v):
  return den*v+(hi-v)*(q*(v-lo)+c+beta*(v-2)-(hi-v)*norm)-num
 for v in (target,hi):
  print('   Endpoint',v,'positive margin',str(margin(v)/den))
  assert margin(v)>0

def bound(m,lo,hi,target):
    with gzip.open(root/f'upper{m}.json.gz','rt') as f:
        unit,lam,dirs=json.load(f)
    assert type(unit)==int and unit>0
    assert all(type(q)==int and q>=0 for q in lam)
    z=Counter()
    for r,q in zip(system(m,lo,hi),lam,strict=True):
        for a,k in r.items():
            assert type(k)==int
            z[a]+=q*k
    for (U,G,_),ds in zip(family(m,[]),dirs,strict=True):
        assert all(len(d)==len(U) and all(type(a)==int for a in d) for d in ds)
        for i,row in enumerate(G):
            for j,term in enumerate(row):
                coeff=sum(d[i]*d[j] for d in ds)
                for a,k in term.items():
                    assert type(k)==int
                    z[a]-=k*coeff
    den=unit**2
    for a in sizes(n,m):
        z[var(a,0,0,n)]-=comb(n,a)*den
    num=-z.pop((),0)-sum(min(0,k)for k in z.values())
    print('Minimum',m,'rows',len(lam),'blocks',len(dirs),'upper',str(num)+'/'+str(den),'floor',num//den,flush=True)
    assert 1000*num < den*({3:1648229,4:1516130}[m])
    refine(m,lo,hi,lam,dirs,den,num,target)
    print('   Excluded interval',target,hi,'odd upper',target-2,flush=True)
if __name__=='__main__':
    bound(4,850,1615,1497)
    bound(3,1100,1811,1635)
