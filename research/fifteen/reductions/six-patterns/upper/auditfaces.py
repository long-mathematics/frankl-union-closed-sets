"""Check the rank inequalities used in faces of dimension three to five."""
import json
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
def data(k):
 masks=set()
 counts=[0]*(k+1);ans=set();seen=0
 def go(i):
  nonlocal seen
  if i<0:ans.add(tuple(counts));seen+=1;return
  go(i-1)
  if all((i|j)==i or (i|j) in masks for j in masks):
   masks.add(i)
   counts[i.bit_count()]+=1;go(i-1);counts[i.bit_count()]-=1
   masks.remove(i)
 go(2**k-1)
 return seen,ans
fac=json.loads((Path(__file__).resolve().parent/'facets.json').read_text())
for k in range(3,6):
 count,profiles=data(k)
 print('dimension',k,count,'families',len(profiles),'profiles',len(fac[str(k)]),'inequalities',flush=True)
 assert (count,len(profiles))=={3:(122,34),4:(4960,176),5:(2771104,1538)}[k]
 for row in fac[str(k)]:
  assert len(row)==k+2 and all(type(v)==int for v in row)
  assert all(sum(v*w for v,w in zip(row,(*p,1)))<=0 for p in profiles)
