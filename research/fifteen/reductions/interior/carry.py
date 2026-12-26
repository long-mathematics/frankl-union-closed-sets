from route import *
@cache
def loads(a,b,h,l,p,which,v,k):
 r=15-a
 j=b-h
 ways=sum(comb(v,i)*comb(a-v,h-i)*max(0,(i if which&1 else 0)+(v-i if which&2 else 0)-k) for i in intersects(v,h,a))
 return {(310,a,d,v):ways*sum(comb(d,i)*comb(r-d,j-i) for i in intersects(d,j,r) if i>=l and d-i>=p) for d in range(l+p,r+1)}
def carry(m,a,b,h,l,p,which,k,mask):
 r=15-a;j=b-h
 T=cap(a-1,a)
 top=min(T,h*(which%2)+(a-h)*(which//2))
 assert 0<=k<=top and mask>=0
 R=edge(m,a,b,h,l,p,which)
 terms=[(1,R)]
 for t in range(l,j+1):
  for f in range(p,r-j+1):terms.append(((r+1)*(top-k),Yentry(m,a,t+f,j-t,t,h)))
 for v in range(k+1,T+1):
  if mask>>v&1:
   terms.append((-(r+1),loads(a,b,h,l,p,which,v,k)))
  else:
   assert m<=b<15 and (a!=b or h!=a)
   terms.append((-(r+1)*comb(a,h)*comb(r,j)*(min(top,v)-k),{(321,a,b,h,v):1}))
 return plus(*terms)
