import json,sys
from collections import Counter
from functools import cache
from pathlib import Path
from math import comb
from itertools import combinations,permutations
M=range(1<<15)
top=M[-1]
here=Path(__file__).resolve().parent
def sub(x):
 x0=x
 while True:
  yield x
  if not x:break
  x=(x-1)&x0
sys.path.insert(0,str(here/'upper'))
from limits import cap
from constraints import inequalities,var
from pred import cuts,flow,strong,gaps,intervals,centerrows,predecessors,splitrows
def rankrows(lo,hi):
 for rows in (inequalities(3,lo,hi),cuts(3),flow(3),strong(3,lo),gaps(3),intervals(3),centerrows(3),predecessors(3),splitrows(3,lo)):
  for r in rows:yield {(99,)+k if k else ():v for k,v in r.items()}
def line(*terms):
 z=Counter()
 for w,x in terms:
  if x is not None:z[x]+=w
 return {k:v for k,v in z.items()if v}
def diff(x,y):
 return line(*((v,k)for k,v in x.items()),*((-v,k)for k,v in y.items()))
def mask(a):return (1<<a)-1
def counts(x,y):return x.bit_count(),y.bit_count(),(x&y).bit_count()
class System:
 def __init__(self,name,k,lo,hi):
  self.name=name;self.k=k;self.lo=lo;self.hi=hi
  data=json.loads((here/(name+'.json')).read_text()) if name!='S' else dict(weights=[],threshold=0,triples=[],permutations=[[]])
  n=len(data['weights']);self.n=n;self.u=n+3*k
  self.core=mask(self.u);self.free=top^self.core
  self.b=mask(n)
  self.T=[7<<(n+3*j)for j in range(k)]
  self.generators=data['triples']+self.T
  self.required={0,top}
  for t in self.generators:self.required|={x|t for x in self.required}
  if n:self.required|={top^self.b^s for s in range(1<<n) if name=='D2' or not s or s.bit_count()>=3}
  A=[[sum(1<<p[j] for j in range(n)if s>>j&1)for s in range(1<<n)]for p in data['permutations']]
  sig=[min(g[s]for g in A)for s in range(1<<n)]
  self.joint=[[min((g[s],g[t])for g in A)for t in range(1<<n)]for s in range(1<<n)]
  self.B=[];self.shapes=[]
  for x in M:
   shp=(1,sig[x&self.b],tuple(sorted((x&t).bit_count()for t in self.T)),(x>>self.u).bit_count())
   self.shapes.append(shp)
   self.B.append(() if x in self.required else None if x.bit_count()<=3 else shp)
  self.reps={y:x for x,y in enumerate(self.B)if y}
  self.C=Counter(self.shapes)
  W=data['weights'];t=data['threshold']
  z=[sum(w for j,w in enumerate(W) if s>>j&1)-t for s in range(1<<n)]
  self.support=[]
  for d,a,b,c in ([(1,0,69,0),(3,16,-145,-368)] if name=='P2' else [(1,0,50,0),(7,4,342,-40),(3,8,90,-80)]):
   self.support.append([a-d*v+b*(s==self.b)+(c-b)*(s==0) for s,v in enumerate(z)])
  rep=sorted(set(sig))
  for w in (json.loads((here/(name+'facet0.json')).read_text()) if n else []):
   self.support.append([w[rep.index(s)] for s in sig])
  self.traces=[[1-sum((x>>i)&1 for i in range(3)if i!=j)-int(x==1<<j)for x in range(8)]for j in range(3)]
  self.traces.extend([[w[x.bit_count()]for x in range(8)] for w in ([0,1,-1,-1],[0,2,-1,-3])])
 def pair(self,x,y):
  u=self.u
  return (2,self.joint[x&self.b][y&self.b],tuple(sorted(counts(x&t,y&t)for t in self.T)),counts(x>>u,y>>u))
 def both(self,x,y):
  return min(self.pair(x,y),self.pair(y,x))
 def globalrows(self):
  yield [(1,x)for x in M if x.bit_count()==4]+[(-68 if len(self.generators)>1 else -67,0)]
  # A point of any prescribed triple cannot be a leaf.
  yield [(2*(x&self.free).bit_count()-self.free.bit_count(),x)for x in M]+[(150+self.free.bit_count(),0)]+[(-10,top^(1<<j))for j in range(15)]
  # A point of pair support cannot be a center.
  for j in range(self.n):yield [(1,0),(-1,top^(1<<j))]
  # Any center has a leaf in the free block. Triple union orbit
  # gives full lifts on the largest exterior for every isolated triple.
  yield [(1,x)for x in M]+[(-self.hi,0)]
  yield [(-1,x)for x in M]+[(self.lo,0)]
  for j in range(15):
   yield [(2*((x>>j)&1)-1,x)for x in M]+[(1,0)]
  yield [(12,0)]+[(-1,top^(1<<j))for j in range(15)]
  if self.name=='P2':yield [(29,0)]+[(-1,top^x)for x in range(32)]
  for t in self.T:
   for s in sub(t):yield [(1,0)]+[(-1,(self.core^t)|x|s)for x in sub(self.free)]
 def rows(self,anchors,mode=0):
  B=self.B
  shapes=set(B[A]for A in anchors)
  glob=list(self.globalrows())
  def substitute(r,F):return line(*((w,F[x])for w,x in r if w))
  for A in [0]+anchors:
   a=B[A]
   if A:
    assert a
    S=[self.pair(A,x)for x in M]
    F=[None if v is None else a if v==() or A==x else min(S[x],self.pair(x,A)) for x,v in enumerate(B)]
    reps={s:x for x,s in enumerate(S)}
   else:
    F=B
    S=[self.pair(0,x)for x in M];reps={s:x for x,s in enumerate(S)}
   def lifts(r):
    z=substitute(r,F)
    if z:yield z
    if A:
     y=diff(substitute(r,B),z)
     if y:yield y
   for r in glob:yield from lifts(r)
   for x in reps.values():
    if B[x]==None:continue
    if A:
     if B[x]:
      yield line((1,F[x]),(-1,B[x]))
      yield line((1,F[x]),(-1,a))
      yield line((-1,F[x]),(1,B[x]),(1,a),(-1,()))
     if x|A not in (x,A):
      yield line((1,F[x]),(-1,F[x|A]))
      if B[x] and B[x|A] and (B[x]in shapes or B[x|A] in shapes):yield line((1,F[x]),(-1,self.both(x,x|A)))
    for t in self.generators:
     if x|t!=x:yield from lifts([(1,x),(-1,x|t)])
   for x in reps.values():
    # Missing centers in the triple supports need missing leaves outside them.
    gap=(self.free^ (x&self.free)).bit_count()
    miss=[i for i in range(self.u)if not x>>i&1]
    if B[x]!=None and len(miss)>gap:
     yield from lifts([(len(miss)-gap,x)]+[(-1,top^(1<<i))for i in miss])
    if A and not x&A:
     bits=[1<<i for i in range(15) if A>>i&1]; b=len(bits)
     for j in range(1,b):
      yield line((-comb(b,j+1),F[x|A]),*[(b-j,F[x|sum(v)]) for v in combinations(bits,j)],*[(-j,F[x|sum(v)]) for v in combinations(bits,j+1)])
   # Tests on the rank of every small host. A missing host has a spare point.
   for y in reps.values():
    n=y.bit_count()
    if n<5:continue
    if n>=5:
     bits=[t for t in range(15) if y>>t&1]
     yield from lifts([(1,y^(1<<j)) for j in bits]+[(-1,0),(1-n,y)])
     if n<=9 or not A or not y&self.core:
      for b in range(4,min(n-1,7)+1):
       if b==n-1 and cap(b,n)==n:continue
       if A and b>4 and n>8:continue
       u=cap(b,n-1)
       yield from lifts([(1,x)for x in sub(y)if x.bit_count()==b]+[(-u,0),(u-cap(b,n),y)])
     # if a member C contains the extra positions to include the upper support
     for t in self.generators:
      v=t&y
      if v.bit_count()>=2 and v!=t:
       yield from lifts([(1,y^(1<<j))for j in bits if t>>j&1]+[(1-v.bit_count(),y),(-1,y|t)])
   for t in ([self.b]if self.b else [])+self.T:
    shift=(t&-t).bit_length()-1
    seen=set()
    tests=self.support if t==self.b else self.traces
    for x in sub(top^t):
     if S[x]in seen:continue
     seen.add(S[x])
     for w in tests:yield from lifts([(c,x|(j<<shift))for j,c in enumerate(w)if c])

  yield from rankrows(self.lo,self.hi)
  from bridge import dr,partners,bridge
  for g in (dr,partners,bridge):
   for r in g(3,self.lo,self.hi):
    if r:yield {(99,)+k if k else ():v for k,v in r.items()}
  yield from self.links(anchors)
 def links(self,anchors):
  B=self.B
  for a in [0,3]+sorted(set(A.bit_count()for A in anchors if A.bit_count()<=self.rmax)):
   reps=[A for A in anchors if A.bit_count()==a]
   reps.extend({self.shapes[x]:x for x in sorted(self.required) if x.bit_count()==a}.values())
   types=[self.shapes[x] for x in reps]
   assert len(set(types))==len(types)
   assert set(types)=={self.shapes[x]for x in M if x.bit_count()==a and B[x]!=None}
   sums={}
   for A in reps:
    mult=self.C[self.shapes[A]]
    for x,v in enumerate(B):
     if v is None:continue
     y=v if B[A]==() else B[A] if x==A or v==() else self.both(A,x)
     pair=x.bit_count(),(x&A).bit_count()
     if pair not in sums:sums[pair]=Counter()
     sums[pair][y]+=mult
   for (b,h),z in sums.items():
    t=var(a,b,h,15)
    z[(99,)+t if t else ()]-=comb(15,a)*comb(a,h)*comb(15-a,b-h)
    r={k:v for k,v in z.items() if v}
    if r:
     yield r
     yield {k:-v for k,v in r.items()}
  for i in (1,2):
   if not any((x&y).bit_count()==i for x in self.generators for y in self.generators):
    yield {(99,3,3,i):1}

class Single(System):
 def rows(self,anchors,mode=0):
  yield from super().rows(anchors,mode)
  from fib import axes,bands,swaps,joincuts,fibers,chosen
  for g in (axes(3),bands(3,self.lo,self.hi),swaps(3),joincuts(3,json.loads((here/'upper'/'both.json').read_text())),(z for _,z in fibers(3,chosen()))):
   for r in g:
    if r:yield {(99,)+k if k else ():v for k,v in r.items()}
