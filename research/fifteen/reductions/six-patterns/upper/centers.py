from intervals import *
def centerrows(m):
 p=(15,)
 # U(a,d): expected number of addable centers for rank a at d, divided by three
 def U(a,d):return {(309,a,d):3}if 1<=d<=15-a else {}
 def H(a,d):return {(301,p,a,1,d):1}
 def child(j,a,d):
  if a>j or d>j-a:return {}
  if a==j:return {local((15,j),0,0,0):1}
  return {(301,(15,j),a,1,d):1}
 def L(a,d):
  # counts rather than per-subset averages
  return plus(*[(15*comb(j,a),child(j,a,d))for j in (12,13)],(comb(15,a),U(a,d)),(-comb(15,a),U(a,d+1)))
 def E(a,d,c):return {(302,p,a,d,c):1}
 tot=Counter({():15})
 dif=Counter({():9,(14,):-8})
 for a in sizes(n,m):
  tot[var(0,a,0,n)]+=comb(15,a)*(2*a-15)
  if a<m or a==n:continue
  r=n-a
  N=comb(15,a)
  for d in range(r+1):
   h=H(a,d)
   u=U(a,d)
   l=L(a,d)
   yield plus((1,l),(-N*min(3,r//2),h))
   yield plus((N,u),(-1,l))
   yield plus((2,l),(-N,u),(-N*(r-d),h))
   yield plus((1,l),(-N,u),(-N*((r-d)//2),h))
   if d:
    yield plus((1,u),*[(-r,E(a,d,c))for c in range(d,r)])
    yield plus((1,u),(-min(3,d,r-d),h))
    for k,v in u.items():tot[k]+=2*N*v
  # rank populations gated by number of centers present
  z=plus(*[(1,L(a,d)) for d in range(r+1)])
  yield from eq(plus((1,z),(-N*r,{(a,):1}),(N*r,{var(a,14,a,n):1})))
 yield tot
