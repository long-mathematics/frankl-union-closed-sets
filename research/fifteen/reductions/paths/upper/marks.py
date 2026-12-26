from local import *
def eq(z):
 yield z
 yield plus((-1,z))
def cuts(m,end=10):
 for p in allpaths(m):
  k=p[-1]
  if k<end:continue
  def q(a,b,h):return {local(p,a,b,h):1}
  def X(a):return q(0,a,0)
  for a in range(m-1,k):
   r=k-a
   def H(e,d,p=p):return {(301,p,a,e,d):1}
   for e in range(int(a>=m)+1):
    def moment(j):return plus(*[(comb(d,j),H(e,d)) for d in range(j,r+1)])
    mass=X(a) if a>=m else {}
    d1=q(a,a+1,a) if a>=m else {}
    yield from eq(plus((1,moment(0)),(-1,mass))if e else plus((1,moment(0)),(1,mass),(-1,X(0))))
    yield from eq(plus((1,moment(1)),(-r,d1))if e else plus((1,moment(1)),(r,d1),(-r,X(a+1))))
    for j in range(2,r+1):
     t=q(a,a+j,a) if a>=m else {}
     yield plus((1,moment(j)),(-comb(r,j),t)) if e else plus((1,moment(j)),(comb(r,j),t),(-comb(r,j),X(a+j)))
    if k>end:
     for d in range(1-e,r):
      if a<end and d<end-a:continue
      yield from eq(plus((comb(k-1,a)*(r-d),H(e,d)),(comb(k-1,a)*(d+1),H(e,d+1)),*[(-r*comb(j,a),H(e,d,p+(j,)))for j in range(a+d,k)]))
   if r>=2:
    yield from eq(plus(*[(comb(d,2),H(e,d))for d in range(2,r+1)for e in range(int(a>=m)+1)],(-comb(r,2),q(a+1,a+1,a))))
    for t in range(1,a+2):
     yield plus((t*(a+2),q(a+1,a+2,a+1)),(-comb(t+1,2),X(a+2)),(-comb(a+2,2),q(a+1,a+1,a)))
