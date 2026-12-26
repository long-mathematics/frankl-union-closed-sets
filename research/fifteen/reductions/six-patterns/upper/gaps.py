from strengthen import *
def gaps(m,end=10,edge=12):
 for p in allpaths(m):
  k=p[-1]
  if k<m+2:continue
  def X(p,a):return {local(p,0,a,0):1}
  def pair(p,a,b):return {local(p,a,b,a):1}
  for a in range(m,k-1):
   r=k-a
   def U(p):return {(305,p,a):1}
   if r==2:yield U(p)
   else:
    z=[(-comb(k-1,a+2),U(p))]
    for j in range(a,k):
     y=p+(j,)
     b=k-1-j
     if j>=a+2:z.append((comb(j,a+2),U(y)))
     if j>a+1:z.extend([(b*comb(j,a+1)*(a+1),X(y,a)),(-b*comb(j,a+1)*(a+1),pair(y,a,a+1))])
     if b>=2:z.append((comb(b,2)*comb(j,a),X(y,a)))
    yield from eq(plus(*z))
   if k<end:continue
   def H(d):return {(301,p,a,1,d):1}
   def G(d):return {(306,p,a,d):1}
   for d in range(r-1):
    yield plus((comb(r,2),G(d)),(-comb(r-d,2),H(d)))
   yield from eq(plus((comb(r,2),U(p)),*[(-comb(a+2,2)*comb(r-d,2),H(d))for d in range(r-1)],*[(comb(a+2,2)*comb(r,2),G(d))for d in range(r-1)]))
   for j in range(2,r+1):
    w=[(-(j-1)*comb(r,j),pair(p,a,a+j))]
    w.extend(((j-1)*comb(d,j),H(d))for d in range(j,r+1))
    w.extend(((j-1)*comb(r,2)*comb(d,j-2),G(d))for d in range(j-2,r-1))
    if k>=edge:
     w.extend((r*comb(d-1,j-2)*(c+1-d),{(302,p,a,d,c):1})for d in range(j-1,r)for c in range(d,r))
    if j==2 and k>=edge:yield from eq(plus(*w))
    else:yield plus(*w)
