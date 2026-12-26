"""Rank and block constraints for four disjoint triples."""
import sys,json,gzip
from collections import Counter
from pathlib import Path
from math import comb
from itertools import combinations
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'upper'))
from constraints import inequalities,var
from pred import cuts as rankcuts,flow,strong,gaps,intervals,centerrows,predecessors,splitrows
def shape(x,t):return tuple(sorted(((x>>(3*j))&7).bit_count() for j in range(t)))
def coeff(s,w):
 if len(s)==1:return w[s[0]]
 raise ValueError(s)
TYPES=set()
def base(k):
 if k==(3,3,3,3,3) or (k[-1]==0 and not any(x in [1,2]for x in k)):return ()
 if sum(k)<=3:return None
 return k
def shape4(x):return shape(x,4)+((x>>12).bit_count(),)
def sigkey(a,x):
 u=tuple((((a>>(3*j))&7).bit_count(),((x>>(3*j))&7).bit_count(),(((a&x)>>(3*j))&7).bit_count())for j in range(5))
 return tuple(sorted(u[:4]))+u[-1:]
def sigpair(a,x):return (9,)+min(sigkey(a,x),sigkey(x,a))
def flag(A):
 n=1<<15;M=range(n)
 shapes=[shape4(x)for x in M]
 B=[base(s)for s in shapes]
 a=B[A]
 assert a, (A,shapes[A])
 def signature(x):return sigkey(A,x)
 def Q(x):
  if B[x]==None:return None
  if B[x]==() or A==x:return a
  return sigpair(A,x)
 F=[Q(x)for x in M]
 def put(*pairs):
  z=Counter()
  for w,k in pairs:
   if k!=None:z[k]+=w
  return {k:w for k,w in z.items() if w}
 reps={signature(x):x for x in M}

 # total 14 sets and supported order
 co=[32767^(1<<i) for i in range(15)]
 fours=[x for x in M if x.bit_count()==4]
 yield put((-69,a),*[(1,F[x])for x in fours])
 yield put((-69,()),(69,a),*[(1,B[x])for x in fours],*[(-1,F[x])for x in fours])
 # every triple gap has some pure fibre with this singleton
 for v in range(8):
  inds=[((32767^7)&4095)|v|(m<<12)for m in range(8)]
  yield put((1,a),*[(-1,F[x])for x in inds])
  yield put((1,()),(-1,a),*[(-1,B[x])for x in inds],*[(1,F[x])for x in inds])
 freq=[2*(x>>12).bit_count()-3 for x in M]
 yield put((153,a),*zip(freq,F),*[(-10,F[x])for x in co])
 yield put((153,()),(-153,a),*zip(freq,B),*zip([-w for w in freq],F),*[(-10,B[x])for x in co],*[(10,F[x])for x in co])
 yield put((12,a),*[(-1,F[x])for x in co])
 yield put((12,()),(-12,a),*[(-1,B[x])for x in co],*[(1,F[x])for x in co])
 # every singleton appears, forces all 8 traces at some U.
 # the only exterior coordinates beyond the other triples are in the last block
 for v in range(8):
  yield put((1,()),*[(-1,B[((32767^7)&4095)|v|(m<<12)]) for m in range(8)])
 # conditioned global rows
 for sign,H in BOUNDS:
  yield put((-H*sign,a),*[(sign,k)for k in F])
  yield put((-H*sign,()),(H*sign,a),*[(sign,k)for k in B],*[(-sign,k)for k in F])
 for j in range(15):
  vals=[2*((x>>j)&1)-1 for x in M]
  yield put((1,a),*zip(vals,F))
  yield put((1,()),(-1,a),*zip(vals,B),*zip([-v for v in vals],F))
 for x in reps.values():
  yield put((1,F[x]),(-1,B[x]))
  yield put((1,F[x]),(-1,a))
  yield put((-1,F[x]),(1,a),(1,B[x]),(-1,()))
  yield put((1,F[x]),(-1,F[A|x]))
  if A|x not in (A,x) and B[A|x]!=() and B[x]!=None and (B[x] in TYPES or B[A|x] in TYPES):
   if B[x]!=():yield put((1,F[x]),(-1,sigpair(A|x,x)))
  for i in range(4):
   y=x|(7<<(3*i))
   yield put((1,F[x]),(-1,F[y]))
   yield put((1,B[x]),(-1,B[y]),(-1,F[x]),(1,F[y]))
 # Every point used by a triple has a private trace and cannot be a leaf.
 # Missing coatom i forces a free leaf below i. In a row x each such missing i
 # outside x needs a distinct free point outside x.
 for x in reps.values():
  gap=3-(x>>12).bit_count()
  miss=[i for i in range(12)if not x>>i&1]
  if len(miss)>gap:
   c=len(miss)-gap
   yield put((c,F[x]),*[(-1,F[co[i]]) for i in miss])
   yield put((c,B[x]),(-c,F[x]),*[(-1,B[co[i]])for i in miss],*[(1,F[co[i]])for i in miss])
  # a known anchor forces its full trace at every occupied exterior
  if x&A==0:
   bits=[j for j in range(15) if A>>j&1]
   for i in range(1,len(bits)):
    d=len(bits)-i
    yield put((-comb(len(bits),i+1),F[x|A]),*[(d,F[x|sum(1<<j for j in v)])for v in combinations(bits,i)],*[(-i,F[x|sum(1<<j for j in v)])for v in combinations(bits,i+1)])
 # Local inequalities at one triple, before and after conditioning.
 for l in (1,):
  seen=set()
  for blocks in combinations(range(4),l):
   mask=sum(7<<(3*j) for j in blocks)
   def embed(y):return sum(((y>>(3*i))&7)<<(3*j) for i,j in enumerate(blocks))
   T=range(1<<(3*l))
   S=[shape(x,l)for x in T]
   bits=[embed(x) for x in T]
   for x in M:
    if x&mask:continue
    sig=(tuple(sorted(((A>>(3*j))&7).bit_count() for j in blocks)),signature(x))
    if sig in seen:continue
    seen.add(sig)
    ids=[x|b for b in bits]
    if l==1:
     lines=[]
     for j in range(3):
      lines.append(([1-sum((t>>k)&1 for k in range(3)if j!=k)-int(t==1<<j) for t in T],0))
     lines.extend([([coeff(S[t],w) for t in T],0)for w in [[0,1,-1,-1],[0,2,-1,-3]]])
    for w,rhs in lines:
     z=put((-rhs,a),*[(v,F[y]) for v,y in zip(w,ids)])
     yield z
     yield put((-rhs,()),*[(v,B[y]) for v,y in zip(w,ids)],*[(-v,k)for k,v in z.items()])
