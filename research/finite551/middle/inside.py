"""Rank counts inside a present r-set, with exact exterior mark classes."""
from unioncuts import *
from probe import paths,weight,perm
from functools import cache
@cache
def Q(r,j,a,b):
 return plus(*[(comb(r,a)*comb(a,h)*comb(r-a,b-h),Z(r,j,a,b,h))for h in intersects(a,b,r)])
def cond():
 for r in range(5,14):
  s=15-r
  T=list(range(3,r))
  for a in T:
   for b in range(3,a+1):
    # E[N_a N_b] and its first mark moment
    P=Q(r,0,a,b)
    M=plus((s,P),(-s,Q(r,1,a,b)))
    for h in range(s+1):
     for u in (1,-1):
      # lower weights (positive coefficients) times maximum conditional N_a N_b
      def bound(d,t):
       ca=cap(a,r);cb=cap(b,r)
       return plus((cb,Yentry(3,r,d,0,0,a))) if t else plus((ca,Yentry(3,r,d,0,0,b)))
      if (h==0 or h==s)and u*(s-2*h)<0:continue
      for t in (0,1):
       yield integer(plus((u,M),(-u*h,P),*[(-u*(d-h),bound(d,t)) for d in range(s+1) if u*(d-h)>0]))
def tagged():
 # For A in C with exactly t internal outgoing marks and f external ones,
 # f <= d_C. Every unmarked j-subset supporting C as maximum avoids all f.
 for r in range(10,15):
  s=15-r
  for a in range(3,r):
   for t in range(r-a+1):
    def hist(j):
     return plus(*[(comb(15,r)*comb(s,j)*comb(r,a)*F(weight(r+j,p),perm(15,s-j)*comb(r+j,r)),{(301,p,a,1,t):1}) for p in paths(r)])
    for j in range(1,s+1):
     yield integer(plus((1,hist(j)),*[(-comb(15,a)*comb(s-f,j),Yentry(3,a,t+f,r-a-t,t,a))for f in range(s+1-j)]))
from fractions import Fraction as F
def interior():
 for r in range(7,15):
  # Retain all exterior classes and the positive predecessor classes, omitting the
  # constant and the predecessor count when those would be redundant.
  A=list(range(3,r-1))
  D=list(range(16-r))
  T=list(range(1,cap(r-1,r)+1))
  X=[[Q(r,0,a,b)for b in A]for a in A]
  B=[[Yentry(3,r,d,0,0,a)for d in D]for a in A]
  V=[[{(321,r,a,a,t):comb(r,a)}for t in T]for a in A]
  U=[[Yentry(3,r,d,0,0,0)if e==d else {} for e in D]for d in D]
  W=[[{(310,r,d,t):1}for t in T]for d in D]
  P=[[{(310,r,d,t):1 for d in D}if v==t else {} for v in T]for t in T]
  G=[x+b+v for x,b,v in zip(X,B,V)]+[list(b)+u+w for b,u,w in zip(zip(*B),U,W)]+[list(v)+list(w)+p for v,w,p in zip(zip(*V),zip(*W),P)]
  mult=lcm(*(v.denominator for line in G for row in line for v in row.values()))
  H=[[{k:int(mult*v)for k,v in row.items()} for row in line] for line in G]
  yield list(range(len(G))),H,[mult*q for q in [comb(r,a)for a in A]+[1]*(len(D)+len(T))]
