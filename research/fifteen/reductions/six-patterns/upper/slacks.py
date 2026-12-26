from integer import *
from itertools import combinations
def crossed(lo,hi):
 T=range(3,15)
 M={a:1 for a in T}
 def slacks():
  for a,b in [(3,3),(4,68),(14,15)]:yield {0:b,a:-1}
  yield {14:1,0:-12}
  if lo>1379:yield {3:1,0:-1}
  yield {0:hi-2,**{a:-1 for a in T}}
  yield {0:2-lo,**M}
  yield {0:-165,**{a:15-2*a+10*(a==14) for a in T}}
  # cap over all b-hosts, separating present from absent hosts
  for a in range(3,10):
   for b in range(a+1,15):
    c=cap(a,b-1)
    yield {0:c*comb(15,b),a:-comb(15-a,b-a),b:cap(a,b)-c}
  # sum of upper shadows divided by number of possible predecessors
  for a in range(3,14):
   yield {a:-(15-a),a+1:a,0:comb(15,a+1)}
  for a in T:yield {a:1}
 @cache
 def prod(a,b):
  return plus(*[(comb(15,a)*comb(a,h)*comb(15-a,b-h),{var(a,b,h,15):1})for h in intersects(a,b,15)])
 for L,R in combinations(slacks(),2):
  yield plus(*[(-x*y,prod(a,b))for a,x in L.items()for b,y in R.items()])
