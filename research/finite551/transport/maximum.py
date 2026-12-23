"""Largest present subset in each orbit of hosts."""
from shapes import models,equality
from limits import comb,plus,cap
from probe import Z
from hostcuts import integer
from math import prod
from collections import Counter,defaultdict
from itertools import product
def sub(d):return product(*(range(i+1)for i in d))
def volume(d,s):return prod(comb(i,j)for i,j in zip(d,s))
def maximum():
    total=defaultdict(Counter)
    for label,(D,B) in enumerate(models()):
        def key(s,t=None):
            parts=list(s if t is None else zip(s,t))
            if label<4:parts[:-1]=sorted(parts[:-1])
            else:parts[1:3]=sorted(parts[1:3])
            return (380 if t is None else 381,label,*parts)
        H={key([0]*len(D)):1}
        def M(s,t):
            if s==t:return {key(t):1}
            if sum(s) in (1,2) or sum(t)==15:return {}
            if any(all(t[i]==D[i]for i in b) and any(s[i]!=D[i]for i in b)for b in B):return {}
            if sum(s)==3 and not any(all(s[i]==D[i]for i in b)for b in B):return {}
            return {key(s,t):1}
        used=set()
        for t in sub(D):
            r=sum(t)
            if r<3 or r==15:continue
            rep=t==key(t)[2:]
            portions=[]
            for s in sub(t):
                L=M(s,t)
                if not L:continue
                a=sum(s)
                w=volume(t,s)
                if a>=3 and a<r:
                    k=next(iter(L))
                    total[a,r][k]+=w*volume(D,t)
                if not rep:continue
                portions.append((s,w,L))
                if a==r or key(s,t) in used:continue
                used.add(key(s,t))
                for i in range(len(t)):
                    if t[i]>s[i]:
                        u=list(t);u[i]-=1
                        yield plus((1,L),(-1,M(s,tuple(u))))
                if a:
                    # Largest possible host cannot include any strictly larger present row
                    yield plus((1,L),(1,{key(t):1}),(-1,H))
            if not rep:continue
            yield from equality(plus((-1,H),*[(w,L)for s,w,L in portions]))
            # Coupling along a step of the host lattice. A bit present in the
            # smaller maximum survives. With no new bit the maximum is unchanged.
            for i,n in enumerate(t):
                if not n or r<=3:continue
                v=list(t);v[i]-=1;v=tuple(v)
                base=[(s,volume(v,s),M(s,v)) for s in sub(v) if M(s,v)]
                for b in range(3,r):
                    z=plus(*[(w,L)for s,w,L in base if sum(s)>=b],
                           *[(-w,L)for s,w,L in portions if sum(s)>b],
                           *[(-volume(v,s),L)for s,w,L in portions if sum(s)==b and s[i]<n])
                    if z and max(z.values())>0:yield z
                for h,q in enumerate(v):
                    for b in range(1,q+1):
                        z=plus(*[(w,L) for s,w,L in base if s[h]>=b],
                               *[(-w,L) for s,w,L in portions if s[h]>=b+int(i==h)],
                               *[(-volume(v,s),L) for s,w,L in portions if h==i and s[h]==b])
                        if z and max(z.values())>0:yield z
            # All present subsets lie inside the maximum.
            for a in range(3,r):
                if a<=6:
                    yield plus(*[(volume(t,u),{key(u):1})for u in sub(t)if sum(u)==a],
                               *[(-w*cap(a,sum(s)),L)for s,w,L in portions if sum(s)>=a])
            for u in sub(t):
                a=sum(u)
                if a<3 or a>=r:continue
                if a>5 and a<r-2:continue
                # For every fixed U inside T, membership implies U contained in maximum.
                z=plus((1,{key(u):1}),*[(-volume(tuple(x-y for x,y in zip(t,u)),tuple(x-y for x,y in zip(s,u))),L)
                            for s,w,L in portions if all(x>=y for x,y in zip(s,u))])
                if z:yield z
    for (a,r),z in sorted(total.items()):
        yield from equality(integer(plus((1,z),(-comb(15,r)*comb(r,a),Z(a,r-a)))))
