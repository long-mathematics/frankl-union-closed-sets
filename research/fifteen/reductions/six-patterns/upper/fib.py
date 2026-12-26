from enrich import *
import json
from pathlib import Path
from math import lcm
@cache
def planes(a):
 # For each face of fixed size k and fixed number b of extra included
 # points, average the k-point inequalities. Scale by the full fibre flag.
 fac=json.loads((Path(__file__).resolve().parent/'facets.json').read_text())
 rows=set()
 for k in range(3,min(a,5)+1):
  for b in range(a-k+1):
   g=lcm(*[comb(a,j+b)for j in range(k+1)])
   for R in fac[str(k)]:
    v=[0]*(a+1)
    for j,r in enumerate(R[:-1]):v[j+b]=r*comb(k,j)*g//comb(a,j+b)
    v[a]+=g*R[-1]
    if any(x>0 for x in v):
     d=reduce(gcd,v)
     rows.add(tuple(x//d for x in v))
 # With l single additions above a fixed present or absent b-set,
 # at least choose(l,2) pairs occur; each occupied exterior has all a.
 for b in range(a-2):
  for t in range(1,a-b):
   v=[0]*(a+1)
   v[b+1]=t*(b+1)
   v[b+2]=-comb(b+2,2)
   v[a]-=comb(t+1,2)*comb(a,b)
   d=reduce(gcd,v)
   rows.add(tuple(x//d for x in v))
 return sorted(rows)
def fibers(m,chosen=None):
 for a in range(m,15):
  for d in range(16-a):
   for i in range(16-a-d):
    for t in range(d+1):
     if i==1 and t==0:continue
     V=[Yentry(m,a,d,i,t,j) for j in range(a+1)]
     for k in (range(len(planes(a))) if chosen is None else chosen.get((a,d,i,t),[])):
      assert type(k)==int and 0<=k<len(planes(a))
      w=planes(a)[k]
      yield (a,d,i,t,k),plus(*[(b,y)for b,y in zip(w,V)if b])
def chosen(name="chosen.json"):
 c={}
 for a,d,i,t,k in json.loads((Path(__file__).resolve().parent/name).read_text()):
  assert all(type(v)==int for v in (a,d,i,t,k)) and 3<=a<=14 and 0<=d<=15-a and 0<=i<=15-a-d and 0<=t<=d
  c.setdefault((a,d,i,t),[]).append(k)
 return c
