from bridge import *
def axes(m):
 p=(15,)
 for a in range(m,15):
  r=15-a
  for d in range(r+1):
   u=r-d;H={(301,p,a,1,d):1}
   def V(i,t):
    if not i:return plus((comb(d,t),H))
    if i==1 and not t:return {}
    if i==2 and not t:return {(306,p,a,d):comb(r,2)}
    return {(308,p,a,i,t,d):comb(r,i+t)}
   def Y(i,t,j):
    if i+t+j and i+t+j<m or i==1 and t==0:return {}
    if j==a:return V(i,t)
    if not i+t+j:return H
    return {(320,a,d,i,t,j):comb(d,t)*comb(u,i)*comb(a,j)}
   # Upper hosts on U with T fixed
   for t in range(d+1):
    for i in range(1,u):
     if t==0 and i==1:continue
     yield plus((u-i,V(i,t)),(-i,V(i+1,t)),(-comb(d,t)*comb(u,i+1),H))
   # Wedges of diagonals
   if u>=3:
    for k in range(1,u):
     yield plus((2*k,V(2,0)),(-u*comb(k+1,2),H),(-3,V(3,0)))
   # Each one-point extension forces more cubes
   if d:
    for i in range(2,u+1):
     yield plus((-1,V(i,1)),*[(r*comb(c+1-d,i),{(302,p,a,d,c):1})for c in range(d+i-1,r)])
   # Host caps and residual capacities for Y rows after projecting off A and T
   for x in range(u+1):
    n=a+d+x
    for b in range(m,min(n,8)+1):
     z=Counter()
     for i in range(x+1):
      for t in range(max(0,b-i-a),min(d,b-i)+1):
       z.update(plus((comb(u-i,x-i),Y(i,t,b-i-t))))
     if n>b:
      v=cap(b,n-1);w=cap(b,n)
      yield plus((1,z),(-v*comb(u,x),H),(v-w,V(x,d)))
   for b in range(m,min(8,a)+1):
    for t in range(d+1):
     # host in A U T, full A, fixed subset of T
     if a+t==b:continue
     z=Counter()
     for j in range(max(b-a,0),min(b,t)+1):
      z.update(plus((comb(d-j,t-j),Y(0,j,b-j))))
     yield plus((1,z),(-comb(d,t)*cap(b,a+t),H))
