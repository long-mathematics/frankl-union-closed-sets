from collections import Counter
from functools import cache
from itertools import combinations
from exp import *

def coordinates(u,a):
    return [(i,j) for i in range(a,u) for j in range(max(i,u-i),u+1) if (i,j)!=(a,u-a)]

@cache
def envelope(u,a,depth):
    # All ordered lists up to point permutation, first side fixed.
    U=(1<<u)-1
    bal=a*2==u
    sides=[sum(1<<i for i in v) for v in combinations(range(u),a)]
    if bal:sides=[x for x in sides if 2*x<U]
    layer={((1<<a)-1,)}
    out=[(0,)+(0,)*len(coordinates(u,a))]
    for p in range(1,depth+1):
        seen=set()
        if p>1:
            for prev in layer:
                for x in sides:
                    if x in prev:continue
                    sig=tuple(sorted(sum(1<<j for j,z in enumerate(prev+(x,)) if z>>i&1) for i in range(u)))
                    seen.add(sig)
            layer={tuple(sum(1<<i for i,b in enumerate(s) if b>>j&1) for j in range(p)) for s in seen}
        profiles=set()
        for choices in layer:
            if len({min(x,U^x) for x in choices})<p:continue
            R={0}
            for x in choices:R|={r|s for r in R for s in (x,U^x,U)}
            C=Counter((x.bit_count(),y.bit_count()) for x in R for y in R if x|y==U)
            profiles.add(tuple(C[i,j] for i,j in coordinates(u,a)))
        minima=[]
        for v in sorted(profiles,key=lambda v:(sum(v),v)):
            if not any(all(x<=y for x,y in zip(w,v)) for w in minima):
                minima.append(v)
        out.extend((p,*v) for v in minima)
        if __name__=='__main__':print(u,a,p,len(layer),len(profiles),len(minima),flush=True)
    return tuple(out)

def boost(r,n,L,shapes):
    # For p >= d take a uniform sample of d splits. v is expected profile
    # count, w is its expectation weighted by (p-d). Each generated pair
    # with a smallest first side survives sampling with probability <= d/p.
    # Thus the scaled charge p/d for these bins is valid.
    assert len(set(shapes)) == len(shapes)
    for u,a,d in shapes:
        assert u<=n-3
        vec=envelope(u,a,d)
        def v(i):return ('env',u,a,i)
        def w(i):return ('tail',u,a,i)
        top=[(F(u),-1)]+([(S(u),-1)] if u>=n-3 else [])
        f=1+int(u==2*a)
        pop=[];nums=[]
        for i,(p,*_) in enumerate(vec):
            pop.append((v(i),1))
            nums.append((v(i),p*f))
            if p==d:
                nums.append((w(i),f))
                r.add([(w(i),1),(v(i),-L)],'tail',u,a,i)
        r.eq(pop+top,'pops',u,a)
        r.eq(nums+[(k(a,u-a,u),-1)],'splits',u,a)
        for j,(b,c) in enumerate(coordinates(u,a)):
            terms=[(v(i),d*t[j]) for i,(p,*t) in enumerate(vec)]
            if b==a:
                terms += [(w(i),t[j]) for i,(p,*t) in enumerate(vec) if p==d]
            r.add(terms+[(k(b,c,u),-d)],'force',u,a,b,c)

SHAPES=[(9,4,4),(10,4,4),(10,5,4),(11,4,3),(11,5,3),(12,4,3),(12,5,3),(12,6,3),(13,4,3),(13,5,3),(13,6,3)]
if __name__=='__main__':
    for row in SHAPES:envelope(*row)
