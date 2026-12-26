from bridge import *
from fractions import Fraction as Q
def audit(f,m,values):
 U=(1<<15)-1
 lo=hi=len(f)
 R=Counter()
 def weight(mask):
  return sum(1+2*sum(1 for B in f if B>>i&1)-lo for i in range(15) if mask>>i&1)
 for A in f:
  if not A:continue
  a=A.bit_count()
  M=sum(1<<i for i in range(15)if A|1<<i in f and not A>>i&1)
  d=M.bit_count()
  t=sum(A^1<<i in f for i in range(15)if A>>i&1)
  for k,P in enumerate([A,M,U^A^M]):R[a,d,k]+=Q(weight(P),comb(n,a))
  for k,P in enumerate([A,U^A]):R[0,a,t,k]+=Q(weight(P),comb(n,a))
  for B in f:
   j=(A&B).bit_count();i=(B&~(A|M)).bit_count();q=(B&M).bit_count()
   b=B.bit_count()
   if a<15 and b and j<a:
    values[320,a,d,i,q,j]+=Q(1,comb(15,a)*comb(a,j)*comb(d,q)*comb(15-a-d,i))
   if a>m and b not in (0,15) and not A==B:
    values[321,a,b,j,t]+=Q(1,comb(15,a)*comb(a,j)*comb(15-a,b-j))
  if a==14:
   # root interval table has no rank-14 rows
   assert d==1
 def test(z,v=0):
  got=sum(w*values[k] for k,w in z.items())
  assert got<=v,(got,v,z)
 it=iter(partners(m,lo,hi))
 for a in range(m,15):
  r=15-a
  for d in range(r+1):
   u=r-d
   for i in range(u+1):
    for q in range(d+1):
     if i==1 and not q:continue
     for j in range(a):
      if i+q+j>=m:
       test(next(it))
       if j:test(next(it))
   for k in range(3):test(next(it),R[a,d,k])
   for _ in range(2+2*(8-m)):test(next(it))
  count=sum(1 for b in sizes(15,m)for j in intersects(a,b,15))
  for _ in range(count*2+r):test(next(it))
 assert not list(it)
 it=iter(bridge(m,lo,hi))
 for a in range(m+1,16):
  for b in sizes(15,m):
   for h in intersects(a,b,15):
    for _ in range(9):test(next(it))
  for t in range(cap(a-1,a)+1):
   test(next(it));test(next(it))
   for k in range(2):test(next(it),R[0,a,t,k])
 assert not list(it)
 print("Partner and edge tests passed")

def audit_orbit(f,m,values):
 from orbit import orbits
 from itertools import combinations
 # Avoid constructing the paired counts. Evaluate two independent
 # integer directions, both by direct enumeration and by the matrix.
 for a,(T,G,_) in enumerate(orbits(m),m):
  assert all(G[i][j]==G[j][i] for i in range(len(T))for j in range(i))
  weights=[{v:((x+7)**k+5*x*x+11*x)%97-48 for x,v in enumerate(T)} for k in [3,5]]
  expected=[]
  for w in weights:
   expected.append(sum(w[T[i]]*w[T[j]]*sum(z*values[v] for v,z in e.items())for i,line in enumerate(G)for j,e in enumerate(line)))
  observed=[0,0]
  for S in combinations(range(15),a):
   A=sum(1<<x for x in S)
   counts=Counter((B.bit_count(),(B&A).bit_count())for B in f if B!=U_ALL)
   if A in f:counts[sum((A|1<<x)in f for x in range(15) if x not in S)]+=1
   for j,w in enumerate(weights):
    observed[j]+=sum(w[k]*v for k,v in counts.items())**2
  assert all(x*comb(15,a)==y for x,y in zip(expected,observed,strict=True))
 print("Uniform anchor squares checked",2*(14-m))

U_ALL=(1<<15)-1
