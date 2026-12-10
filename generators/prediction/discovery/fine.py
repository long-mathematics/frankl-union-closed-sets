from local import *
import json
from scipy.special import expit
W,A,Z,t=make(5,4,mode='min')
C=np.r_[1,np.zeros(3)]
n=len(t)
print(n,W.shape,flush=True)
def loss(predict):
 return -np.log(predict)@W[1]-np.log1p(-predict)@W[0]
def predict(x):
 w=W@x
 return np.clip(w[1]/w.sum(axis=0),1e-7,1-1e-7)
def primal(x):
 g=-loss(predict(x))
 return g@x,g
def certificate(y,p):
 y=np.rint(y*1e8)/1e8
 coeff=loss(y)
 u=linprog(-coeff,A_ub=Z[None,:],b_ub=[p-1],A_eq=A,b_eq=C,options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
 ans=np.r_[y,-u.eqlin.marginals[1:],-u.ineqlin.marginals]
 z=np.rint(ans*1e8)/1e8
 upper=max(coeff-z[-4:-1]@A[1:]-z[-1]*Z)+(p-1)*z[-1]
 return upper,[int(round(a*1e8)) for a in z]
def solve(p):
 cons=[{'type':'eq','fun':lambda x:A@x-C,'jac':lambda x:A},{'type':'ineq','fun':lambda x:p-1-Z@x,'jac':lambda x:-Z}]
 x=np.ones(n)/n
 best=1
 for tol in [1e-6,3e-7,1e-7]:
  r=minimize(primal,x,method='SLSQP',jac=True,constraints=cons,bounds=[(tol,1)]*n,options={'ftol':5e-13,'maxiter':400})
  x=r.x
  upper,z=certificate(predict(x),p)
  print(p,tol,r.nit,r.success,-r.fun,upper,z[-4:],flush=True)
  if upper<best:
   best=upper
   with open('k5-'+str(p)+'.json','w') as f:json.dump(z,f)
 return best
if __name__=='__main__':
 for p in [.5223,.522,.5224,.52235]:solve(p)
