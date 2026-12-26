from collections import Counter
from math import comb, perm
from functools import cache
from pathlib import Path
import json
import core, child as loc
HERE=Path(__file__).resolve().parent
def plus(*rows):
    c=Counter()
    for w,r in rows:
        for k,v in r.items():
            c[k]+=w*v
    return {k:v for k,v in c.items() if v}

def addrows(R,rows):
 seen=set(tuple(sorted(z.items()))for z in R)
 for z in rows:
  t=tuple(sorted((k,w)for k,w in z.items() if w))
  if t and t not in seen and any(w>0 for k,w in t):
   R.append(dict(t));seen.add(t)
@cache
def ext(name,low=0,high=3):
 X,F,S,r,top,G,U=core.setup(name,low,high,keys=True)
 def gg(a,b,h,l):
  return sum((-1)**i*comb(l,i)*perm(h,l-i)*perm(r-a-b+h,l-i)*perm(a-h,i)*perm(b-h,i) for i in range(l+1))
 def block(l):
  T=[(a,s)for a in range(l,r-l+1)for s in [0,top] if X(a,s) or (l==a==s==0)]
  def build(a,x,b,y):
   H=Counter()
   for h in core.inter(a,b,r):
    z=F(a,x,b,y,h)
    if z==None:continue
    H[z]+=gg(a,b,h,l)*comb(r,a)*comb(a,h)*comb(r-a,b-h)
   return H
  return [[build(*u,*v)for v in T]for u in T]
 return X,F,S,r,top,G,U,[block(l) for l in range(r//2+1)]
def planes(name,low,high,cut,allcuts=False):
 X,F,S,r,top,G,U,_=ext(name,low,high)
 sz=Counter(S.values())
 W=json.load((HERE/(name+'facet0.json')).open())
 for i in range(r+1):
  for a in range(r+1):
   for h in core.inter(a,i,r):
    for w in W[:(cut if a else 500)]:
     def row(g):
      z=Counter()
      for s,c in zip(U,w):
       if not c:continue
       x=F(a,g,i,s,h)if g>=0 else X(i,s)
       if x!=None:z[x]+=c*sz[s]
      return z
     if a==0:
      yield row(-1);continue
     u=row(0);o=row(top)
     yield u;yield o
     yield plus((1,o),(-1,u))
     if allcuts:
      yield plus((1,row(-1)),(-1,o))
      yield plus((1,row(-1)),(-1,u))
def transport(name,low=0,high=3):
 X,F,S,r,top,G,U,_=ext(name,low,high)
 def c(*pairs):
  z=Counter()
  for w,x in pairs:
   if x!=None:z[x]+=w
  return {k:v for k,v in z.items()if v}
 for a in range(3,r+1):
  if not X(a,0):continue
  for i in range(1,r+1):
   for h in core.inter(a,i,r):
    j=a+i-h
    for x in U:
     if not X(i,x):continue
     P=F(a,0,i,x,h)
     # transport singleton / trace masses
     yield c((1,P),(-1,F(i,top,j,x,i)))
     yield c((1,P),(-1,F(i,0,j,x,i)),(-1,F(a,0,i,top,h)),(1,F(a,0,i,0,h)))
     yield c((1,P),(-1,F(j,0,i,x,i)),(-1,F(a,0,i,top,h)),(1,F(a,0,i,0,h)))
     yield c((1,P),(-1,F(j,0,j,x,j)),(-1,F(a,0,i,top,h)),(1,F(a,0,i,0,h)))
     # moving from occupied to pure endpoint
     if j==a:
      yield c((1,P),(-1,F(j,0,j,x,j)),(1,F(j,top,j,x,j)),(-1,F(i,top,j,x,i)),(-1,X(j,top)),(1,X(j,0)))
     # joint (A pure, I active) implies (I active and J pure) or I impure
     # additional: h_x(I) u_A + u_I h_x(A) <= u_I h_x(J) + u_A h_x(J) already known
     # same masks triangle
     if i==j:continue
     yield c((1,F(j,0,i,x,i)),(-1,F(i,top,j,x,i)))
 # full local score with all forced known common upper bounds at conditioned fibres
 for a in range(r+1):
  for x in [0,top]:
   if X(a,x)==None:continue
   for i in range(r+1):
    for h in core.inter(a,i,r):
     def Y(y):return F(a,x,i,y,h)
     for y in U:
      if X(i,y)==None:continue
      for g in G:
       w=y&g
       if w.bit_count()<2:continue
       preds=[y^(1<<z)for z in range(top.bit_length())if w>>z&1]
       if i+y.bit_count()<=3:continue
       yield c(*[(1,Y(s))for s in preds],(1-len(preds),Y(y)),(-1,Y(y|g)))
      if i>1 and X(i-1,y)!=None:
       w=[(h,F(a,x,i-1,y,h-1))] if h else []
       if i>h:w.append((i-h,F(a,x,i-1,y,h)))
       yield c(*w,(1-i,Y(y)),(-1,X(a,x)))
def center(name):
 X,F,S,r,top,G,U,B=ext(name)
 sz=Counter(S.values())
 # A center exterior to the support has an exterior leaf. Count these centers.
 for a in range(r+1):
  for g in [0,top]:
   x=X(a,g)
   if x==None:continue
   def line(g):
    z=Counter({X(a,g):11*r})
    for i in range(r+1):
     for h in core.inter(a,i,r):
      c=comb(a,h)*comb(r-a,i-h)
      for s in U:
       y=F(a,g,i,s,h)
       if y!=None:z[y]+=c*((2*i-r)*sz[s]-10*(i==r-1 and s==top))
    return z
   yield line(g)
   if g==0:yield plus((1,line(top)),(-1,line(0)))
 # Supported centers.
 cm=Counter({():r,X(r-1,top):-r})
 cc=Counter(cm);lc=Counter({():r})
 for i in range(r+1):
  for s in U:
   x=X(i,s)
   if x==None:continue
   # C = all center pairs, A = center incidences
   scale=sz[s]*comb(r,i)
   A=Counter({x:i});D=Counter({x:r-i})
   if i:A[F(r-1,top,i,s,i-1)]-=i
   if i<r:D[F(r-1,top,i,s,i)]-=r-i
   tot=plus((1,A),(1,D))
   yield plus((1,tot),(-3,{x:1}))
   yield plus((2,D),(-(r-i),{x:1}))
   cc.update({k:v*scale for k,v in plus((1,A),(-1,D)).items()})
   lc.update({k:v*scale for k,v in plus(((2*i-r),{x:1}),(-1,A),(1,D)).items()})
 yield cc;yield plus((1,lc),(9,cm))
def delsys(name,depth):
 X,F,S,r,top,G,U,B=ext(name)
 def shift(k):
  if not k:return ()
  if len(k)==1:return X(k[0],0)
  if len(k)==3:return F(k[0],0,k[1],0,k[2])
  return (500,)+k
 def tr(row):
  z=Counter()
  for k,v in row.items():
   y=shift(k)
   if y!=None:z[y]+=v
  return dict(z)
 L=[];blocks=[]
 for p in loc.paths(r,depth):
  for z in loc.linear(3,p):
   if all(not k or k[0]!=200 or len(k[1])<=depth+1 for k in z):L.append(tr(z))
 for T,A,_ in loc.family(3,r,depth):
  if any(k and k[0]==200 for line in A for v in line for k in v):
   blocks.append([[tr(v) for v in line]for line in A])
 return L,blocks
def capacities(name,L,H):
 X,F,S,r,b,G,U,B=ext(name)
 a=r-1
 u=X(a,0)
 z=Counter(F(a,0,a,s,a) for s in S)
 o=Counter()
 m=Counter()
 for i in range(r+1):
  if i<=a:o[F(a,0,i,b,i)]+=comb(a,i)
  for h in core.inter(a,i,r):
   for s in S:
    y=F(a,0,i,s,h)
    if y!=None:m[y]+=comb(a,h)
 # floor linear lower bound on O + t z from m
 from math import isqrt
 for t in range(1,18):
  c=isqrt(2000000*(L+1)*t)
  d=isqrt(2000000*(H+1)*t)
  yield plus((H*c-L*d,{u:1}),(d-c,m),(-1000*(H-L),o),(-1000*t*(H-L),z))
 yield plus((L,{u:1}),(-1,m))
 yield plus((-H,{u:1}),(1,m))
def apex(name):
 X,F,S,r,b,G,U,B=ext(name)
 if name=='D2':
  for s in U:
   if X(r,s):yield {():1,X(r,s):-1}
  return
 # P2 omits only masks in {1,5} or {4,12,20}, up to symmetry
 # alpha = missing private singleton case, 1-alpha = shared
 k=(699,)
 for s in U:
  t=X(r,s)
  if t:
   n=sum(v==s for v in S.values())
   a=sum(S[q]==s for q in [1,5])
   d=sum(S[q]==s for q in [4,12,20])
   yield plus((n-d,{():1}),(d-a,{k:1}),(-n,{t:1}))
def form(name,cut,depth,tran,H):
 X,F,S,r,b,G,U,B=ext(name)
 sz=Counter(S.values());mass=Counter()
 for i in range(r+1):
  for s in U:
   x=X(i,s)
   if x!=None:mass[x]+=comb(r,i)*sz[s]
 R=core.setup(name,0,3)
 addrows(R,apex(name))
 addrows(R,planes(name,0,3,cut,True))
 addrows(R,center(name))
 if tran:addrows(R,transport(name,0,3))
 if depth:
  L,blocks=delsys(name,depth)
  addrows(R,L);B=B+blocks
 addrows(R,capacities(name,361,H))
 addrows(R,[plus((1,mass),(-H,{():1})),plus((-1,mass),(361,{():1}))])
 return R,B,mass
