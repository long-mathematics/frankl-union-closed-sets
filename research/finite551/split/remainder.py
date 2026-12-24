"""Subtract the three-triple type from four-anchor mixed moments."""
from flag4 import D,sub,canon,joint,X,vol,plus,common
from collections import Counter,defaultdict
from math import comb
from flagged import facts
def other(lo,hi):
    for t in (0,1):
        T=defaultdict(Counter)
        W=Counter()
        for a,N in Counter(canon(a)for a in sub(D)if sum(a)==4 and int(3 in a[:3])==t).items():
            mult=N*vol(D,a)
            W.update(plus((mult,X(a))))
            rest=tuple(n-h for n,h in zip(D,a))
            for h in sub(a):
                for j in sub(rest):
                    T[sum(h),sum(j)].update(plus((mult*vol(a,h)*vol(rest,j),joint(a,h,j))))
        R=plus((1365,{(310,4,d,t):1 for d in range(12)}),(-1,W))
        yield plus((-1,R))
        sums=defaultdict(Counter)
        S=[Counter(),Counter()]
        raw={}
        for i in range(5):
            for j in range(12):
                b=i+j
                v=comb(4,i)*comb(11,j)
                if b in (0,15)or i==b==4:r=plus((v,R))
                elif b in (1,2):r={}
                else:r=plus((1365*v,{(321,4,b,i,t):1}),(-1,T[i,j]))
                raw[i,j]=r
                sums[b].update(r)
                for n,(s,d) in enumerate([(i,4),(j,11)]):S[n].update(plus((2*s-d,r)))
                yield plus((1,r),(-v,R))
        yield from common(lo,hi,R,zip((4,11),S),sums)
        yield plus((1,sums[3]),(-2,R))
        for j in range(12):
            # Scale each mean by the common factor 12 C(11,j).
            yield from facts(4,lambda h:plus((12//comb(4,h),raw[h,j])),t)
        for i in range(5):
            for j in range(1,11):
                # At most one predecessor unless the host is present.
                yield plus((11-j,raw[i,j]),(-j,raw[i,j+1]),(-comb(4,i)*comb(11,j+1),R))
def remainder(lo,hi):
    for r in other(lo,hi):
        if r:yield r
