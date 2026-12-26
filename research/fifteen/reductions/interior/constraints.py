from local import *
def inequalities(m,lo,hi):
 rows=list(model(15,m,lo))+list(more(m,lo,hi))+list(locrows(m,[]))+list(order_rows(m))
 rows.append({():12,(14,):-15})
 for j in sizes(11,m):rows.append({local((15,j),0,0,0):1})
 for a in sizes(n,m):
  z=Counter({var(a,0,0,n):12})
  for h in intersects(a,14,n):
   z[var(a,14,h,n)]-=comb(a,h)*comb(n-a,14-h)
  rows.append(z)
 for j in (12,13,14):
  for a in sizes(j,m):
   z=Counter({local((15,j),0,a,0):(lo+1)//2})
   for b in sizes(j,m):
    for h in intersects(a,b,j):
     z[local((15,j),a,b,h)]-=comb(a,h)*comb(j-a,b-h)
   rows.append(z)
 if m==3:
  for a in sizes(n,m):
   z=Counter({var(a,0,0,n):-7})
   for h in intersects(a,3,n):z[var(a,3,h,n)]+=comb(a,h)*comb(n-a,3-h)
   rows.append(z)
 return rows
