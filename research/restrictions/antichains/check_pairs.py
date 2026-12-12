"""Rational d=2 checker. Run beside bounds.py with Python 3.10+."""
from functools import lru_cache
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("bounds.py")))
F, lg, U, V, entlo, qlog = (base[k] for k in ("F","lg","U","V","entlo","qlog"))
if not __debug__:
    raise RuntimeError("Enable assertions")

@lru_cache(None)
def tangent(i):
    p=F(i,1000)
    return lg(2*(1-p))[0],lg((1-p)/p)[1]

def best_tangent(max_slope):
    lo,hi=0,500
    while hi-lo>1:
        mid=(lo+hi)//2
        if tangent(mid)[1] <= max_slope:
            hi=mid
        else:
            lo=mid
    A,B=tangent(hi)
    assert B<=max_slope
    return A

def round_down(z):
    return F(z*10**7//1,10**7)

def logistic(z):
    # Lower bound on 1 - log2(1 + 2**(-z)).
    w=round_down(min(z,F(12))*U)
    t=F(1)
    for k in range(16,0,-1):
        t=1+round_down(w*t/k)
    return 1-lg(1+1/t)[1]

def check_pairs(theta0=F(".59"), c0=F(".585"), slope=F("3.5"), delta=F(".762")):
    assert -lg(theta0)[0]<delta
    theta1=theta0+c0/slope
    assert slope*theta0*(1-theta0)>c0 and theta0>F(1,2)
    assert slope/2<1/(theta1*V)
    n=500
    for i in range(n):
        a=theta0+(theta1-theta0)*i/n
        b=theta0+(theta1-theta0)*(i+1)/n
        assert -(c0-slope*(a-theta0))*lg(1-b)[0] < -lg(b)[1]
    r0=1/(4*theta0)
    models=[(r0,r0,False),(r0,F(1,2)+r0/4,True),(r0/2,F(1,2)+r0/2,True)]
    def lower(a,b,r,s,private,rev):
        # t varies over [a,b], larger weight y=1/(1+t²).
        hi,lo=1/(1+a*a),1/(1+b*b)
        upper_u=b*lo
        wmin=(a+a*a)*hi
        # wmax = y + u.
        wplus=hi+upper_u
        xl,xh=(1-hi,1-lo) if rev else (lo,hi)
        R,S=xh*r,(1-xl)*s
        gain=entlo(hi)-qlog(R+S,1)+qlog(R,0)+qlog(S,0)
        y=1-xh
        dy=y*U/(2*theta0)
        bonus=y*(1-s)*lg(1+dy)[0] if private else F(0)
        A=best_tangent(4*(1-theta0)/(V*c0*wplus))
        corr=min(F(1,2),wmin*logistic(A/b))
        return 1-2*upper_u+gain+bonus+c0*corr-delta
    for r,s,private in models:
        min_gap=F(1)
        count=depth=0
        stack=[(F(0),F(1),rev,0) for rev in [False,True]]
        while stack:
            a,b,rev,k=stack.pop()
            gap=lower(a,b,r,s,private,rev)
            if gap>0:
                count+=1
                depth=max(depth,k)
                min_gap=min(min_gap,gap)
            else:
                assert k<20,(a,b,rev,float(gap))
                m=(a+b)/2
                stack += [(a,m,rev,k+1),(m,b,rev,k+1)]
        print("Pair caps",r,s,"leaves",count,"depth",depth,"gap in billionths",int(min_gap*10**9))
if __name__=="__main__":
    check_pairs()
