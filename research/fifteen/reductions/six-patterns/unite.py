"""Lift exterior inequalities into the orbit and rank model."""
from extra import *
import large,gzip

class United(Single):
 def to_orbit(self,k):
  if not k:return ()
  if k[0] not in (1,2):return (500,)+k
  if k[0]==1:
   j,i,s=k
   return self.B[s|(mask(i)<<self.n)]
  _,(_,a,s),(_,b,t),h=k
  x=s|(mask(a)<<self.n)
  y=t|((mask(h)|(mask(b-h)<<a))<<self.n)
  assert h<=min(a,b) and a+b-h<=15-self.n
  if self.B[x]==None or self.B[y]==None:return None
  if self.B[x]==():return self.B[y]
  if self.B[y]==() or x==y:return self.B[x]
  return self.both(x,y)
 def retag(self,r):
  return line(*((v,self.to_orbit(k))for k,v in r.items()))
 def rows(self,anchors,mode=0):
  yield from super().rows(anchors,mode)
  assert self.k==0
  L,B,_=large.form(self.name,23,2,1,self.hi)
  for r in L:
   yield self.retag(r)
  with gzip.open(here/f'{self.name}squares.gz','rt')as f:
   D=json.load(f)
  for block,vecs in zip(B,D,strict=True):
   for v in vecs:
    assert len(v)==len(block) and all(type(i)==int for i in v)
    z=Counter()
    for a,row in zip(v,block):
     for b,r in zip(v,row):
      for k,w in r.items():z[k]-=a*b*w
    yield self.retag(z)
