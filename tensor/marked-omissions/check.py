"""Exact examples for the marked determinant bound and the cut at 245."""
from fractions import Fraction as Q
from math import prod
from collections import Counter

def subsets(a):
    t=a
    while True:
        yield t
        if not t:return
        t=(t-1)&a

def det(matrix):
    a=[row[:] for row in matrix]
    s=1
    old=1
    for i in range(len(a)-1):
        k=next(k for k in range(i,len(a)) if a[k][i])
        if k!=i:a[k],a[i]=a[i],a[k];s=-s
        v=a[i][i]
        for j in range(i+1,len(a)):
            for t in range(i+1,len(a)):
                q,r=divmod(v*a[j][t]-a[j][i]*a[i][t],old)
                assert r==0
                a[j][t]=q
        old=v
    return s*a[-1][-1]

def test(f):
    top=max(f)
    chosen=[]
    effect=Q(1)
    reciprocal=Q(1)
    for a in f:
        def pins(s):
            return all(b&s or b|a==a for b in f)
        ss=[s for s in subsets(top^a) if pins(s) and
            all(not pins(s^i) for i in (1,2,4,8) if i&s)]
        scores=[]
        for s in ss:
            p=Counter(b&s for b in f)
            assert len(p)==2**s.bit_count() and p[0]==sum(b|a==a for b in f)
            scores.append(sum(Q(1,x) for x in p.values()))
        effect*=max(scores)
        mark=max(ss,key=int.bit_count)
        chosen.append(mark)
        weights=Counter(b&mark for b in f)
        reciprocal*=sum(Q(1,x) for x in weights.values())
    assert effect<=1
    h=[[(-1)**((s&b).bit_count()) for b in f] for s in chosen]
    bsum=sum(s.bit_count() for s in chosen)
    assert det(h)==2**bsum
    assert Q(4**bsum,len(f)**len(f))<=reciprocal<=effect

def rounded(m,k):
    q,r=divmod(m,1<<k)
    return Q((1<<k)-r,q)+Q(r,q+1)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    count=0
    for bits in range(1,1<<16):
        f=[i for i in range(16) if bits>>i&1]
        if all((bits>>(a|b))&1 for a in f for b in f):
            test(f)
            count+=1
    print('Nonempty union-closed families on four labelled points, including unused points:',count)
    assert count==4959
    m=245
    vals=[rounded(m,k) for k in range(m.bit_length())]
    slope=vals[5]/vals[4]
    assert slope>1 and all(u>=vals[4]*slope**(i-4) for i,u in enumerate(vals))
    assert vals[0]*vals[1]**15*vals[4]**188*vals[5]**41>1
    assert 4**972 <= m**m < 4**973
    print('245 rows: coarse upper bound 972, integer trace bound 971')
