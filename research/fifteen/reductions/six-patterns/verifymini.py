"""Integer replay for one intersecting pair and no further triple."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import validate,here,Counter,M
from unite import United
import gzip,json,sys
from math import comb
from fractions import Fraction
def replay(name):
 with gzip.open(here/(name[0]+'mini.gz'),'rt')as stream:
  label,num,lo,hi,r,A,u,sign,lam=json.load(stream)
 assert (label,num,lo,hi,r,sign)==(name,0,{'D2':551,'P2':467}[name],{'D2':1001,'P2':801}[name],4,-1)
 assert type(u)==int and u>0
 s=United(name,0,lo,hi)
 s.rmax=r
 assert all(type(x)==int and x in M and s.B[x] for x in A)
 validate(s)
 assert all(type(i)==type(v)==int and i>=0 and v>0 for i,v in lam)
 seen=set();C=Counter();j=0
 for z in s.rows(A):
  if not z:continue
  t=tuple(sorted(z.items()))
  if t in seen:continue
  i=len(seen);seen.add(t)
  if j==len(lam) or i!=lam[j][0]:continue
  w=lam[j][1];j+=1
  for k,v in z.items():
   assert type(v)==int
   C[k]+=w*v
 assert j==len(lam)
 for a in range(3,15):C[(99,a)]+=comb(15,a)*u
 C[()]+=2*u
 bound=Fraction(C.pop((),0)+sum(min(0,v)for v in C.values()),u)
 print(name,len(A),'anchors,',len(lam),'of',len(seen),'rows')
 print('Minimum size at least',bound,'least possible odd size',1-2*((1-bound)//2),flush=True)
 assert bound>{'D2':879,'P2':681}[name]
if __name__=='__main__':
 if not __debug__:raise RuntimeError("Enable assertions")
 replay(sys.argv[1])
