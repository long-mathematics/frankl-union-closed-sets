"""Rank covariance given an immediate exterior extension or a missing one."""
from inside import *
def splitdata(r,hit):
 s=15-r
 A=list(range(3,r))
 D=list(range(1,s+1) if hit else range(s))
 def wt(d):return d if hit else s-d
 def second(a,b):
  W=Q(r,1,a,b)
  return plus((s,Q(r,0,a,b)),(-s,W)) if hit else plus((s,W))
 X=[[second(a,b) for b in A]for a in A]
 B=[[plus((wt(d),Yentry(3,r,d,0,0,a)))for d in D]for a in A]
 U=[[plus((wt(d),Yentry(3,r,d,0,0,0)))if e==d else {}for e in D] for d in D]
 G=[x+b for x,b in zip(X,B)]+[list(b)+u for b,u in zip(zip(*B),U)]
 mult=lcm(*(v.denominator for line in G for row in line for v in row.values()))
 H=[[{k:int(mult*v)for k,v in row.items()} for row in line] for line in G]
 return list(range(len(G))),H,[mult*q for q in [s*comb(r,a)for a in A]+list(map(wt,D))]
def splitblocks():
 for r in range(6,14):
  for hit in [False,True]:
   yield splitdata(r,hit)
if __name__=='__main__':
 import numpy as np,sys
 for name in sys.argv[1:]:
  x=np.load(name,allow_pickle=True).item()
  def val(row):return sum(x[k]*float(v)for k,v in row.items())
  print(name)
  for r in range(6,14):
   eig=[]
   for hit in [False,True,None]:
    H=splitdata(r,hit) if hit!=None else list(interior())[r-7] if r>=7 else None
    if not H:continue
    _,G,sc=H
    A=np.array([[val(row)for row in line]for line in G])
    z=1/np.sqrt(np.maximum(1e-6*np.array(sc,float),np.diag(A)))
    eig.append(round(float(np.linalg.eigvalsh(z[:,None]*A*z)[0]),7))
   print(r,eig)
