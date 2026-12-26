"""Reconstruct the membership and pair-probability inequalities."""
from math import comb
from collections import Counter
from functools import cache
from math import perm

def plus(*rows):
    c=Counter()
    for w,r in rows:
        for k,v in r.items():
            c[k]+=w*v
    return {k:v for k,v in c.items() if v}

def constant(v):
    return {():v}

@cache
def cap(i,j):
    assert j>=i>=3
    if i==3:return j//2 if j>=4 else 1
    direct={(4,5):4,(4,6):6,(4,7):9,(4,8):11,(5,7):13,(6,8):25}
    if (i,j) in direct:return direct[i,j]
    if i==j:return 1
    return j*cap(i,j-1)//(j-i)

def sizes(n,minimum=3):
    return [0]+list(range(minimum,n+1))

def var(a,b,h,n):
    assert 0<=a<=n and 0<=b<=n and max(0,a+b-n)<=h<=min(a,b)
    if b<a:a,b=b,a
    if a==0 and b in (n,0) or a==n:return ()
    if a==0 or a==b==h:return (b,)
    if b==n:return (a,)
    return (a,b,h)

def point(a,b,h,n):
    return {var(a,b,h,n):1}

def intersects(a,b,n):
    return range(max(0,a+b-n),min(a,b)+1)

def subkeys(m,k):
 for a in sizes(k,m):
  for b in sizes(k,m):
   for h in intersects(a,b,k):
    yield a,b,h

def children(path,m):
 for j in range(m,path[-1]):
  yield path+(j,)

def paths(root, depth):
 yield (root,)
 if depth>0:
  for j in range(3,root):
   for tail in paths(j,depth-1):yield (root,)+tail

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
 if len(path)==1:return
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
def family(m,root,depth):
 for path in paths(root,depth):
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
