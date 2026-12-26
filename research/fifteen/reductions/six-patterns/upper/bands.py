from diags import *

def bands(m,lo,hi):
 p=(15,)
 for a in range(m,15):
  r=15-a
  for d in range(r+1):
   u=r-d;H={(301,p,a,1,d):1}
   @cache
   def Y(i,t,j):
    if j<0 or j>a or i<0 or i>u or t<0 or t>d:return {}
    if 0<i+t+j<m or i==1 and not t:return {}
    if i+t+j==0:return H
    if j==a:
     if not i:return plus((comb(d,t),H))
     if i==2 and not t:return {(306,p,a,d):comb(r,2)}
     return {(308,p,a,i,t,d):comb(r,i+t)}
    return {(320,a,d,i,t,j):comb(d,t)*comb(u,i)*comb(a,j)}
   def total(b):
    return plus(*[(1,Y(i,t,b-i-t))for i in range(min(b,u)+1)for t in range(min(b-i,d)+1)])
   if m==3:
    yield plus((1,total(3)),(-3,H))
    if a==3:
     # at most one other triple in an intersecting pattern
     yield plus(*[(2 if j else 1,Y(i,t,j)) for i in range(4)for t in range(4-i)for j in [3-i-t] if j<3],(-2,H))
     # three-bit trace, fixed exterior, stability under adjoining A
     for i in range(u+1):
      for t in range(d+1):
       for w in ([0,1,-1,-1],[0,2,-1,-3]):
        yield plus(*[(w[j],Y(i,t,j))for j in range(4)])
   yield plus((1,total(4)),(-(68 if m==3 else 67),H))
   if m==4:yield plus((-1,total(4)),(6,H))
   yield plus((12,H),(-1,total(14)))
   # global number of omissions plus charged deficits
   yield plus((165,H),(-10,total(14)),*[(2*b-15,total(b))for b in sizes(15,m)])
   # within each smaller host, all proper subrows at distance one
   # must hit distinct points unless the host is present
   for i in range(u+1):
    for t in range(d+1):
     for j in range(a+1):
      v=i+t+j
      if v<m+1:continue
      C=comb(u,i)*comb(d,t)*comb(a,j)
      X=Y(i,t,j)
      if j<a:
       yield plus((u-i+1,Y(i-1,t,j)),(d-t+1,Y(i,t-1,j)),(a-j+1,Y(i,t,j-1)),(-C,H),(1-v,X))
      else:
       # absent host containing A has to omit a U position
       yield plus((d-t+1,Y(i,t-1,j)),(-t,X))
       yield plus((a-j+1,Y(i,t,j-1)),(-j,X))
      if j==a and t==d:continue
      for b in range(m,min(6,v-2)+1):
       if b>=5 and (v>9 or b==6):continue
       small=cap(b,v-1)
       R=[(-C*small,H),(small-cap(b,v),X)]
       for h in range(max(0,b-j-t),min(b,i)+1):
        for e in range(max(0,b-h-j),min(t,b-h)+1):
         l=b-h-e
         R.append((comb(u-h,i-h)*comb(d-e,t-e)*comb(a-l,j-l),Y(h,e,l)))
       yield plus(*R)
def Yentry(m,a,d,i,t,j):
 r=15-a;u=r-d
 if min(i,t,j)<0 or i>u or t>d or j>a:return {}
 H={(301,(15,),a,1,d):1}
 if 0<i+t+j<m or i==1 and not t:return {}
 if i+t+j==0:return H
 if j==a:
  if not i:return plus((comb(d,t),H))
  if i==2 and not t:return {(306,(15,),a,d):comb(r,2)}
  return {(308,(15,),a,i,t,d):comb(r,i+t)}
 return {(320,a,d,i,t,j):comb(d,t)*comb(u,i)*comb(a,j)}
