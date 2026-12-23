from fib import *
def integral(m,lo,hi):
 def N(a):return {var(0,a,0,15):comb(15,a)}
 def P(a,b):return plus(*[(comb(15,a)*comb(a,h)*comb(15-a,b-h),{var(a,b,h,15):1})for h in intersects(a,b,15)])
 # An integer linear combination of populations lies outside (j,j+1)
 def rounding(weights,lb,ub):
  base=plus(*[(w,N(a))for w,a in weights])
  sq=plus(*[(w*v,P(a,b))for w,a in weights for v,b in weights])
  for j in range(lb,ub):yield plus((2*j+1,base),(-1,sq),(-j*(j+1),{():1}))
 for a,lb,ub in [(3,0,3),(4,35,68),(5,150,195),(6,240,300),(7,250,305),(8,190,255),(9,130,175),(10,85,145),(11,50,90),(12,25,49),(13,8,25),(14,12,15)]:
  yield from rounding([(1,a)],lb,ub)
 yield from rounding([(1,3),(-1,14)],-15,-8)
 # For every actual rank, gates on one host enforce the population ceilings.
 for a in sizes(15,m):
  for b,L,U in [(14,12,15),(3,0,3),(4,0,68)]:
   yield plus((1,P(a,b)),(-U,N(a)))
   if L:yield plus((-1,P(a,b)),(L,N(a)))
 # no more than one pair of intersecting triples (also follows from §1)
 yield plus((1,P(3,3)),(-3,N(3)),*[(455*comb(3,h)*comb(12,3-h),{(3,3,h):1})for h in (1,2)])
