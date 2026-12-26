from pathlib import Path
import sys
from carry import *
from fractions import Fraction as F
from math import perm
@cache
def weight(k,p):
    r=p[-1]
    if r>k:return 0
    if k==15:return int(len(p)==1)
    return (k+1-r)*weight(k+1,p)+(p[-2]*weight(k+1,p[:-1]) if len(p)>1 else 0)
@cache
def paths(r):
    return [p for p in allpaths(3) if p[-1]==r]
@cache
def Z(r,j,a=0,b=0,h=0):
    k=r+j
    den=perm(15,15-k)*comb(k,r)
    res=Counter()
    for p in paths(r):
        if w:=weight(k,p): res[local(p,a,b,h)]+=F(w,den)
    return dict(res)
