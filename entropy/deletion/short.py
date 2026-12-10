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

P=2*B//5
L=540*B//100
T=220*B//100
beta=90*B//100
def mul(a,b):return a*b//B
def mu(a,b):return up(a*b,B)
def div(a,b):return a*B//b
def du(a,b):return up(a*B,b)
def rl(x): # lower R(-x)
    if x==0:return 2*B
    return div(mul(x,B-eu(-x)),x-B+eu(-x))
def ru(x):
    if x<10**12:return 2*B
    return min(2*B,du(mu(x,B-el(-x)),x-B+el(-x)))

@lru_cache(maxsize=32768)
def constants(p,q):
    r=rl(2*mu(L,q))
    s=ru(2*mul(L,p))
    a=mul(L,B-2*q)
    b=mu(L,B-2*p)
    def gl(x):return mul(x,el(x)-B)-mu(s,eu(x)-B-x)
    def gu(x):return mu(x,eu(x)-B)-mul(r,el(x)-B-x)
    def dl(x):return mul(x,el(x))-mu(s-B,eu(x)-B)
    def dh(x):return mu(x,eu(x))-mul(r-B,el(x)-B)
    A=du(mu(T,B-p)+beta,gl(a))
    A0=div(mul(T,B-q)+beta,gu(b))
    # For x>=0, bound T*x/L-A*g(x) by its maximum using derivative intervals
    lo,hi=0,b
    if mul(mul(A0,L),dl(hi))<T:return None
    for i in range(22):
        z=(lo+hi)//2
        if mul(mul(L,A0),dl(z))>=T:hi=z
        elif mu(mu(L,A0),mu(z,eu(z))-mul(s-B,el(z)-B))<=T:lo=z
        else:break
    # gl increasing on [0,infinity), maximum computed with A0 and s
    w=mu(T,q)+up(T*hi,L)-mul(A0,gl(lo))
    cap=du(w,T)
    gamma=du(eu(w)-B-w,el(-mu(L,cap))-B+mul(L,div(w,T)))
    slope=0
    count=24
    for j in range(count):
        x0=b*j//count
        x1=b*(j+1)//count
        mid=0 if j==0 else (x0+x1)//2
        z=b-mid
        base=gu(b)-(mul(z,el(z)-B)-mu(r,eu(z)-B-z))
        for x in (x0,x1):
            if x==0: continue
            der=dh(z) if x>=mid else mul(z,el(z))-mu(r-B,eu(z)-B)
            v=mu(A,base+mu(der,x-mid))-mul(T,x)*B//L-beta
            if v>25*B:return None
            slope=max(slope,up((eu(v)-el(-beta))*L,x))

    return r,A,gamma,slope
def test(p,q,d,e,H):
    z=-du(max(mul(H,q-C),mu(H,q-C))+mu(B-p,e),U)
    R=B-2*p+eu(-H)
    if el(z)>B+R:return True
    for sig in (1,3,6,10,15,20,25,30,40):
        h=sig*B//10
        r=rl(mu(L,q)+h)
        s=ru(mul(L,p)+h)
        u=mu(L,P-p)-h-r
        if mu(eu(e-h) if u>=0 else el(d-h),u)+s-mul(r-B,h)<0:return True
    if p==0:return False
    t=constants(p,q)
    if t is None:return False
    r,A,gamma,slope=t
    v=mu(L,B-p)
    m=min(P-p,du(mu(mu(du(v,L),eu(v)-B),B-el(-e)),el(v)-B-v))
    F=mu(L,m)
    h=F-B+eu(-d)
    if h<0:return True
    W=2*F-r
    tail=mu(eu(2*e) if W>=0 else el(2*d),W)+r
    if tail<0:return True
    M=B+mu(T,m)+mu(gamma,h)+mu(R,eu(-beta))+mu(slope,eu(-H))
    return el(z+mul(T,mul(p,B-p))-mu(A,tail))>M
def run(H):
    stack=[(0,P,0,mu(L,P))]
    n=0
    while stack:
        p,q,d,e=stack.pop()
        e=min(e,mu(L,P-p))
        if e<d:continue
        n+=1
        if test(p,q,d,e,H):continue
        assert q-p>40 or e-d>40,(p/B,q/B,d/B,e/B,n)
        if (q-p)*5>e-d:
            a=(p+q)//2
            stack.extend(((p,a,d,e),(a,q,d,e)))
        else:
            a=(d+e)//2
            stack.extend(((p,q,d,a),(p,q,a,e)))
    print('PASS',H/B,n,flush=True)
if __name__=='__main__':
    assert eu(48*B//10)<122*B
    for H in (48*B//10,13*B):
        run(H)
