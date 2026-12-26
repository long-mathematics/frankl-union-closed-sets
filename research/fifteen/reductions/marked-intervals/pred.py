from centers import *
def predecessors(m):
 # joint predecessor moments after a deletion
 for p in allpaths(m):
  k=p[-1]
  if k<=12:continue
  for a in range(m+1,k):
   r=k-a
   def M(path,d,e):
    if e==2:return {(303,path,a,d):a*(a-1)}
    return plus(*[(a,{(302,path,a-1,i,d):1})for i in range(1,d+2)])
   for d in range(max(0,12-a),r):
    for e in (1,2):
     yield from eq(plus((comb(k-1,a)*(r-d),M(p,d,e)),(comb(k-1,a)*(d+1),M(p,d+1,e)),*[(-r*comb(j,a),M(p+(j,),d,e))for j in range(a+d,k)]))
 p=(15,)
 z=Counter({():15})
 for a in sizes(n,m):
  N=comb(n,a)
  z[var(0,a,0,n)]+=N*(2*a-n)
  if a==0:continue
  r=n-a
  u=cap(a-1,a) if a>m else 0
  def P(d,t):return {(310,a,d,t):1}
  def L(d,t):return {(311,a,d,t):3}if d<=r else {}
  def U(d,t):return {(312,a,d,t):3}if 0<d<=r else {}
  def A(d,t):return {(313,a,d,t):3}
  def R(d,t):return {(314,a,d,t):3}
  def S(d,t):return {(315,a,d,t):3}
  def M(path,d,e):
   if e==0:return {(301,path,a,1,d):1}if a<path[-1] else {local(path,0,0,0):1}
   if e==2:return {(303,path,a,d):a*(a-1)}
   return plus(*[(a,{(302,path,a-1,i,d):1})for i in range(1,d+2)])
  # matched center present count conditioned on rank
  inc=plus((a,{var(0,a,0,15):1}),(-a,{var(a,14,a-1,15):1}))
  yield from eq(plus((-1,inc),*[(1,A(d,t)) for d in range(r+1)for t in range(u+1)]))
  for d in range(r+1):
   for e in range(3 if a>m else 1):
    y=[(perm(t,e),P(d,t))for t in range(e,u+1)]
    yield from eq(plus(*y,(-1,M(p,d,e))))
    if a+d<=13:
     w=[]
     for t in range(e,u+1):
      q=N*perm(t,e)
      w.extend([(q,L(d,t)),(-q,U(d,t)),(q,U(d+1,t))])
     yield from eq(plus(*w,*[(-15*comb(j,a),M((15,j),d,e))for j in (12,13)if j>=a+d]))
   if d>0:yield from eq(plus((-3,{(309,a,d):1}),*[(1,U(d,t))for t in range(u+1)]))
   for t in range(u+1):
    h=P(d,t);l=L(d,t);v=U(d,t);b=A(d,t);s=S(d,t);y=R(d,t)
    yield plus((1,b),(1,l),(-3,h))
    yield plus((1,v),(-1,l))
    yield plus((1,l),(-(r//2),h))
    yield plus((2,l),(-1,v),(d-r,h))
    yield plus((1,l),(-1,v),(-((r-d)//2),h))
    yield plus((1,s),(1,y),(-1,b))
    yield plus((1,s),(1,v),(-d,h))
    yield plus((1,y),(-t,h))
    yield plus((2,b),(-1,s),(-a,h))
    yield plus((2,b),(-2,s),(-1,y),(t-a,h))
    yield plus((1,b),(-1,s),(-1,y),(-((a-t)//2),h))
    for idx,val in s.items():z[idx]+=2*N*val
  for d in range(r+1):
   if a>m:
    yield plus(*[(1,R(d,t))for t in range(u+1)],*[(-a,{(302,p,a-1,i,d):1})for i in range(1,d+2)])
  if a>m:
   yield from eq(plus(*[(N,R(d,t))for d in range(r+1)for t in range(u+1)], *[(-comb(n,a-1),{(315,a-1,d,t):3})for d in range(r+2)for t in range((cap(a-2,a-1)if a-1>m else 0)+1)]))
  else:
   yield plus(*[(1,R(d,t))for d in range(r+1)for t in range(u+1)])
 yield z
def splitrows(m,lo):
 # Every split on a rank-a row forces many rows split at the same pair.
 total=Counter()
 for a in range(m,n):
  ub=cap(a-1,a) if a>m else 0
  for t in range(ub+1):
   for d in range(n-a+1):
    h={(310,a,d,t):1};k={(313,a,d,t):3};s={(315,a,d,t):3}
    if a<=5:yield plus((1,k),(-1,s),(3-a,h))
    total[315,a,d,t]+=3*comb(n,a)
 for a in range(m,9):
  ub=cap(a-1,a)if a>m else 0
  z=Counter({(315,a,d,t):3*comb(n,a)for t in range(ub+1)for d in range(n-a+1)})
  yield plus((((lo+1)+(1<<a)-1)//(1<<a),z),(-cap(a,n-1),total))
