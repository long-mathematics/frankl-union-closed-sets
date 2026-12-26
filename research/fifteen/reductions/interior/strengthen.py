from flow import *
def strong(m,lo):
 for j in (12,13,14):
  for a in sizes(j,m):
   z=Counter({local((15,j),0,a,0):(lo+2)//2})
   for b in sizes(j,m):
    for h in intersects(a,b,j):
     z[local((15,j),a,b,h)]-=comb(a,h)*comb(j-a,b-h)
   yield z
 for p in allpaths(m):
  k=p[-1]
  if k<=m:continue
  def X(a):return {local(p,a,0,0):1}
  def q(a,b,h):return {local(p,a,b,h):1}
  if m==3:
   for a in range(m,k):
    for rev in (0,1):
     z=Counter()
     for h in intersects(a,3,k):z[local(p,a,3,h)]+=max(0,(3-h if rev else h)-1)*comb(a,h)*comb(k-a,3-h)
     yield plus((1,z), (-(k-a if rev else a),X(a)))
  if k<10:continue
  for a in range(m,k):
   r=k-a
   def H(d):return {(301,p,a,1,d):1}
   for i in range(m,min(6,a)+1):
    # contributions from all rows within A and with one point outside
    w=comb(a,i-1)*r
    yield plus((comb(a,i),q(a,i,i)),(w,q(a,i,i-1)),*[(-cap(i,a+d),H(d))for d in range(r+1)])
    if a==i:
     # j distinct extensions support at most cap(i,i+j)-1 neighbors
     for j in range(2,min(r,5)+1):
      t=(cap(i,i+j)-1)//j
      yield plus((w,q(a,i,i-1)),*[(-min(cap(i,i+d)-1,cap(i,i+j)-1+(d-j)*t) if d>=j else 1-cap(i,i+d),H(d))for d in range(r+1)])
