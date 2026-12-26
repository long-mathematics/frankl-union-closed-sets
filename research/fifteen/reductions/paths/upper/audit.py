"""Exercise the deletion identities by counting actual subsets, independently of solver data."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pred import *
from direct import direct
from random import Random
from fractions import Fraction as Q
if not __debug__:raise SystemExit('Enable assertions')
top=(1<<n)-1

def explicit(g,m,stars):
 f={0,top}
 for b in g:f.update({a|b for a in f})
 # Direct construction of the largest member inside each host.
 largest=[0]*(top+1)
 for a in f:largest[a]=a
 for i in range(n):
  bit=1<<i
  for u in range(top+1):
   if bit&u:largest[u]|=largest[u^bit]
 assert set(largest)==f
 values=Counter()
 @cache
 def table(B):
  names=[a for a in f if not a&~B]
  k=B.bit_count()
  cnt=Counter()
  for a in names:
   for b in names:
    h=(a.bit_count(),b.bit_count(),(a&b).bit_count())
    cnt[h]+=1
  for (i,j,t),w in cnt.items():
   assert i==0 or i>=m
  return { (i,j,t):Q(cnt[i,j,t],comb(k,i)*comb(i,t)*comb(k-i,j-t))
           for i in sizes(k,m)for j in sizes(k,m)for t in intersects(i,j,k)}
 @cache
 def hist(B):
  k=B.bit_count()
  dist=Counter()
  if k<10:return dist
  cnt=Counter()
  for A in f:
   if A&~B:continue
   bits=A
   while bits:
    bit=bits&-bits
    cnt[A^bit]+=1
    bits^=bit
  A=B
  while A:
   a=A.bit_count()
   if m-1<=a<=k:dist[a,int(A in f),cnt[A]]+=Q(1,comb(k,a))
   A=(A-1)&B
  return dist
 @cache
 def extra(B):
  k=B.bit_count()
  z=Counter()
  if k<m+2:return z
  A=B
  while A:
   a=A.bit_count()
   if a>=m+2 and largest[A].bit_count()==a-2:z[305,a-2]+=Q(1,comb(k,a))
   A=(A-1)&B
  if k<10:return z
  inside=[a for a in f if a and a&~B==0]
  def bits(t):
   while t:
    i=t&-t
    yield i
    t^=i
  marks={a:sum(i for i in bits(B^a) if a|i in f) for a in inside}
  for A in inside:
   a=A.bit_count()
   r=k-a
   d=marks[A].bit_count()
   if r>=2:
    j=sum(1 for t in inside if t&A==A and t.bit_count()==a+2 and not (t&marks[A]))
    if j:z[306,a,d]+=Q(j,comb(k,a)*comb(r,2))
   if k>=12:
    for C in inside:
     if A&C!=A:continue
     j=(C^A).bit_count()
     t=(C&marks[A]).bit_count()
     i=j-t
     if i and j>=2 and (i,t)!=(2,0):z[308,a,i,t,d]+=Q(1,comb(k,a)*comb(r,j))
    for i in bits(marks[A]):
     z[302,a,d,marks[A|i].bit_count()]+=Q(1,comb(k,a)*r)
    if a>m:
     t=sum(A^i in f for i in bits(A))
     z[303,a,d]+=Q(t*(t-1),comb(k,a)*a*(a-1))
  return z
 from collections import defaultdict
 history=defaultdict(Counter)
 history[(n,)][top]=Q(1)
 for path in allpaths(m):
  for B,w in history[path].items():
   for i in range(n):
    if B>>i&1:
     C=largest[B^1<<i]
     history[path+(C.bit_count(),)][C]+=w/path[-1]
 for path,dist in history.items():
  k=path[-1]
  entries=Counter()
  for B,w in dist.items():
   for (tag,*shape),p in extra(B).items():values[(tag,path,*shape)]+=p*w
   for shape,p in hist(B).items():values[(301,path,*shape)]+=p*w
   for shape,p in table(B).items():entries[shape]+=p*w
  for shape,p in entries.items():
   idx=local(path,*shape)
   if idx in values:assert values[idx]==p
   values[idx]=p
 pairs={i:L[0] for i,L in stars.items()}
 assert set(stars)=={i for i in range(n) if top^(1<<i) not in f}
 for A in f:
  if not A:continue
  a=A.bit_count()
  d=sum(A^1<<i in f for i in range(n) if not (A>>i&1))
  t=sum(A^1<<i in f for i in range(n) if A>>i&1)
  l=sum(not(A>>i&1) for i in pairs)
  u=sum(A^1<<i in f for i in pairs if not (A>>i&1))
  z=sum(bool(A>>i&1) and not(A>>j&1) for i,j in pairs.items())
  r=sum(A^1<<j in f for j in pairs.values() if A>>j&1)
  values[309,a,d]+=Q(u,3*comb(n,a))
  for tag,v in enumerate([3,l,u,len(pairs)-l,r,z],310):values[tag,a,d,t]+=Q(v,3*comb(n,a))
 direct(f,pairs,m,values)
 from checkpartner import audit,audit_orbit
 audit(f,m,values)
 audit_orbit(f,m,values)
 def checkrow(row):
  h=sum(w*values[p] for p,w in row.items())
  assert h<=0,(h,row)
 for row in locrows(m,list(range(m,15))):checkrow(row)
 for row in cuts(m):checkrow(row)
 for row in flow(m):checkrow(row)
 for row in gaps(m):checkrow(row)
 for row in intervals(m):checkrow(row)
 # Last rows require strict deficiency, the examples need not satisfy it.
 for row in list(centerrows(m))[:-1]:checkrow(row)
 for row in list(predecessors(m))[:-1]:checkrow(row)
 lo=2*min(sum(not(A>>i&1)for A in f)for i in stars)-1
 for row in splitrows(m,lo):checkrow(row)
 # Skip first-child size floors, intended for strict counterexamples only.
 for i,row in enumerate(strong(m,245)):
  if i>=sum(len(sizes(j,m)) for j in (12,13,14)):checkrow(row)
 print('Minimum allowed',m,'actual rows',len(f),'reachable histories',sum(bool(h) for h in history.values()),'PASS',flush=True)
if __name__=='__main__':
 rng=Random(721)
 for m,stars in [(5,{0:[1]}),(4,{0:[1],2:[3]}),(3,{0:[1,6],2:[3],4:[5]})]:
  ordinary=[i for i in range(n)if i not in stars and all(i not in L for L in stars.values())]
  g=[top^sum(1<<j for j in [i]+stars.get(i,[]))for i in range(n)]
  for _ in range(1):
   g.append(sum(1<<j for j in rng.sample(ordinary,m)))
  for i,L in stars.items():
   core=sum(1<<j for j in rng.sample(ordinary,max(m,5)))
   g.append(core)
   for mask in range(1<<len(L)):
    g.append(core|1<<i|sum(1<<j for b,j in enumerate(L)if mask>>b&1))
  # close under adding each applicable leaf, including at omission generators
  for i,L in stars.items():
   for y in L:g.extend([a|1<<y for a in g if a>>i&1])
  explicit(g,m,stars)
