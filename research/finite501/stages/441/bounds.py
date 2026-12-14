#!/usr/bin/env python3
"""Exact interval exclusions for the quadratic tilt, pair and triangle tests.
Run under Python 3.10+ without -O. No nonstandard packages are needed.
"""
import math
from functools import lru_cache
if not __debug__: raise RuntimeError("Assertions are required")
S=10**16
def up(a,b):
    assert b>0
    return -((-a)//b)
def mul(x,y):return x*y//S
def roof(x,y):return up(x*y,S)
def sq(x):return roof(x,x)
def div(x,y):return up(S*x,y)
def root(x):return math.isqrt(S*x)+1
@lru_cache(200000)
def ex(x):
    """Return lower and upper fixed-point bounds on exp(x/S)."""
    if x<0:
        a,b=ex(-x)
        return S*S//b,up(S*S,a)
    assert x<=1024*S
    a=b=S
    for i in range(18,0,-1):
        a=S+a*x//(1024*S*i)
        b=S+up(b*x,1024*S*i)
    b+=1   # 3/19! < 1/S
    for _ in range(10):
        a=mul(a,a)
        b=roof(b,b)
    return a,b
def el(x):return 0 if x< -1024*S else ex(x)[0]
def eu(x):return ex(x)[1]
def logpart(a,b):
    # 1 <= a/b <= 2. Use 2*atanh((a-b)/(a+b)).
    assert b<=a<=2*b
    t=(a-b)*S//(a+b)
    r=mul(t,t)
    v=0
    for i in range(35,0,-2):
        v=2*S//i+mul(v,r)
    return mul(v,t)
ln2=logpart(2,1)
@lru_cache(400000)
def eta(x):
    assert 0<=x<=S
    if not x:return 0
    y=x;j=0
    while 2*y<=S:y*=2;j+=1
    return mul(x,j*ln2+logpart(S,y))
from pathlib import Path
import json
phi0=16180339887498948
assert phi0*phi0-phi0*S-S*S<0<(phi0+1)**2-(phi0+1)*S-S*S
L=145*S//100;K=350*S//100
assert el(-L//2-K//2)>7*S//100
step=S//1000

@lru_cache(None)
def logbot(x):
    assert 0<x<=1000*S
    a=x;j=0
    while a<S:a*=2;j-=1
    while a>=2*S:a//=2;j+=1
    return logpart(a,S)+j*(ln2 if j>=0 else ln2+100)
def upper_eta(x):
    if x>=20*step:return eta(x)+10000
    return 20*step-x-mul(x,logbot(20*step)+(10000 if x<0 else 0))
@lru_cache(None)
def bonuses(p):
    q=S-p
    vals=[(0,0),(230*step,0)]
    for d in range(230*step,480*step+1,step):
        a=mul(q-d,q-d);b=mul(q,q)-a;c=S-a-2*b
        inp=upper_eta(q-d)+2*upper_eta(d)+upper_eta(p-d)
        g=eta(a)+2*eta(b)+eta(c)-roof(roof(phi0+1,q),inp)-S//20000
        assert inp>0
        vals.append((d,g))
    return vals
@lru_cache(None)
def tilted(x):
    return ex(-mul(L,x)-mul(K,mul(x,x)))
