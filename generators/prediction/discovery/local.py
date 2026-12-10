import numpy as np,itertools,math
from collections import Counter
from scipy.optimize import minimize,linprog
from scipy.special import xlogy
from math import comb
from functools import lru_cache
@lru_cache(None)
def dist(sets,d):
 D=Counter({():1})
 for s in sets:
  U=Counter()
  for c,v in D.items():
    for i in range(s+1):
      for j in range(d-s):
        U[tuple(sorted(c+((i,j),)))]+=v*comb(s,i)*comb(d-1-s,j)
  D=U
 return D
def make(k,d,p=.5,mode='canon'):
 t=[]
 for s in itertools.combinations_with_replacement(range(d),k):
  for b in range(2):
    if b==(mode=='min') and 0 not in s:continue
    t.append((s,b))
 H={}
 for s,b in t:
  for c in dist(s,d):H.setdefault(c,len(H))
 W=np.zeros((2,len(H),len(t)))
 A=[];Z=[]
 for j,(s,b) in enumerate(t):
  for c,v in dist(s,d).items():
    r=sum(sum(x)for x in c)
    W[b,H[c],j]=v/(comb(k*(d-1),r)*(k*(d-1)+1))
  A.append([1]+[s.count(i-1)*(d-i) if b else -i*s.count(i)for i in range(1,d)])
  Z.append(-s.count(0)/k if not b else 0)
 return W,np.array(A).T,np.array(Z),t
def solve(k,d,p=.5,mode='canon'):
 W,A,Z,t=make(k,d,p,mode)
 C=np.r_[1,np.zeros(d-1)]
 def grad(x):
  w=W@x+1e-20;w=w/w.sum(axis=0)
  return -sum(np.log(w[i])@W[i] for i in range(2))
 cons=[{'type':'eq','fun':lambda x:A@x-C,'jac':lambda x:A},{'type':'ineq','fun':lambda x:p-1-Z@x,'jac':lambda x:-Z}]
 r=minimize(lambda x: -grad(x)@x,np.ones(len(t))/len(t),method='SLSQP',jac=lambda x:-grad(x),constraints=cons,bounds=[(0,1)]*len(t),options={'ftol':1e-11,'maxiter':500})
 u=linprog(-grad(r.x),A_ub=Z[None,:],b_ub=[p-1],A_eq=A,b_eq=C)
 print(k,d,p,mode,len(t),W.shape[1],r.success,-r.fun,-u.fun,flush=True)
 return t,r.x,-u.eqlin.marginals,-u.ineqlin.marginals
if __name__=='__main__':
 for k,d in [(3,2),(3,3),(4,3),(5,4),(6,5)]:
  for mode in ('canon','min'):solve(k,d,mode=mode)
