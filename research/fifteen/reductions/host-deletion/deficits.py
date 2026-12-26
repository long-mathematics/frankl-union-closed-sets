from pred import *
def dr(m,lo,hi):
 T=sizes(15,m)
 def weight(i):return 2*i-15
 def X(a):return {var(0,a,0,n):comb(n,a)}
 def q(a,b,h):return {var(a,b,h,n):comb(n,a)*comb(a,h)*comb(n-a,b-h)}
 @cache
 def R(a,b):return plus(*[(1,q(a,b,h))for h in intersects(a,b,n)])
 def P(a):return plus((15,X(a)),(-1,R(a,14)))
 def W(a):return plus(*[(-weight(b),R(a,b))for b in T],(-15,X(a)),(-10,P(a)))
 def Z(a):return plus(*[(1,R(a,b))for b in T])
 def C(a):return plus((3,X(a)),(-1,P(a)))
 for fn,upper in [(C,3),(P,3),(W,None)]:
  yield plus((lo,fn(0)),*[(-1,fn(i))for i in T])
  yield plus((-hi,fn(0)),*[(1,fn(i))for i in T])
  yield plus((15,fn(0)),*[(weight(i),fn(i))for i in T])
  yield plus((12,fn(0)),(-1,fn(14)))
  for a in T[1:-1]:
   yield plus((-1,fn(a)))
   yield plus((1,fn(a)),(-cap(a,n),fn(0)))
   if upper:yield plus((1,fn(a)),(-upper,X(a)))
   if a<14:
    for b in range(a+1,16):
     yield plus((comb(n-a,b-a),fn(a)),(cap(a,b-1)-cap(a,b),fn(b)),(-comb(n,b)*cap(a,b-1),fn(0)))
 # integer between 0 and 3
 for t in range(3):
  yield plus((1,P(14)),(2*t-14,P(0)),(-t*(t+1),X(0)))
 # W = 2*(total deficit minus 5 per matched leaf)
 yield plus((10,plus((15,W(0)),(-1,W(14)))),(15,W(0)),*[(weight(i),W(i)) for i in T])
 inn=[];out=[]
 for a in T:
  B=plus((a,X(a)),(-1,q(a,14,a-1)))if a else {}
  S=plus(*[(3*comb(n,a),{(315,a,d,t):1})for d in range(n-a+1)for t in range((cap(a-1,a)if a>m else 0)+1)]) if a else {}
  I=plus((-a,X(a)),*[(a-2*h,q(a,b,h)) for b in T for h in intersects(a,b,n)],(-10,B),(10,S))
  O=plus((1,W(a)),(-1,I))
  inn.append(I);out.append(O)
  yield plus((-1,I));yield plus((-1,O))
  if a>=m:
   if a<15:yield plus((1,O),(-cap(a,14),W(0)))
   yield plus((1,I),(-comb(14,a-1),W(0)))
   if a<=14:
    yield plus((1,O),(-comb(14,a),W(0)))
  if a==14:yield plus((11,W(0)),(-1,I))
 # each residual point deficit e_i is nonnegative and e_i <= W/2
 yield plus((1,inn[-1]),*[(2,x)for x in inn],*[(-1,x)for x in out],*[(-1,x)for x in inn])
 yield plus(*[(1,x)for x in out],*[(-1,x)for x in inn],(-11,W(0)), *[(weight(i),W(i)) for i in T],(15,W(0)),(150,W(0)),(-10,W(14)))
 # rank constraints inside each of the two kinds of restrictions
 for a in range(m,14):
  i=T.index(a)
  yield plus((14-a,out[i]),(-a,out[i+1]),(-comb(14,a+1),W(0)))
  yield plus((15-a,inn[i]),(1-a,inn[i+1]),(-comb(14,a),W(0)))
