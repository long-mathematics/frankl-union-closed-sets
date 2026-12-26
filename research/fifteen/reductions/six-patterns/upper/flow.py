from marks import *
def flow(m,end=12):
 for p in allpaths(m):
  k=p[-1]
  if k<end:continue
  def X(a):return {local(p,a,0,0):1}
  def q(a,b,h):return {local(p,a,b,h):1}
  def H(a,d):return {(301,p,a,1,d):1} if a<k else X(k)
  # Joint masses of d_A and d_(A+i) for uniformly marked outgoing edge positions
  def E(a,d,c):return {(302,p,a,d,c):1}
  for a in range(m,k):
   r=k-a
   for d in range(1,r+1):
    yield from eq(plus((d,H(a,d)),*[(-r,E(a,d,c))for c in range(d-1,r)]))
   for j in range(2,r+1):
    # beyond cube count: at least r E (d choose j-1) (c+1-d)/d
    yield plus((-(j-1)*comb(r,j),q(a,a+j,a)),*[(comb(d,j)*(j-1),H(a,d))for d in range(j,r+1)],*[(r*comb(d-1,j-2)*(c+1-d),E(a,d,c))for d in range(j-1,r)for c in range(d,r)])
   b=a+1
   # conditional first and second moments of predecessor count at B
   ub=cap(a,b)
   for c in range(r):
    t=plus(*[(b,E(a,d,c))for d in range(1,c+2)])
    yield plus((1,t),(-ub,H(b,c)))
    def V():return {(303,p,b,c):1}
    yield plus((b*(b-1),V()),(1-ub,t))
    for i in range(1,ub):
     yield plus((2*i,t),(-i*(i+1),H(b,c)),(-b*(b-1),V()))
   yield from eq(plus((-1,q(a,a,a-1)),*[(1,{(303,p,b,c):1})for c in range(r)]))