BOUNDS=[(1,1511),(-1,467)]
def localchecks():
 # With the full triple required, enumerate all other traces.
 cnt=0
 for bits in range(128,256):
  H=[i for i in range(8) if bits>>i&1]
  if any((i|j)not in H for i in H for j in H):continue
  cnt+=1
  for j in range(3):
   assert sum(1-sum((u>>k)&1 for k in range(3)if j!=k)-int(u==1<<j)for u in H)<=0
  for v in [[0,1,-1,-1],[0,2,-1,-3]]:
   assert sum(v[u.bit_count()]for u in H)<=0
 assert cnt==90
 print('Triple fibres',cnt,flush=True)
def rankrows():
 lo=467;hi=1511
 for lines in (inequalities(3,lo,hi),rankcuts(3),flow(3),strong(3,lo),gaps(3),intervals(3),centerrows(3),predecessors(3),splitrows(3,lo)):
  for r in lines:yield {(99,)+k if k else ():v for k,v in r.items()}
def links(anchors):
 M=range(32768)
 C=Counter(shape4(x)for x in M)
 B=[base(shape4(x))for x in M]
 for a in (0,3,4,5,6):
  reps=[0] if not a else [7] if a==3 else [A for A in anchors if A.bit_count()==a]
  if a==6:reps.append(63)
  # Check the list directly, including the forced two-triple union.
  shapes=[shape4(A)for A in reps]
  assert len(set(shapes))==len(shapes)
  assert set(shapes)=={shape4(x)for x in M if x.bit_count()==a and B[x]!=None}
  sums={}
  for A in reps:
   for x in M:
    if B[x] is None:continue
    key=(x.bit_count(),(x&A).bit_count())
    if key not in sums:sums[key]=Counter()
    y=B[x] if B[A]==() else B[A] if A==x or B[x]==() else sigpair(A,x)
    sums[key][y]+=C[shape4(A)]
  for (b,h),z in sums.items():
   t=var(a,b,h,15)
   z[(99,)+t if t else ()]-=comb(15,a)*comb(a,h)*comb(15-a,b-h)
   r={k:v for k,v in z.items() if v}
   if r:
    yield r
    yield {k:-v for k,v in r.items()}
 for i in (1,2):yield {(99,3,3,i):1}
def rows(anchors):
 for a in anchors:yield from flag(a)
 yield from rankrows()
 yield from links(anchors)
def run():
 with gzip.open(root/'lean.gz','rt')as f:anchors,multipliers=json.load(f)
 assert all(type(a)==int and 0<=a<32768 and 4<=a.bit_count()<=6 and base(shape4(a))for a in anchors)
 assert all(type(i)==type(w)==int and i>=0 and w>0 for i,w in multipliers)
 localchecks()
 TYPES.clear()
 TYPES.update(map(shape4,anchors))
 print('Anchors by rank',sorted(Counter(a.bit_count() for a in anchors).items()),flush=True)
 seen=set();total=Counter();j=0
 for r in rows(anchors):
  t=tuple(sorted(r.items()))
  if not t or t in seen:continue
  i=len(seen);seen.add(t)
  if j<len(multipliers) and multipliers[j][0]==i:
   w=multipliers[j][1];j+=1
   for x,v in r.items():
    assert type(v)==int
    total[x]+=w*v
 assert j==len(multipliers)
 c=total.pop((),0)
 penalty=sum(min(v,0)for v in total.values())
 print('Rows',len(seen),'positive multipliers',j)
 print('Constant',c,'correction',penalty,'integer margin',c+penalty,flush=True)
 assert c+penalty>0
if __name__=='__main__':run()
