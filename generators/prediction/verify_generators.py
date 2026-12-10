"""Rational certificates for the entropy comparison for regular linear generators.
The last few decimals in the display are for convenience only. Every inequality
is checked using integers or fractions. Run with Python 3.10 or newer.
"""
from math import comb, factorial, prod
from fractions import Fraction as R
import runpy
from pathlib import Path
a1=runpy.run_path(str(Path(__file__).with_name("twins.py")))["a1"]
from itertools import combinations_with_replacement as multisets
from functools import lru_cache
from collections import Counter
import json
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
Q=10**18
terms=21
assert R(2*Q, (2*terms+1)*3**(2*terms+1))*R(9,8)<1

def series(a,b):
    assert b<=a<=2*b
    u,v=a-b,a+b
    return sum(2*Q*u**i//(v**i*i) for i in range(1,2*terms,2))
log2=series(2,1)

@lru_cache(None)
def log_units(z,up):
    a,b=z.numerator,z.denominator
    assert a>=b>0
    i=a.bit_length()-b.bit_length()
    if a < (b<<i): i-=1
    return series(a,b<<i)+i*log2 + ((terms+1)*(i+1) if up else 0)

def F(a,b,up=True):
    assert a>=0 and b>=0
    if not a*b: return R(0)
    return (a*log_units((a+b)/a,up)+b*log_units((a+b)/b,up))/Q

def failure(groups,d,k,x):
    v=sum(r for l,r in groups)
    b=1-(1-x)**(d-1)
    f=0
    prior=1
    for l,r in groups:
        if r:continue
        f+=prior*((1-x)*(1-b**max(k-1-v,0)))**l
        prior*=1-(1-x)**l
        v+=1
    return f

def lower(k,d,x,method="basic"):
    n=k*(d-1)
    loss=mass=0
    for groups in multisets([(l,r) for l in range(d) for r in range(d-l)],k):
        u=sum(d-1-l for l,r in groups)
        v=sum(r for l,r in groups)
        mult=factorial(k)//prod(factorial(m) for m in Counter(groups).values())
        mult*=prod(comb(d-1,l)*comb(d-1-l,r) for l,r in groups)
        weight=mult*x**v*(1-x)**(u-v)/((n+1)*comb(n,u))
        mass+=weight
        if (0,0) in groups: continue
        a0=(1-x)*prod(1-(1-x)**l for l,r in groups if not r)
        fail=0 if method=="plain" else failure(groups,d,k,x)
        assert 0<=fail<=1
        loss+=weight*F(a0,a1(groups,k,d,x) if method=="mixed" else x*(1-fail))
    assert mass==1
    return F(x,1-x,False)-loss

def distribution(s,d):
    out=Counter({():1})
    for t in s:
        nxt=Counter()
        for c,v in out.items():
            for i in range(t+1):
                for j in range(d-t):
                    nxt[tuple(sorted(c+((i,j),)))]+=v*comb(t,i)*comb(d-t-1,j)
        out=nxt
    assert sum(out.values())==2**(len(s)*(d-1))
    return out

def upper(k,d,p):
    n=k*(d-1)
    g=[R(i,10**8) for i in json.loads(Path(__file__).with_name(f'k{k}.json').read_text())]
    a,w=g[-d:-1],g[-1]
    assert w>=0 and all(0<t<1 for t in g[:-d])
    history={}
    vals=[]
    for s in multisets(range(d),k):
        D=distribution(s,d)
        for b in (0,1):
            if b and 0 not in s: continue
            L=tot=0
            for h,v in D.items():
                r=sum(i+j for i,j in h)
                weight=R(v,(n+1)*comb(n,r))
                tot+=weight
                q=g[history.setdefault(h,len(history))]
                L+=weight*log_units(1/(q if b else 1-q),True)/Q
            assert tot==1
            Z=R(-(1-b)*s.count(0),k)
            A=[b*(d-i)*s.count(i-1)-(1-b)*i*s.count(i) for i in range(1,d)]
            vals.append(L-sum(i*j for i,j in zip(A,a))-w*Z)
    assert len(history)+d==len(g)
    print('Types, histories, w, max priced loss:',len(vals),len(history),w,float(max(vals)))
    return max(vals)+w*(p-1)

def shearer(d,p):
    assert p<=1-R(1,2**d)
    return (F(p,1-p)+p*log_units(2**d-1,True)/Q)/d

def check(k,d,x,p,method='basic',local=False):
    x,p=R(x),R(p)
    low=lower(k,d,x,method)
    high=upper(k,d,p) if local else shearer(d,p)
    print(f'k={k}, d={d}, x={x}, p={p}, lower {float(low):.11f}, upper {float(high):.11f}', flush=True)
    assert low>high

if __name__=='__main__':
    check(4,3,'.308','.51135',method='mixed',local=True)
    check(5,4,'.254','.5315',method='mixed',local=True)
    check(5,3,'.332','.5307',method='mixed')
    check(6,4,'.273','.5122',method='mixed')
    check(15,3,'.45','.765',method='plain')
    print('PASS')
