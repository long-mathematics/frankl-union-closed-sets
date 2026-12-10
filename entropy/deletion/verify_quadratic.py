"""Rigorous boxes for the entropy and exponential tilt bound.
Python 3.10+, standard library. All real bounds use integer multiples of 1/B.
"""
from functools import lru_cache
from math import factorial

if not __debug__:
    raise SystemExit('Run with assertions enabled')
B = 10**18
C = 38196*B//100000
U = B-C
assert U*(U+B) > B**2
assert 3*B < 100*factorial(19)

def up(a,b):
    assert b>0
    return -((-a)//b)

@lru_cache(maxsize=65536)
def exp_bounds(x):
    assert -64*B <= x <= 64*B, x
    if x<0:
        lo,hi=exp_bounds(-x)
        return B*B//hi,up(B*B,lo)
    # Horner evaluation through degree 18 at x/(64 B).
    lo=hi=B
    for j in range(18,0,-1):
        lo=B+lo*x//(64*B*j)
        hi=B+up(hi*x,64*B*j)
    hi+=100    # Taylor remainder is at most 3/19!
    for _ in range(6):
        lo,hi=lo*lo//B,up(hi*hi,B)
    return lo,hi

def el(x): return exp_bounds(x)[0]
def eu(x): return exp_bounds(x)[1]

def lo(x,y):return x*y//B
def hi(x,y):return up(x*y,B)
P=4001*B//10000
L=60
T=25
beta=30
G=760*B//100
def uniform_checks(H1):
 threshold=100 if L==60 else 250
 assert eu((25+L)*threshold*B//5000)*625<=G*L**2
 for i in range(threshold,3500):
    x=i*B//5000
    y=x+B//5000
    z=min(y,max(x,up(25*B,60)))
    z0=min(y,max(x,25*B//60))
    assert B+T*x+lo(G,L*x-B)>eu(T*z-beta*lo(z0,z0))
 assert eu(6*B)<500*B
 assert el(52*B)**2>10**45*B**2
 assert el(113*B//10)>70000*B
 assert el(8*B)>2900*B

 assert el(45*B)>10**19*B
 assert H1*(C-35*B//100)-hi(65*B//100,L*(P-35*B//100))>(hi(11*B//10,U) if L==60 else 0)
 assert el(11*B//10)>3*B
 assert 14*1000<70000 and up(B+up(B,10**19),2900)+50000*B//10**19<B//1000
def final(p,q,d,e,H1,H2):
    # alpha is an upper bound for E x_+.
    E=eu(e)-B
    a=min(up(e+B,L),up(5*(E+6*B//1000),L))
    # variance via monotone x^2/(exp(Lx)-1-Lx) and x in [-p,1-p]
    v=min(a,up(hi(q,q)*E,L*p-B))
    D=lo(p,B-p)
    S=max(0,49*p//10-1592*B//1000-60*hi(q,hi(q,a)+v))
    Z= -up(max(H1*(q-C),H2*(q-C))*B+e*(B-p),U)
    Z+=(T*B-beta*q)*D//B+S-beta*hi(2*B-4*p,v)-B//1000
    m=P-p
    M=B+T*m+hi(G,L*m-B+eu(-d))+B//1000
    return Z>0 and el(Z)>M
def run(H1,H2):
    stack=[(35*B//100,P,0,L*(P-35*B//100))]
    count=0
    while stack:
        p,q,d,e=stack.pop()
        e=min(e,L*(P-p))
        if e<d: continue
        count+=1
        if final(p,q,d,e,H1,H2):continue
        assert q-p>100 or e-d>100,(p/B,q/B,d/B,e/B,count)
        if (q-p)*L>e-d:
            m=(p+q)//2
            stack.extend(((p,m,d,e),(m,q,d,e)))
        else:
            m=(d+e)//2
            stack.extend(((p,q,d,m),(p,q,m,e)))
    print("PASS",H1,H2,count,flush=True)

@lru_cache(maxsize=500000)
def loglo(x):
    # Enclose -log(x/B) by [r,r+5000]/B using 20 terms of atanh.
    if x==0:return 0
    assert 0<x<=B
    n=0
    while x*2<=B:
        n+=1
        x*=2
    def series(x):
        z=(B-x)*B//(B+x)
        z2=lo(z,z)
        val=0
        for j in range(1,40,2):
            val+=2*(z//j)
            z=lo(z,z2)
        return val
    assert n<30
    return n*series(B//2)+series(x)
def vl(x):
    return lo(x,loglo(x))
def vmin(a,b):
    return min(vl(a),vl(b))
def vmax(a,b):
    # tangent at midpoint
    m=(a+b)//2
    assert m>0
    return m+hi(b if loglo(m)+5000>=B else a,loglo(m)+5000-B)
def valid(p,q,s,t):
    # ranges p<=p_actual<=q and s<=tau<=t
    a,b=B-2*q+s,B-2*p+t
    h1=vmax(a,b)+2*vmax(p-t,q-s)+vmax(s,t)
    l,r=lo(B-q,B-q),hi(B-p,B-p)
    x,y=lo(a,a),hi(b,b)
    # Conservative interval for the two equal cells.
    if l<y:return False
    h2=vmin(x,y)+2*vmin(l-y,r-x)+vmin(B-2*r+x,B-2*l+y)
    k=hi(q,q)-s
    r=p-2*lo(p,p)+t
    spectral=lo(lo(p,p),p)-2*hi(t,hi(q,q))+lo(s,s)-2*hi(k,k)-hi(r,r)
    gain=max(lo(s,lo(p,B-p)),spectral)
    return h2-up(h1*(B-p),U)+30*gain>up(49*q,10)-1592*B//1000
def pair():
    assert 30*lo(lo(35*B//100,65*B//100),8*B//100)>=up(49*P,10)-1592*B//1000
    stack=[(35*B//100,P,0,8*B//100)]
    count=0
    while stack:
        p,q,s,t=stack.pop()
        count+=1
        if valid(p,q,s,t):continue
        assert q-p>20 or t-s>20
        if q-p>t-s:
            m=(p+q)//2
            stack.extend(((p,m,s,t),(m,q,s,t)))
        else:
            m=(s+t)//2
            stack.extend(((p,q,s,m),(p,q,m,t)))
    print("PAIR",count)

if __name__=='__main__':
    P=41*B//100
    pair()
    for P,L,G,start,end in [(41*B//100,23,215*B//10,45,53),
                            (405*B//1000,35,135*B//10,60,75),
                            (4001*B//10000,60,76*B//10,90,105)]:
        uniform_checks(start)
        run(start,end)
