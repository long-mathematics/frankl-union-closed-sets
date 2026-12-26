from bridge import *
from functools import cache
def orbit(m,a):
 U=[(b,h)for b in sizes(15,m) for h in intersects(a,b,15) if b!=15]
 V=list(range(16-a))
 T=U+V
 G=[[Counter() for j in T]for i in T]
 for i,(b,h) in enumerate(U):
  w=comb(a,h)*comb(15-a,b-h)
  for j,(c,k) in enumerate(U[:i+1]):
   # pairs of B,C with fixed overlap with anchor A
   for x in intersects(h,k,a):
    for y in intersects(b-h,c-k,15-a):
     G[i][j][var(b,c,x+y,15)]+=w*comb(h,x)*comb(a-h,k-x)*comb(b-h,y)*comb(15-a-b+h,c-k-y)
   G[j][i]=G[i][j]
  for d in V:
   j=len(U)+d
   D=G[j][i];H=(301,(15,),a,1,d)
   for t in intersects(d,b-h,15-a):
    v=b-h-t
    if v==1 and not t:continue
    if h<a:
     if b:D[320,a,d,v,t,h]+=comb(a,h)*comb(d,t)*comb(15-a-d,v)
     else:D[H]+=1
    elif not v:D[H]+=comb(d,t)
    elif v==2 and not t:D[306,(15,),a,d]+=comb(15-a,2)
    else:D[308,(15,),a,v,t,d]+=comb(15-a,v+t)
   G[i][j]=D
 for d in V:
  j=len(U)+d
  G[j][j][301,(15,),a,1,d]=1
 return T,G
def orbits(m):
 for a in range(m,14):
  T,G=orbit(m,a)
  sc=[(comb(a,h)*comb(15-a,b-h))**2 for b,h in T[:len(T)-16+a]]+[1]*(16-a)
  yield T,G,sc
