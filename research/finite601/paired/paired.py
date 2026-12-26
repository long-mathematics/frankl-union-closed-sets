"""Entropy of a union and the mean number of forced omissions."""
from probe import Z, Yentry
from limits import sizes, comb, plus, point, intersects
from hostcuts import integer
from functools import cache
from collections import Counter, defaultdict
from fractions import Fraction as Q

@cache
def loglower(a):
    # 10^8 times log(a), with error below two last places.
    b=0
    while a>=2:a/=2;b+=1
    while a<1:a*=2;b-=1
    def small(z):
        r=(z-1)/(z+1)
        return 2*sum(r**i/i for i in range(1,35,2))
    assert abs(b)<=32
    estimate=(small(a)+b*small(Q(2)))*10**8
    error=Q(33*10**8*2*9,35*3**35*8)
    lower=int(estimate//1)-1
    assert lower<=estimate-error and estimate+error<=lower+2
    return lower

@cache
def loss(t):
    row=Counter()
    for j in sizes(14):
        for n in range(j+1,16):
            for a in sizes(j):
                if n-a<=t<=n:
                    w=Q(comb(15,n)*comb(n,j)*comb(j,a)*(n-j)*comb(a,t-n+a),comb(15,t)*t)
                    row.update(plus((w,Z(j,n-j,0,a,0))))
    # Empty maximum is absent from the nonempty deletion paths. Its row is the empty member.
    row.update(plus((1,{():1}),*[(-comb(t,j),Z(j,t-j)) for j in range(3,t+1)]))
    return row


def cell_scale(hi):
    assert 601<=hi<=1415
    return 10**6 if hi<=929 else 3*10**6

def unmatched(hi=929):
    """A lower bound on the number of unpaired second inputs in each cell."""
    for a in range(3,15):
        for d in range(1,16-a):
            for i in range(16-a-d):
                for h in range(a+1):
                    for t in range(d):
                        left=Yentry(3,a,d,i,t,h)
                        if not left:continue
                        right=Yentry(3,a,d,i,t+1,h)
                        key=(711,a,d,i,t,h)
                        c=comb(15,a)
                        z=plus((c*(d-t),left),(-c*(t+1),right))
                        # No individual count exceeds 15 m^2.
                        if not z or max(z.values())<=0:continue
                        s=min(15*cell_scale(hi),max(z.values()))
                        yield (a,i+t+h,h),key,s,integer(plus((1,z),(-s,{key:1})))

def counts(a,b,h,upper):
    # A is a base, B has i absent, or occurs as B+i if upper.
    if a==0:return {}
    terms=[]
    for d in range(1,16-a):
        for t in range(d):
            i=b-h-t
            terms.append((comb(15,a)*((t+1) if upper else (d-t)),Yentry(3,a,d,i,t+int(upper),h)))
    return plus(*terms)

def both(lo,hi):
    witness=defaultdict(Counter)
    for cell,key,s,row in unmatched(hi):
        yield row
        witness[cell][key]=s
    Qtotal=Counter()
    for a in sizes(14):
        for b in sizes(14):
            for h in intersects(a,b,14):
                r=a+b-h
                n=15-r
                mul=comb(15,a)*comb(a,h)*comb(15-a,b-h)*n
                K=counts(a,b,h,False)
                U=counts(a,b,h,True)
                B=counts(b,a,h,False)
                D=counts(b,a,h,True)
                R={(712,min(a,b),max(a,b),h):min(mul,15*hi**2)} if a and b else {}
                # Number of i paired for both. Upper by the matched histogram.
                if a:
                    yield integer(plus((1,R),(1,witness[a,b,h]),(-1,K)))
                if R:
                    yield integer(plus((1,R),(-1,U)))
                if a<=b:
                    # L-only, L-only contains all pairs with union lacking i-partner
                    if a:
                        yield integer(plus((1,K),(1,B),(-1,R),(mul,Z(r,1,a,b,h)),(-mul,point(a,b,h,15))))
                    if a>=3 and b>=3:
                        yield integer(plus((1,U),(1,D),(-1,R),(-mul,point(a+1,b+1,h+1,15))))
                if a>=3 and b>=3:
                    yield integer(plus((1,U),(1,B),(-1,R),(-mul,point(a,b+1,h,15))))
                Qtotal.update(plus((1,K),(-1,R)))
    yield from final(lo,hi,Qtotal)

def final(lo,hi,witness,steps=range(3,10)):
    assert 601<=lo<hi<=1415
    T=sizes(15)
    U={a:Counter() for a in T}
    C={a:Counter() for a in T}
    mass=Counter()
    for a in T:
        mass.update(plus((comb(15,a),point(a,0,0,15))))
        for b in T:
            for h in intersects(a,b,15):
                z=plus((comb(15,a)*comb(a,h)*comb(15-a,b-h),point(a,b,h,15)))
                U[a+b-h].update(z)
                C[a].update(z)
    square=plus(*[(1,c)for c in C.values()])
    # 10^8 times the rank divergence, epigraph with unit interval variables
    scale=10**8
    price=Counter()
    for j in T:
        if j in (0,15):
            D=(710,j)
            price[D]=10*scale*cell_scale(hi)
            for v in range(-100,70):
                y=Q(10+v%10,10)*Q(2)**(v//10)
                yield integer(plus((loglower(y),U[j]),((1-y)*scale,C[j]),(-price[D],{D:1})))
            continue
        n=15-j
        M=cell_scale(hi)
        def probability(d):return {(713,j,d):M}
        def massd(d):return {(714,j,d):M}
        def equal(g):
            yield integer(g)
            yield integer(plus((-1,g)))
        yield from equal(plus((-1,U[j]),*[(1,probability(d))for d in range(n+1)]))
        first=Counter()
        for a in sizes(j):
            for b in sizes(j):
                h=a+b-j
                if h>=0:first.update(plus((comb(15,j)*comb(j,a)*comb(a,h),Z(j,1,a,b,h))))
        yield from equal(plus((-n,first),*[(n-d,probability(d))for d in range(n+1)]))
        for d in range(n+1):
            f=Counter()
            for i in range(n-d+1):
                for t in range(d+1):
                    for h in range(j+1):
                        f.update(plus((comb(15,j),Yentry(3,j,d,i,t,h))))
            yield from equal(plus((-1,massd(d)),(1,f)))
            D=(710,j,d)
            price[D]=10*scale*M
            for v in range(-75,76):
                y=Q(10+v%10,10)*Q(2)**(v//10)
                yield integer(plus((loglower(y),probability(d)),((1-y)*scale,massd(d)),(-price[D],{D:1})))
        for s in range(1,n+1):
            forced=Counter()
            for a in range(3,j+1):
                for d in range(s,16-a):
                    for t in range(min(j-a,d-s)+1):
                        for h in range(a+1):
                            forced.update(plus((comb(15,a),Yentry(3,a,d,j-a-t,t,h))))
            yield integer(plus((1,forced),*[(-1,probability(d))for d in range(s,n+1)]))
    # (1-phi/2) L m^2 - phi/2 L m
    ratio=Q(80901699,scale)
    L=loglower(Q(lo))
    B=loglower(Q(hi))+2
    # The chord in 1/m majorizes log m.
    a=Q(hi*B-lo*(L+2),hi-lo)
    b=lo*(L+2-a)
    base=plus((1,price),((ratio-1)*a,square),((ratio-1)*b+ratio*L,mass))
    unit=Q(38196,100000)*loglower(Q(2))
    penalty=Counter()
    for k in range(1,max(steps)+1):
        if k>1:penalty.update(plus((1,loss(1)),(-1,loss(k))))
        if k in steps:
            yield integer(plus((1,base),(2*k*unit/15,witness),(-hi*unit,penalty)))

def additions(hi):
    for r in range(4,16):
        p=r-1
        total=Counter()
        for a in sizes(p):
            for b in sizes(p):
                h=a+b-p
                if h<0:continue
                mul=comb(15,a)*comb(a,h)*comb(15-a,b-h)*(15-p)
                K=counts(a,b,h,False)
                R={(712,min(a,b),max(a,b),h):min(mul,15*hi**2)} if a and b else {}
                total.update(plus((2,K),(1,R)))
        yield r,total
def improve(lo,hi,original=both):
    scale=10**8
    M=cell_scale(hi)
    extra=Counter()
    def eqn(row):
        r=integer(row)
        if r:
            yield r
            yield plus((-1,r))
    for r,prop in additions(hi):
        if r<=6 or r==15:continue
        n=15-r
        def mp(d,t):return {(715,r,d,t):M}
        def out(d,t):return {(716,r,d,t):M}
        def mass(t):
            C=Counter()
            for b in sizes(15):
                for h in intersects(r,b,15):
                    y={(310,r,d,t):1 for d in range(n+1)} if not b or b==15 or r==h==b else {(321,r,b,h,t):1}
                    C.update(plus((comb(15,r)*comb(r,h)*comb(n,b-h),y)))
            return C
        for t in range(r+1):
            yield from eqn(plus((-1,mass(t)),*[(1,mp(d,t))for d in range(n+1)]))
        for d in range(n+1):
            yield from eqn(plus((-1,{(713,r,d):M}),*[(1,out(d,t))for t in range(r+1)]))
            yield from eqn(plus((-1,{(714,r,d):M}),*[(1,mp(d,t))for t in range(r+1)]))
            for t in range(r+1):
                e={(310,r,d,t):comb(15,r)}
                yield plus((lo,e),(-1,mp(d,t)))
                yield plus((-hi,e),(1,mp(d,t)))
                # Number of ordered representations of one row at most 3^r.
                yield plus((1,out(d,t)),(-3**r,e))
                yield plus((-1,out(d,t)),(3+2*t,e))
                D=(717,r,d,t)
                extra[D]=10*scale*M
                for v in range(-22,21):
                    y=Q(3+v%3,3)*Q(2)**(v//3)
                    yield integer(plus((loglower(y),out(d,t)),((1-y)*scale,mp(d,t)),(-extra[D],{D:1})))
        yield integer(plus((1,prop),*[(-t,out(d,t))for d in range(n+1)for t in range(1,r+1)]))
    for row in original(lo,hi):
        if (710,0) not in row:
            yield row
            continue
        q=row[(710,0)]
        yield row
        if q<=0:continue
        row=row.copy()
        for j in range(7,15):
            for d in range(16-j):
                assert row.pop((710,j,d))==q
        yield plus((1,row),*[(q,{k:1})for k in extra])
