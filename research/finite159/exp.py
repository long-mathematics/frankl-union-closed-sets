from base import *
from entropy.general_matched_entropy import general_correction
import math
def model2(n,m,D,e,d=3,lite=0):
 l=m-n-2;t=D-n
 rr=Rows();A=model(rr,n,l,t,e,d,extra=False)
 # Exclude marks with more than ell leaves by center edges.
 hmax=0
 while ((2**(hmax+1)-1)*(e+3)+n-(hmax+1)<=D):hmax+=1
 if not hmax:hmax=0
 Y={u:[k(a,b,u) for a in A for b in A if max(a,b)<=u<=a+b] for u in range(d,n+1)}
 for b in range(n-1-hmax,n-1):
  extra=(e+3)*(2**(n-2-b)-1)
  if extra:rr.add([(F(a),a) for a in A]+[(S(j),(e+2+(e+3)*(2**(n-2-j)-1))*(n-1-j)) for j in range(n-1-hmax,n-1)],'tot2',bb=n*t);break
 # omit ranks that cannot occur as marks
 # t counts impure bases of triple, f counts all supersets incl itself
 rr.add([(F(3),m-4+9*(m-2*D))]+[(W(3,b,b),2) for b in range(3,n+1)]+[(k(3,b,b),2) for b in A]+[(v,-10) for a in range(3,n-2) for v in [W(3,a,a+3)]+([k(3,a,a+3)] if a in A else [])],'triple')
 # Mark with b=n-1-j contains full extensions by promotion of each subset of its leaves
 for h in range(2,hmax+1):
  rr.add([(S(n-1-j),comb(j,h)) for j in range(h,hmax+1)]+[(F(n-h),-1)],'uppercube',h)
 for a in A:
  edge=[(v,1) for v in [k(a,a+1,a+1),W(a,a+1,a+1)] if v[1]<=n and (v[0]=='w' or a+1 in A)]
  K=min(n-a,D.bit_length()-1)
  rr.add(edge+[(F(a),-K)],'ecap',a)
  for h in range(2,K+1):
   for j in range(h-1,K):
    rr.add([(v,comb(j,h-1)) for v,b in edge]+[(F(a),comb(j,h)-j*comb(j,h-1)),(W(a,a+h,a+h),-1)]+([(k(a,a+h,a+h),-1)] if a+h in A else []),'up',a,h,j)
  rr.add([(v,1) for u in range(a,n+1) for v in [W(a,u,u)]+([k(a,u,u)] if u in A else [])]+[(F(a),-D)],'above',a)
 for j in range(1,hmax+1):
  b=n-1-j
  rr.add([(W(a,b,u),u-b-1) for a in A for u in range(max(b+1,a),min(a+b,n)+1)]+[(W(a,b,u),-j) for a in A for u in range(max(b+1,a),min(a+b,n)+1)]+[(S(b),j*((e+3)*2**(j-1)-1))],'leaves',b)
 # unit extensions from a center and a missing leaf
 for a in A:
  rr.add([(W(a,b,u),n-u) for b in range(n-1-hmax,n-1) for u in range(max(b+1,a),min(a+b,n)+1)]+[(W(a,a+1,a+1),-1)]+([(k(a,a+1,a+1),-1)] if a+1 in A else []),'promote',a)
 def keep(v):
  return not ((v[0]=='w' and v[2]<n-hmax-1) or (v[0]=='S' and v[1]<n-hmax-1))
 r=Rows()
 for lab,(terms,b) in rr.items():
  if lab[0]=='hi' or lab[0]=='sz' and lab[1]>7 or lab[0] in ('shadow','share') and lab[1]>11:continue
  if lab[0] in ('hi','sz','shadow','share') and lite:
   if lab[0] in ('hi','sz','shadow') or lab[1]>7:continue
  terms=[(v,a) for v,a in terms if a and keep(v)]
  if terms or b<0:r[lab]=terms,b
 return r,A,Y,keep
def gramdata(n,A,ell):
 B=list(range(max(A.start,ell),min(n-2,n-ell)+1))
 return B,[[[(k(a,b,u),gram(n,a,b,u,ell)) for u in range(max(a,b),min(n,a+b)+1)] for b in B] for a in B]
def spec(n,m,D,e,d=3,lite=0,c=1,price=0):
 L=m-n-2;t=D-n;q=L-t;N=L+c
 r,A,Y,keep=model2(n,m,D,e,d,lite)
 deriv=general_correction(n,L,t,edge_floor=e,price=price)
 lo=(16180339*(q+c)*(N*logs(N)[0]-c*logs(max(1,c))[1]))//10**7+deriv*LOG
 # upper scaled w log (w/L) + c^2 log(c^2/L); w mass N²
 right=N*N*(2*logs(N)[1]-logs(L)[0])-c*c*(2*logs(max(1,c))[0]-logs(L)[1])-lo
 # .01 rounding
 deg=224*e
 base=[(F(a),-deg*a) for a in A]+[(W(a,a+1,a+1),-price*100) for a in A if keep(W(a,a+1,a+1))]
 top=right*100//LOG+1-deg*n*t
 groups=[]
 for u in Y:
  pop=[(v,1) for v in [S(u)]+([F(u)] if u in A else []) if keep(v)]
  mass=[(v,1) for v in Y[u]]+([(F(u),2*c)] if u in A else [])
  groups.append((mass,pop))
 return r,A,groups,base,top
