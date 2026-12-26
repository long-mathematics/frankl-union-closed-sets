"""Check both sides of every product identity even when test families are not deficient."""
from deficits import *
def direct(f,pairs,s,values):
 T=sizes(n,s)
 lo,hi=750,1600
 V=len(f);c=len(pairs)
 N=Counter(a.bit_count()for a in f)
 w=[V-1-2*sum((a>>i)&1 for a in f)-10*(i in pairs.values())for i in range(15)]
 W=sum(w)
 I=Counter();O=Counter()
 for a in f:
  for i,u in enumerate(w):
   (I if (a>>i)&1 else O)[a.bit_count()]+=u
 def expected():
  for x,up in [(3-c,True),(c,True),(W,False)]:
   yield x*(lo-V)
   yield x*(V-hi)
   yield -x*(W+10*c)
   yield x*(c-3)
   for a in T[1:-1]:
    yield -x*N[a]
    yield x*(N[a]-cap(a,15))
    if up:yield (x-3)*N[a]
    if a<14:
     for b in range(a+1,16):
      yield x*(N[a]*comb(n-a,b-a)-cap(a,b)*N[b]-cap(a,b-1)*(comb(n,b)-N[b]))
  for t in range(3):yield -(c-t)*(c-t-1)
  yield -W*W
  for a in T:
   yield -I[a]
   yield -O[a]
   if a>=s:
    if a<15:yield O[a]-cap(a,14)*W
    yield I[a]-comb(14,a-1)*W
    if a<=14:yield O[a]-comb(14,a)*W
   if a==14:yield 11*W-I[a]
  gap=sum(w[i]*(w[i]+10*(i in pairs.values())) for i in range(n))
  yield -gap
  yield gap-10*W-W*W
  for a in range(s,14):
   yield (14-a)*O[a]-a*O[a+1]-comb(14,a+1)*W
   yield (15-a)*I[a]-(a-1)*I[a+1]-comb(14,a)*W
 for i,(row,val) in enumerate(zip(dr(s,lo,hi),expected(),strict=True)):
  got=sum(coeff*values[x]for x,coeff in row.items())
  assert got==val,(i,got,val)
 print('Product identities checked',i+1)
