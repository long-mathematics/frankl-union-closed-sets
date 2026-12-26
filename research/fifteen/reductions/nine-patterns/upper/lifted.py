from deficits import *
from collections import defaultdict
def partners(m,lo,hi):
 p=(15,)
 for a in range(m,15):
  r=15-a
  bins=defaultdict(Counter)
  links=defaultdict(Counter)
  for d in range(r+1):
   u=r-d
   h=(301,p,a,1,d)
   def V(i,t):
    if not i:return {h:comb(d,t)}
    if i==1 and not t:return {}
    if i==2 and not t:return {(306,p,a,d):comb(r,2)}
    return {(308,p,a,i,t,d):comb(r,i+t)}
   def Y(i,t,j):
    if i+t+j and i+t+j<m or i==1 and t==0:return {}
    if j==a:return V(i,t)
    if not i+t+j:return {h:1}
    return {(320,a,d,i,t,j):comb(d,t)*comb(u,i)*comb(a,j)}
   F=[Counter({h:v})for v in (a,d,u)]
   mass=Counter()
   capbin=defaultdict(Counter)
   for i in range(u+1):
    for t in range(d+1):
     if i==1 and not t:continue
     v=V(i,t)
     for j in range(a+1):
      b=i+j+t
      y=Y(i,t,j)
      if not y:continue
      bins[b,j].update(y)
      mass.update(y)
      for k,w in y.items():
       for x,l,c in zip(F,(j,t,i),(a,d,u)):x[k]+=(2*l-c)*w
       capbin[b,i][k]+=w
      if j<a and b:
       yield plus((1,y),(-comb(a,j),v))
       if j:yield plus((a-j,y),(-j,Y(i,t,j+1)),(-comb(a,j+1),v))
      if j==a-1:links[i+t].update(y)
   for z in F:yield z
   yield plus((lo,{h:1}),(-1,mass))
   yield plus((-hi,{h:1}),(1,mass))
   for b in range(m,8):
    yield plus((1,capbin[b,0]),(-cap(b,a+d),{h:1}))if b<=a+d else {}
    yield plus(*[(1,capbin[b,i])for i in range(u+1)],(-cap(b,15),{h:1}))
  for (b,j),z in bins.items():
   z[var(a,b,j,15)]-=comb(a,j)*comb(r,b-j)
   yield from eq(z)
  for j in range(1,r+1):
   if a+j-1>=m:
    # every B that misses exactly one point of A has a marked extension to B union A.
    yield plus((comb(15,a),links[j]),(-comb(15,a+j-1)*(16-a-j)*comb(a+j-1,a-1),{var(a+j-1,a+j,a+j-1,15):1}))
