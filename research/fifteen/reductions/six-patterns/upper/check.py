"""Check signed sums of integer inequalities, with optional shifted squares."""
import gzip,json,sys
from pathlib import Path
from fractions import Fraction as Q
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from constraints import inequalities
from reuse import keep,project,verify
record={}
from bridge import *
from orbit import orbits
if not __debug__:raise RuntimeError('Enable assertions')

def system(s,l,h,kind):
    yield from inequalities(s,l,h)
    yield from cuts(s)
    yield from flow(s)
    yield from strong(s,l)
    yield from gaps(s)
    yield from intervals(s)
    yield from centerrows(s)
    yield from predecessors(s)
    yield from splitrows(s,l)
    yield from dr(s,l,h)
    if kind=='def':
        yield {(14,):15,():-12}
        return
    yield from (z for z in partners(s,l,h) if z)
    if kind=='bri':
        yield from (z for z in bridge(s,l,h) if z)

def blocks(s,kind):
    yield from family(s,[])
    if kind=='orb':yield from orbits(s)

def run(kind,s,lo,hi,left):
    assert kind in ('def','par','bri','orb')
    assert s in (3,4) and lo<=left<=hi and left%2==1
    label=f'{kind}{s}'
    with gzip.open(root/f'{label}-{lo}-{hi}.gz','rt')as f:
        l,h,ray,u,lam,ds,alpha,_=json.load(f)
    assert (l,h,ray,alpha)==(lo,hi,0,0)
    assert type(u)==int and u>0 and all(type(a)==int and a>=0 for a in lam)
    z=Counter()
    fold=kind in ("par","bri") and s==3
    core=[]
    partial=Counter()
    for line,w in zip(system(s,lo,hi,kind),lam,strict=True):
        if fold and w and all(keep(k) for k in line):core.append((w,line))
        for k,v in line.items():
            assert type(v)==int
            z[k]+=w*v
    for idx,((U,G,_),D) in enumerate(zip(blocks(s,kind),ds,strict=True)):
        assert all(len(v)==len(U) and all(type(x)==int for x in v) for v in D)
        for i,line in enumerate(G):
            for j,c in enumerate(line):
                w=sum(d[i]*d[j]for d in D)
                for k,v in c.items():
                    assert type(v)==int
                    z[k]-=w*v
                    if fold and idx<8:partial[k]+=w*v
    if fold:
        partial.update(z)
        record[kind]=(project(partial,core),core)
    T=sizes(n,s)
    for a in T:z[var(a,0,0,n)]-=comb(n,a)*u**2
    upper=-z.pop(())-sum(min(0,v) for v in z.values())
    print(label,'rows',len(lam),'blocks',len(ds),'raw upper',Q(upper,u*u),flush=True)
    # The actual rank counts, with 0 and 15 fixed, are a convex
    # combination of the following vertices at any fixed mass.
    adj=root/f'{label}.json'
    y=json.loads(adj.read_text())if adj.is_file() else [0]*len(ds[0])
    assert all(type(x)==int for x in y)
    shift=sum(1 for _ in model(n,s,lo))
    L=lam[shift:shift+2*len(T)+1]
    assert len(L)==len(list(more(s,lo,hi)))
    def margin(m,a,b,t):
        N=Counter({0:1,15:1,14:b,3:t,a:m-2-b-t})
        g=hi-m
        val=m*u*u-upper+g*(m-lo)*L[-1]
        for i,r in enumerate(T):
            v=Q(N[r],comb(n,r))
            val+=g*(v*L[2*i]+(1-v)*L[2*i+1])
        for d,w in zip(ds[0],y,strict=True):
            v=sum(x*N[r]for x,r in zip(d,T[:-1],strict=True))
            val+=2*g*w*v-g*g*w*w
        return val
    ends=[]
    for a in range(4,14):
        for b in (12,15):
            for t in ((0,7)if s==3 else (0,)):
                f=lambda v:margin(v,a,b,t)
                assert 2*f(left+1)>=f(left)+f(left+2)
                ends.extend([f(left),f(hi)])
    print('minimum endpoint margin',min(ends)/u**2,flush=True)
    assert min(ends)>0
    print('exclude',left,'through',hi,'odd ceiling',left-2,flush=True)
if __name__=='__main__':
    run('par',3,1001,1553,1543)
    run("bri",3,1201,1541,1537)
    verify(root,record,3,1491,1535,1503)
    verify(root,record,3,1499,1503,1499)
    verify(root,record,2,1491,1503,1495)
    verify(root,record,1,1481,1497,1489)
