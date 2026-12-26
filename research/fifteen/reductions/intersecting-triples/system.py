from collections import Counter
from math import comb,perm
from functools import cache
from pathlib import Path
import json
here=Path(__file__).resolve().parent
@cache
def cap(i,j):
 assert 3<=i<=j
 if i==3:return j//2 if j>=4 else 1
 direct={(4,5):4,(4,6):6,(4,7):9,(4,8):11,(5,7):13,(6,8):25}
 if (i,j)in direct:return direct[i,j]
 if i==j:return 1
 return j*cap(i,j-1)//(j-i)
def inter(i,a,r):return range(max(0,i+a-r),min(i,a)+1)
def sub(s):
 u=s
 while s:yield s;s=(s-1)&u
 yield 0
def lin(*pairs):
 z=Counter()
 for w,x in pairs:
  if x!=None:z[x]+=w
 return {x:w for x,w in z.items() if w}
def add(*terms):return lin(*[(v*w,x)for v,y in terms for x,w in y.items()])
def setup(name,cut=5,audit=False):
 d=json.load((here/(name+'.json')).open())
 n=len(d['weights']);r=14-n;b=(1<<n)-1;Y=b+1;top=2*Y-1;T=d['triples']
 G={0,*T,b}
 def move(s,p):return (s&Y)|sum(1<<j for i,j in enumerate(p)if s>>i&1)
 S={s:min(move(s,p)for p in d['permutations'])for s in range(top+1)}
 C=Counter(S.values());U=sorted(C)
 anchors=(0,b,top)
 @cache
 def X(i,s):
  if i==0 and s in G or i==r and s==top:return ()
  if s==Y or i+s.bit_count()<3 or i+s.bit_count()==3 and s and s not in T:return None
  return 1,i,S[s]
 @cache
 def F(a,x,i,s,h):
  # first factor is anchor
  assert x in anchors
  u=X(a,x);v=X(i,s)
  if u==None or v==None:return None
  if not u:return v
  if not v:return u
  if a==i==h:
   if s in {x|g for g in G}:return u
   if x in {s|g for g in G}:return v
  if s in anchors and v<u:u,v=v,u
  return 2,h,u,v
 W=json.load((here/(name+'facet0.json')).open())
 def local(extra):
  for y in (0,Y):
   for row in W[:extra]:
    yield [(v*C[s],s|y)for s,v in zip((s for s in U if s<Y),row,strict=True) if v]
   for j,q,w,v in ([(1,0,69,0),(3,16,-145,-368)]if n==5 else [(1,0,50,0),(7,4,342,-40),(3,8,90,-80)]):
    def D(s):return sum(t for i,t in enumerate(d['weights']) if s>>i&1)-d['threshold']
    yield [(C[s]*(q-j*D(s)),s|y)for s in U if s<Y]+[(w,b|y),(v-w,y)]
  for s in U:
   for g in G:
    if s|g!=s:yield [(1,s),(-1,s|g)]
   if s.bit_count()>=2:
    yield [(1,s^(1<<j))for j in range(n+1) if s>>j&1]+[(1-s.bit_count(),s),(-1,top if s&Y else b)] if not s&Y else [(1,s^(1<<j))for j in range(n) if s>>j&1]+[(1-(s&b).bit_count(),s),(-1,top)]
 ell=list(local(cut))
 def generate():
  for i in range(r+1):
   for z in local(len(W)):yield lin(*[(w,X(i,s))for w,s in z])
   for s in U:
    if X(i,s)==None:continue
    k=i+s.bit_count()
    for t in sorted({3,4,5,6,k-1}):
     if not 3<=t<k:continue
     l=cap(t,k-1)
     yield lin((-l,()),(l-cap(t,k),X(i,s)),*[(comb(i,t-j.bit_count()),X(t-j.bit_count(),j)) for j in sub(s) if 0<=t-j.bit_count()<=i])
  for a in range(r+1):
   for x in anchors:
    u=X(a,x)
    if u==None:continue
    z=[Counter({u:1})for _ in range(n+1)]+[Counter({u:a}),Counter({u:r-a})]
    mass=Counter();coat=Counter();tri=Counter()
    for i in range(r+1):
     for h in inter(a,i,r):
      j=i+a-h;N=comb(a,h)*comb(r-a,i-h)
      def f(s):return F(a,x,i,s,h)
      for s in S:
       k=f(s)
       if k==None:continue
       for l in range(n+1):z[l][k]+=N*(2*((s>>l)&1)-1)
       z[n+1][k]+=N*(2*h-a)
       z[n+2][k]+=N*(2*(i-h)-(r-a))
       mass[k]+=N
       if i+s.bit_count()==14:coat[k]+=N
       if i==3 and s==0:tri[k]+=N
      if not u:continue
      for w in ell:
       yield lin(*[(v,f(s))for v,s in w])
      for s in U:
       v=X(i,s);k=f(s)
       if v==None:continue
       yield lin((1,k),(-1,u));yield lin((1,k),(-1,v));yield lin((1,u),(1,v),(-1,k),(-1,()))
       t=x|s
       yield lin((1,k),(-1,F(a,x,j,t,a)))
       if s in anchors:yield lin((1,k),(-1,F(i,s,j,t,i)))
       if t in anchors:yield lin((1,k),(-1,F(j,t,i,s,i)))
       if x==0:
        yield lin((1,k),(-1,F(j,b|(s&Y),i,s,i)))
        if a>=3:
         m=comb(i,h);l=min(m,cap(a,j));c=min(l,cap(a,j-1)) if j>a else l
         yield lin((m,k),(c-l,F(j,0,j,s,j)),(-c,X(j,s)))
    if audit:continue
    yield from z
    yield add((361,{u:1}),(-1,mass))
    yield add((-1519,{u:1}),(1,mass))
    yield add((12,{u:1}),(-1,coat))
    yield add((-3,{u:1}),(1,tri))
  for i in range(r+1):
   for s in U:
    v=X(i,s)
    if v==None:continue
    for a in range(1,r):
     for h in inter(a+1,i,r):
      for x in anchors:
       row=[(-1,v),(-a,F(a+1,x,i,s,h))]
       if h:row.append((h,F(a,x,i,s,h-1)))
       if h<=a:row.append((a+1-h,F(a,x,i,s,h)))
       yield lin(*row)
    for a in range(4,r+1):
     for h in inter(i,a,r):
      for t in range(3,a):
       l=cap(t,a-1)
       yield lin((-l,v),(l-cap(t,a),F(a,0,i,s,h)),*[(comb(h,j)*comb(a-h,t-j),F(t,0,i,s,j))for j in inter(t,h,a)])
 rows=[];seen=set()
 for z in generate():
  if not z or max(z.values())<=0:continue
  w=tuple(sorted((k,v)for k,v in z.items()if v))
  if w not in seen:rows.append(dict(w));seen.add(w)
 def blocks():
  for l in range(r//2+1):
   ts=[(i,s)for i in range(l,r+1-l)for s in anchors if X(i,s)!=None and (X(i,s) or s==0 and i==0)]
   def block(a,x,i,s):
    def term(h):
     return sum((-1)**j*comb(l,j)*perm(h,l-j)*perm(r-i-a+h,l-j)*perm(i-h,j)*perm(a-h,j)for j in range(l+1))
    return lin(*[(term(h)*comb(r,a)*comb(a,h)*comb(r-a,i-h),F(a,x,i,s,h)) for h in inter(a,i,r)])
   yield [[block(*u,*v)for v in ts] for u in ts]
 total=lin(*[(comb(r,i),X(i,s))for i in range(r+1)for s in S])
 return rows,list(blocks()),total
