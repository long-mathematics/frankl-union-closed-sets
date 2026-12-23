"""Immediate extensions in each set of unused blocks."""
from shapes import models
from itertools import product
from math import comb,prod
from limits import plus
def cubes():
    for label,(D,B) in enumerate(models()):
        def key(s):
            if label<4:return (380,label,*sorted(s[:-1]),s[-1])
            return (380,label,s[0],min(s[1:3]),max(s[1:3]),s[3])
        H=key([0]*len(D))
        seen=set()
        for s in product(*(range(d+1)for d in D)):
            if sum(s)<2 or s!=key(s)[2:]:continue
            for R in product(*[(0,d-u)if d>u else (0,) for d,u in zip(D,s)]):
                r=sum(R)
                if r<2:continue
                counts=[{}for _ in range(r+1)]
                for t in product(*(range(u+1) for u in R)):
                    k=key(tuple(a+b for a,b in zip(s,t)))
                    m=prod(comb(a,b)for a,b in zip(R,t))
                    y=counts[sum(t)]
                    y[k]=y.get(k,0)+m
                # Number of j-extensions is at least C(d,j), even for absent anchors.
                for j in range(2,r+1):
                    for b in range(j-1,r):
                        v=comb(b,j-1)
                        z=plus((v,counts[1]),(comb(b,j)-b*v,{H:1}),(-1,counts[j]))
                        sig=tuple(sorted(z.items()))
                        if sig not in seen:
                            seen.add(sig)
                            yield z
