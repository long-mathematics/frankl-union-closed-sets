"""Four-set mixed moments on the five types other than three disjoint triples."""
from flag4 import sub,vol,common,plus,Counter,defaultdict,comb
from shapes import models
from flagged import facts
from limits import cap
def canonical(lab,p):
    if lab<=2:return (*sorted(p[:-1]),p[-1])
    return (p[0],*sorted(p[1:3]),p[-1])
def setup(lab):
    D,B=list(models())[lab]
    D=tuple(D)
    def key(p):return canonical(lab,p)
    def X(p):return {(380,lab,*key(p)):1}
    def joint(a,h,j):
        b=tuple(x+y for x,y in zip(h,j))
        if sum(b) in (0,15) or h==a and not sum(j):return X(a)
        if sum(b)<=3:
            return X(a) if sum(b)==3 and any(all(b[i]==D[i]for i in t)for t in B)else {}
        k=key(tuple(zip(a,b,h)))
        if sum(b)==4:k=min(k,key(tuple(zip(b,a,h))))
        return {(390,lab,*k):1}
    return D,B,key,X,joint
def raw(lo,hi):
    pairs=defaultdict(Counter)
    yield {(380,3,0,0,0,0):1}
    for lab in (0,1,2,4,5):
        D,B,key,X,joint=setup(lab)
        H=X((0,)*len(D))
        over=defaultdict(Counter)
        for a,num in Counter(key(a)for a in sub(D)if sum(a)==4).items():
            r=tuple(x-y for x,y in zip(D,a))
            mult=num*vol(D,a)
            t=sum(all(a[i]==D[i]for i in triple) for triple in B)
            P=X(a)
            Q=plus((1,H),(-1,P))
            counts=[defaultdict(Counter)for _ in range(2)]
            terms=[[Counter()for i in a+r]for _ in range(2)]
            for j in sub(r):
                L=[Counter()for _ in range(5)]
                for h in sub(a):
                    b=tuple(x+y for x,y in zip(h,j))
                    s=sum(b)
                    Y=joint(a,h,j)
                    Z=plus((1,X(b)),(-1,Y))
                    w=vol(a,h)*vol(r,j)
                    for idx,A in enumerate((Y,Z)):
                        counts[idx][s].update(plus((w,A)))
                        for i,(u,d) in enumerate(zip(h+j,a+r)):
                            if d:terms[idx][i].update(plus((w*(2*u-d),A)))
                    L[sum(h)].update(plus((vol(a,h),Y)))
                    if 3<=s<15 and not(s==4 and sum(h)==4):
                        pairs[t,s,sum(h)].update(plus((mult*w,Y)))
                    if s>=4:
                        over[key(b),0].update(plus((mult*w,Y)))
                        if sum(h)==4:over[key(b),1].update(plus((mult*w,Y)))
                    if s<4 or s==15:continue
                    yield plus((1,Y),(-1,P))
                    yield plus((1,Y),(-1,X(b)))
                    yield plus((1,Z),(-1,Q))
                    if h!=a:yield plus((1,Y),(-1,joint(a,a,j)))
                    for triple in B:
                        if all(b[i]==D[i] for i in triple):continue
                        u=list(h);v=list(j);c=list(b)
                        for i in triple:u[i]=a[i];v[i]=r[i];c[i]=D[i]
                        y=joint(a,tuple(u),tuple(v))
                        yield plus((1,Y),(-1,y))
                        yield plus((1,Z),(-1,X(c)),(1,y))
                yield from facts(4,lambda i:plus((12//comb(4,i),L[i])),t)
            for idx,A in enumerate((P,Q)):
                yield from common(lo,hi,A,zip(a+r,terms[idx]),counts[idx])
        sizes=Counter(key(b) for b in sub(D))
        for (b,i),z in over.items():
            q=cap(4,sum(b)) if i else 68
            yield plus((1,z),(-sizes[b]*vol(D,b)*q,X(b)))
    for (t,s,h),z in pairs.items():
        row=plus((1,z),(-comb(15,4)*comb(4,h)*comb(11,s-h),{(321,4,s,h,t):1}))
        yield row
        yield plus((-1,row))
def residual(lo,hi):
    seen=set()
    for row in raw(lo,hi):
        if not row or max(row.values())<=0:continue
        key=tuple(sorted(row.items()))
        if key in seen:continue
        seen.add(key)
        yield row
