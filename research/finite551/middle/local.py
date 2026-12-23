from psdm import *

def subkeys(m,k):
 for a in sizes(k,m):
  for b in sizes(k,m):
   for h in intersects(a,b,k):
    yield a,b,h

def children(path,m):
 for j in range(m,path[-1]):
  yield path+(j,)

def allpaths(m,path=(n,)):
 yield path
 for child in children(path,m):yield from allpaths(m,child)

@cache
def local(path,a,b,h):
 k=path[-1]
 if len(path)==1:return var(a,b,h,k)
 if a>b:a,b=b,a
 if a==b==h:a,h=0,0
 if b==k:b,h,a=a,0,0
 # exit k+1 to k occurs when the deleted subset is present
 if path[-2]==k+1:
  if a==0:return local(path[:-1],b,k,b)
  if a+b-h==k:return local(path[:-1],a,b,h)
 return (200,path,a,b,h)

def linear(m,path):
 k=path[-1]
 def key(a,b,h):return local(path,a,b,h)
 def X(b):return key(0,b,0)
 P=X(0)
 for a,b,h in subkeys(m,k-1):
  if a>b or a==b==h and a:continue
  t=a+b-h
  z=Counter({key(a,b,h):-comb(k-1,t)})
  for j in sizes(k-1,m):
   if j>=t:z[local(path+(j,),a,b,h)]+=comb(j,t)
  yield z
  yield plus((-1,z))
 if k==n:return
 for a,b,h in subkeys(m,k):
  if a>b or b==k:continue
  v=a+b-h
  y=key(a,b,h)
  if y!=X(a):yield {y:1,X(a):-1}
  if y!=X(b):yield {y:1,X(b):-1}
  if y!=X(a) and y!=X(b):yield plus((1,{X(a):1}),(1,{X(b):1}),(-1,{P:1}),(-1,{y:1}))
  for t in (a,b):
   if y!=key(t,v,t):yield {y:1,key(t,v,t):-1}
 for a in sizes(k-1,m):
  for j in range(m+1,k+1):
   for i in range(m,j):
    w=cap(i,j-1);d=cap(i,j)-w
    if not w and not d:continue
    for h in intersects(a,j,k):
     z=Counter()
     for t in intersects(i,h,j):z[key(a,i,t)]+=comb(h,t)*comb(j-h,i-t)
     z[X(a)]-=w;z[key(a,j,h)]-=d
     yield z
     if not a:continue
     z=plus((-1,z))
     z[X(i)]=z.get(X(i),0)+comb(j,i)
     z[P]=z.get(P,0)-w;z[X(j)]=z.get(X(j),0)-d
     yield z
def locrows(m,us):
 for path in allpaths(m):
  seen=set()
  for r in linear(m,path):
   row=tuple(sorted((a,b) for a,b in r.items() if b))
   if row and row not in seen:
    seen.add(row)
    yield dict(row)
def family(m,us):
 for path in allpaths(m):
  k=path[-1]
  for l in range(k//2+1):
   U=[i for i in sizes(k-1,m) if min(i,k-i)>=l]
   if len(U)<1:continue
   data=[[Counter() for _ in U]for _ in U]
   def gg(a,b,j):
    return sum((-1)**i*comb(l,i)*perm(j,l-i)*perm(k-a-b+j,l-i)*perm(a-j,i)*perm(b-j,i) for i in range(l+1))
   for a,b,h in subkeys(m,k):
    if a in U and b in U:data[U.index(a)][U.index(b)][local(path,a,b,h)]+=gg(a,b,h)*comb(k,a)*comb(a,h)*comb(k-a,b-h)
   yield U,data,[comb(k,a)*gg(a,a,a) for a in U]
def order_rows(m):
 # l >= 8
 yield {():8,(14,):-15}
 z=Counter({():9,(14,):-8})
 for a in sizes(n,m):
  z[var(a,0,0,n)]+=-comb(15,a)+2*comb(14,a)
  if a<=14:z[var(a,14,a,n)]-=2*comb(14,a)
  if a:z[var(a,14,a-1,n)]+=2*comb(14,a-1)
 yield z
 for a in sizes(n,m):
  ca=Counter({var(a,0,0,n):n})
  if a:ca[var(a,14,a-1,n)]-=a
  if a<=14:ca[var(a,14,a,n)]-=15-a
  for t,sig in [(0,1),(7,-1)]:
   z=plus((sig*t,point(a,0,0,n)),(-sig,ca))
   yield z;yield plus((sig,{():t-15,(14,):15}),(-1,z))
  z=Counter({var(a,0,0,n):15-a-(15-a)//2})
  if a<=14:z[var(a,14,a,n)]-=15-a
  yield z
