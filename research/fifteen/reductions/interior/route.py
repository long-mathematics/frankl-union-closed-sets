"""Follow any member B across the edge A -> C, from |A|=a-1 to |C|=a."""
from integer import *
def edge(m,a,b,h,l,p,which):
 r=15-a;j=b-h
 assert m<a<15 and b in sizes(15,m) and h in intersects(a,b,15)
 assert 0<=l<=j and 0<=p<=r-j and which in (1,2,3)
 cap0=min(cap(a-1,a),h*(which%2)+(a-h)*(which//2))
 terms=[]
 for t in range(l,j+1):
  for f in range(p,r-j+1):
   d=t+f
   if which&1 and h:terms.append((a*(t+1),Yentry(m,a-1,d+1,j-t,t+1,h-1)))
   if which&2 and h<a:terms.append((a*(f+1),Yentry(m,a-1,d+1,j-t,t,h)))
   terms.append((-(r+1)*cap0,Yentry(m,a,d,j-t,t,h)))
 return plus(*terms)
def routes(m=3):
 for a in range(m+1,15):
  r=15-a
  for b in range(m,15):
   for h in intersects(a,b,15):
    j=b-h
    for l in range(j+1):
     for p in range(r-j+1):
      if l+p:
       for which in (1,2,3):
        if which&1 and not h or which&2 and h==a:continue
        k=a,b,h,l,p,which
        yield k,edge(m,*k)
