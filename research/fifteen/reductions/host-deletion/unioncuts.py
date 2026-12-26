from hostcuts import *
from probe import intersects
def unioncuts(maxj=4):
 for a in range(3,14):
  for b in range(3,14):
   for h in intersects(a,b,15):
    r=a+b-h
    if r>=14 or b==h:continue
    s=b-h
    for j in range(1,min(maxj+1,15-r)):
     pop=comb(a,h)*comb(15-a,s)*comb(15-r,j)
     terms=[(-comb(15-r-d+t,j),Yentry(3,a,d,s-t,t,h)) for t in range(s+1) for d in range(t,16-r+t-j)]
     row=integer(plus((pop,Z(r,j,a,b,h)),*terms))
     yield (a,b,h,r,j),row
def direct():
 for r in range(5,15):
  for a in range(3,r):
   s=r-a
   # joint count of A in C, and exactly t additions that lie inside C
   def group(t,l=0):
    return plus(*[(comb(15,a),Yentry(3,a,t+f,s-t,t,a))for f in range(l,16-r)])
   # total number of marks on A within C, counted from C via local pairs.
   chain=plus((comb(15,r)*comb(r,a)*s,Z(r,0,a,a+1,a)),*[(-t,group(t))for t in range(1,s+1)])
   yield integer(chain)
   yield integer(plus((-1,chain)))
   for l in range(1,16-r):
    yield integer(plus(*[(1,group(t,l))for t in range(s+1)],*[(-comb(15,r),Yentry(3,r,d,0,0,a))for d in range(l,16-r)]))
   if r>=10:
    from probe import paths,weight,perm
    for t in range(s+1):
     key=plus(*[(comb(r,a)*weight(r,p),{(301,p,a,1,t):1})for p in paths(r)],(-perm(15-r,15-r),group(t)))
     yield integer(key)
     yield integer(plus((-1,key)))
