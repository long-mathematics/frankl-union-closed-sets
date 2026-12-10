from local import *
from scipy.special import expit
import json
def dual(k,d,p=.5,mode='min'):
 W,A,Z,t=make(k,d,p,mode)
 N=len(t)
 # log odds prediction vector g ; max over types of the mean log loss minus dual prices
 nt,h,_=W.shape;mat=W.sum(0)
 def score(v):
  g=v[:h]
  return v[-1]+v[h:-2]@A[1:]+v[-2]*Z - (np.logaddexp(0,g)@mat-g@W[1])
 def jac(v):
  return np.column_stack([(W[1]-expit(v[:h])[:,None]*mat).T,A[1:].T,Z,np.ones(N)])
 obj=np.zeros(h+d+1);obj[-2:]=p-1,1
 x=np.zeros(h+d+1);x[-1]=.7
 r=minimize(lambda v:v@obj,x,method='SLSQP',jac=lambda v:obj,constraints=[{'type':'ineq','fun':score,'jac':jac}],bounds=[(-16,16)]*h+[(-100,100)]*(d-1)+[(0,100),(-100,100)],options={'ftol':2e-12,'maxiter':500})
 print(k,d,p,mode,r.success,r.nit,r.fun,min(score(r.x)),r.x[-d-1:],flush=True)
 return [int(round(i*1e8)) for i in np.r_[expit(r.x[:h]),r.x[h:-1]]]
if __name__=='__main__':
 for p in [.5,.50015,.501]:
  res=dual(4,3,p,'min');json.dump(res,open('k4-'+str(p)+'.json','w'))
