from limits import *
from math import perm,sqrt
n=15
def gram(a,b,u,l):
 j=a+b-u
 return sum((-1)**i*comb(l,i)*perm(j,l-i)*perm(n-u,l-i)*perm(a-j,i)*perm(b-j,i) for i in range(l+1))
def bins(m):
 T=sizes(n,m)
 for a in T:
  for b in T:
   for h in intersects(a,b,n):
    yield a,b,h,var(a,b,h,n),comb(n,a)*comb(a,h)*comb(n-a,b-h)
def kernel(m,l):
 U=[i for i in sizes(n,m) if min(i,n-i)>=l]
 data=[[Counter() for _ in U]for _ in U]
 for a,b,h,k,w in bins(m):
  if a in U and b in U:data[U.index(a)][U.index(b)][k]+=gram(a,b,a+b-h,l)*w
 return U,data
def more(m,lo,hi):
 for a in sizes(n,m):
  pop=point(a,0,0,n)
  t=Counter()
  for b in sizes(n,m):
   for h in intersects(a,b,n):t[var(a,b,h,n)]+=comb(a,h)*comb(n-a,b-h)
  yield plus((1,t),(-hi,pop))
  yield plus((-1,t),(hi,pop),(1,{var(b,0,0,n):comb(n,b) for b in range(m,n)}),(1,constant(2-hi)))
 mass=Counter()
 for a,b,h,k,w in bins(m):mass[k]+=w
 yield plus((1,mass),(-(lo+hi),{var(b,0,0,n):comb(n,b) for b in range(m,n)}),(1,constant(lo*hi-2*(lo+hi))))
from pathlib import Path
