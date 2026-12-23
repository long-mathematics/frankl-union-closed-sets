from bands import *

def swaps(m):
 p=(15,)
 for a in range(m,15):
  r=15-a
  upper=cap(a,a+1)
  def E(d,c):return {(302,p,a,d,c):1}
  def F(d,c,t):return {(325,a,d,c,t):1}
  # for a uniform prospective edge, keep source d, target c and t
  for c in range(r):
   for t in range(1,upper+1):
    yield from eq(plus(*[(a+1,F(d,c,t)) for d in range(1,c+2)],(-t,{(310,a+1,c,t):1})))
   for d in range(1,c+2):
    yield from eq(plus(*[(1,F(d,c,t))for t in range(1,upper+1)],(-1,E(d,c))))
  def G(e,d):
   if a==m:return {}
   return {(302,p,a-1,e,d):1}
  def W(e,d):return {(326,a,e,d):1}
  # for a missing lower endpoint keep both upper degrees
  for e in range(1,r+2):
   yield from eq(plus(*[(r+1,W(e,d))for d in range(e-1,r+1)],(-e,{(301,p,a-1,0,e):1})))
  for d in range(r+1):
   H={(301,p,a,1,d):1}
   inc=[(1,G(e,d)) for e in range(1,d+2)]+[(1,W(e,d)) for e in range(1,d+2)]
   yield from eq(plus(*inc,(-1,H)))
   for j in range(1,d+1):
    y=Yentry(m,a,d,0,j,a-1)
    # each present or absent precursor with e additions forces C(e-1,j) lifts
    b=plus(*[(a*comb(e-1,j),Q(e,d))for e in range(j+1,d+2)for Q in (G,W)],(-1,y))
    yield b
    if j==1:
     yield plus((-1,b))
     yield from eq(plus(*[(r*(t-1),F(d,c,t))for c in range(d-1,r) for t in range(1,upper+1)],(-1,y)))
   # A+B exterior j-subset of T supplies lower endpoints counted at A+B
   # t counts all immediate predecessors, j are automatic
   for j in range(2,d+1):
    yield plus((1,Yentry(m,a,d,0,j,a-1)),((j-cap(a+j-1,a+j))*comb(d,j),H))
  # For each x in T, at most the number of present predecessors of A
  # and at most t-1 indices i can have A-i and A-i+x both present.
  for d in range(1,r+1):
   j=cap(a-1,a) if a>m else 0
   if 1<=j<=d and j<upper:
    yield plus(*[(a*(e-1),G(e,d)) for e in range(2,d+2)],*[(-r*min(j,t-1),F(d,c,t))for c in range(d-1,r) for t in range(1,upper+1)])
