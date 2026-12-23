"""Union and trace constraints inside each triple type."""
from shapes import models
from itertools import product
from math import comb,prod
from limits import plus
def layer():
    for label,(D,B) in enumerate(models()):
        def key(s):
            if label<4:return (380,label,*sorted(s[:-1]),s[-1])
            return (380,label,s[0],min(s[1:3]),max(s[1:3]),s[3])
        H=key([0]*len(D))
        def allsub(d):return product(*(range(a+1) for a in d))
        S=list(allsub(D))
        seen=set()
        def valid(z):
            t=tuple(sorted(z.items()))
            if not z or max(z.values())<=0 or t in seen:return False
            seen.add(t)
            return True
        for s in S:
            if sum(s)<=2 or key(s)[2:]!=s:continue
            for t in S:
                if sum(t)<sum(s):continue
                if max(sum(s),sum(t))<12 and all(0<a<d for a,d in zip(s,D)) and all(0<a<d for a,d in zip(t,D)):continue
                for u in product(*(range(max(a,b),min(d,a+b)+1)for a,b,d in zip(s,t,D))):
                    z=plus((1,{key(s):1}),(1,{key(t):1}),(-1,{H:1}),(-1,{key(u):1}))
                    if valid(z):yield z
        if label==0:continue
        for s in S:
            if key(s)[2:]!=s:continue
            for ids in product((0,1),repeat=len(B)):
                active=set(i for j,b in enumerate(B)if ids[j]for i in b)
                R=tuple(d-u if i in active else 0 for i,(u,d)in enumerate(zip(s,D)))
                r=sum(R)
                if r<2:continue
                counts=[{}for _ in range(r+1)]
                for t in allsub(R):
                    k=key(tuple(a+b for a,b in zip(s,t)))
                    y=counts[sum(t)]
                    y[k]=y.get(k,0)+prod(comb(a,b)for a,b in zip(R,t))
                for j in range(2,r+1):
                    z=plus((r-j+1,counts[j-1]),(-j+1,counts[j]),(-comb(r,j),counts[r]))
                    if valid(z):yield z
                    for b in range(j-1,r):
                        v=comb(b,j-1)
                        z=plus((v,counts[1]),(comb(b,j)-b*v,counts[r]),(-1,counts[j]))
                        if valid(z):yield z
