"""Separate exact-rational implementation of the shifted mean comparisons.
Reads only the integer table and mix.hpp. No C++ interval routines.
Geometric log tails, rational grid interpolation and a lower convex hull.
This does not verify the pair norms or the analytic entropy inequalities.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import re
import gzip
if not __debug__:
    raise RuntimeError("Run without -O")

here=Path(__file__).resolve().parent
G=10**8
D=F('1.8456')
eps=F('0.0000001')
extra=F(1,10**9)
q=F('0.5982225')
delta=F('0.598232')-q
t=F('.026')
with gzip.open(here.parent/'original'/'anchor'/'weights.gz','rb') as stream:
    data=iter(map(int,stream.read().split()))

def pop():
    return next(data)

def skip(n):
    for _ in range(n):
        pop()

def read_grid():
    g=[F(pop(),G) for _ in range(pop())]
    assert g[0]==0 and g[-1]==1 and all(b>a for a,b in zip(g,g[1:]))
    return g

def knots(g):
    a=[0]+[pop() for _ in range(pop())]+[len(g)-1]
    assert all(v>u for u,v in zip(a,a[1:]))
    return a

def coef():
    return F(pop(),10**10)

def line(g,idx):
    f=[F(0) for x in g]
    for i in idx[1:-1]: f[i]=coef()
    for a,b in zip(idx,idx[1:]):
        for i in range(a+1,b):
            f[i]=((g[b]-g[i])*f[a]+(g[i]-g[a])*f[b])/(g[b]-g[a])
    return f

def anchor(g):
    tilt,cut,z=pop(),pop(),pop()
    bins=read_grid()
    skip((len(bins)-1)*(len(g)-1)*3)
    return tilt,cut,z

def poly(c,e):
    assert c[5]<=0
    return c[0]+2*c[1]*q+c[2]*q*q+2*e*(c[3]+q*c[4])+e*e*c[5]

def chord(g,y):
    hull=[]
    for a,b in zip(g,y):
        while len(hull)>1:
            x0,y0=hull[-2]
            x1,y1=hull[-1]
            if (y1-y0)*(a-x1) < (b-y1)*(x1-x0): break
            hull.pop()
        hull.append((a,b))
    for (a,b),(x,y) in zip(hull,hull[1:]):
        if a<=q<=x:
            return ((x-q)*b+(q-a)*y)/(x-a)
    raise ValueError("Missing chord")

@lru_cache(None)
def minus_log_floor(x):
    # -log x = k log 2 + log r, 1<=r<2. Positive atanh series.
    r=1/x
    k=0
    while r>=2:
        k+=1
        r/=2
    assert 1<=r<2
    def partial(z):
        return sum(2*z**i/i for i in range(1,48,2))
    return partial((r-1)/(r+1))+k*partial(F(1,3))

@lru_cache(None)
def entropy_lo(x):
    if x==0 or x==1: return F(0)
    exact_lower=x*minus_log_floor(x)+(1-x)*minus_log_floor(1-x)
    return F(int(exact_lower*10**22),10**22)

low=[]
g=read_grid()
assert pop()==len(g)
sigma=[F(pop(),G) for _ in g]
idx=knots(g)
anchor(g)
left=0
for _ in range(pop()):
    assert pop()==left
    right=pop()
    assert left<right
    lam=pop()
    c=[coef() for _ in range(6)]
    a,b,d,f=[coef() for _ in range(4)]
    assert f<=0
    v=line(g,idx)
    skip(2*len(g))
    lower=chord(g,[-2*delta*z for z in v])
    for e in (F(1,8000),F('.366')):
        for r in (F(left,G),F(right,G)):
            y=poly(c,e)+2*r*(a+b*q+d*e)+f*r*r+lower
            if left<18000000: y+=F('2.618')*t*q*e
            low.append((y/e-D-eps,e,r))
    left=right
assert F(left,G)>=F('.39') and len(low)==100
assert min(low)[0]>extra
print("Low endpoint tests:",len(low),"minimum surplus above epsilon >",int(min(low)[0]*10**14),"/ 10^14")
regions=[]
for line_text in (here/'mix.hpp').read_text().splitlines():
    if line_text.lstrip().startswith('{'):
        lo,hi,u,*w=map(int,re.findall(r'-?\d+',line_text))
        assert min([u]+w)>=0 and sum(w)==10**12
        regions.append((F(lo,G),F(hi,G),F(u,10**12),[F(a,10**12) for a in w]))
assert len(regions)==44
regions=iter(regions)
assert pop()==4
high=[]
for start,end,rho in [(366,480,0),(480,530,0),(530,570,11500000),(570,674,22000000)]:
    g=read_grid()
    assert pop()==rho and F('.62') in g
    ylo=[entropy_lo(x) for x in g]
    planes=[]
    left=start
    for _ in range(pop()):
        assert pop()==left
        right=pop()
        assert left<right
        skip(len(g))
        for j in range(2): skip(pop()*len(g))
        signal=anchor(g)
        idx=knots(g)
        c=[coef() for _ in range(6)]
        w,pos,neg=[line(g,idx) for _ in range(3)]
        planes.append((c,w,pos,neg,F(left,1000),F(right,1000),signal))
        left=right
    assert left==end
    knots_n=len(g)
    skip(7*knots_n*(knots_n-1))
    at=F(start,1000)
    while at<F(end,1000):
        lo,hi,u,mix=next(regions)
        assert lo==at and lo<hi<=F(end,1000) and len(mix)==len(planes)
        for e in (lo,hi):
            base=F(0)
            vals=[u*h for h in ylo]
            for weight,(c,w,pos,neg,l,r,signal) in zip(mix,planes):
                if not weight: continue
                base+=weight*poly(c,e)
                for j in range(len(vals)):
                    vals[j]+=2*weight*((e-l)*pos[j]+(r-e)*neg[j]-delta*w[j])
            high.append(((base+chord(g,vals))/e-u-D-eps,e,lo))
        at=hi
    print("Block",start,end,"planes",len(planes),"distinct (tilt,cut,z)",len(set(p[-1] for p in planes)))
    if start==366: print("First two z numerators:", planes[0][-1][2],planes[1][-1][2])
assert len(high)==88 and min(high)[0]>extra
assert next(data,None) is None and next(regions,None) is None
print("High endpoint tests:",len(high),"minimum surplus above epsilon >",int(min(high)[0]*10**14),"/ 10^14 at",min(high)[1])
b=F('.4017775')*F('1.29')/(F('1.29')-eps)
bstar=F('.4017775')*F('1.29')/(F('1.29')-eps-extra)
assert bstar==F(518292975,1289999899) and bstar-b>F(31,10**11)
print("Additional margin accepted. Stronger baseline",bstar,"exceeds old baseline by",bstar-b)
