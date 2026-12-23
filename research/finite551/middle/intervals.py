from gaps import *
def intervals(m,end=12):
 for p in allpaths(m):
  k=p[-1]
  if k<end:continue
  for a in range(m,k-1):
   r=k-a
   def H(d):return {(301,p,a,1,d):1}
   def G(d):return {(306,p,a,d):1}
   def E(d,c):return {(302,p,a,d,c):1}
   # For uniform A and disjoint j-set, joint prob present pair of marks d with t inside
   def V(i,t,d,p=p):
    if i==0:return {(301,p,a,1,d):1}
    if i==2 and t==0:return {(306,p,a,d):1}
    return {(308,p,a,i,t,d):1}
   for j in range(2,r+1):
    z=[(-comb(r,j),{local(p,a,a+j,a):1})]
    for d in range(r+1):
     z.append((comb(d,j),H(d)))
     for i in range(max(1,j-d),min(r-d,j)+1):
      t=j-i
      w=V(i,t,d)
      z.append((comb(r,j),w))
      if i==2 and not t:continue
      yield plus((comb(r,j),w),(-comb(d,t)*comb(r-d,i),H(d)))
      if i==t==1:
       yield from eq(plus((comb(r,j),w),*[(-r*(c+1-d),E(d,c))for c in range(d,r)]))
      elif t:
       yield plus(((d-t+1)*comb(r,j-1),V(i,t-1,d)),(-t*comb(r,j),w))
    yield from eq(plus(*z))
    if k>end and j<r:
     for i in range(1,j+1):
      t=j-i
      for d in range(t,r-i):
       if a+i+d<end:continue
       yield from eq(plus((comb(k-1,a+j)*(r-i-d),V(i,t,d)),(comb(k-1,a+j)*(d+1-t),V(i,t,d+1)),*[(-(r-j)*comb(b,a+j),V(i,t,d,p+(b,)))for b in range(a+i+d,k)]))
