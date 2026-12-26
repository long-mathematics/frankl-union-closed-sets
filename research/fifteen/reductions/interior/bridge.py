from lifted import *
def bridge(m,lo,hi):
 for a in range(m+1,16):
  r=15-a
  l=a-1
  for b in sizes(15,m):
   for h in intersects(a,b,15):
    j=b-h
    p=point(a,b,h,15)
    # Ordered pairs C,B with h inside, j outside per candidate pair.
    def down(k,x):
     if k<0 or k>l or x<0 or x>r+1:return {}
     # first set rank l, with x exterior B positions
     z=Counter()
     for d in range(1,r+2):
      u=r+1-d
      for t in intersects(d,x,r+1):
       i=x-t; c=t if k<h else d-t
       if c==0 or i==1 and not t:continue
       H=(301,(15,),l,1,d)
       if k<l:
        if b:v=(320,l,d,i,t,k);w=comb(l,k)*comb(d,t)*comb(u,i)
        else:v=H;w=1
       elif i==0:v=H;w=comb(d,t)
       elif i==2 and not t:v=(306,(15,),l,d);w=comb(r+1,2)
       else:v=(308,(15,),l,i,t,d);w=comb(r+1,x)
       z[v]+=w*c
     return z
    # per candidate C, scaled by (r+1)
    L=plus((a,down(h-1,j+1)));O=plus((a,down(h,j)))
    w=comb(a,h)*comb(r,j)
    T=cap(l,a)
    yield plus((1,L),(1,O),(-min(T,a)*w*(r+1),p))
    yield plus((1,L),(-min(T,h)*w*(r+1),p))
    yield plus((1,O),(-min(T,a-h)*w*(r+1),p))
    # number of pairs at each t; normalized by w
    def P(t):
     if not b or b==15 or a==h==b:return plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
     return {(321,a,b,h,t):1}
    yield from eq(plus(*[(1,P(t))for t in range(T+1)],(-1,p)))
    yield from eq(plus(*[(w*(r+1)*t,P(t))for t in range(1,T+1)],(-1,L),(-1,O)))
    for v,z in [(h,L),(a-h,O)]:
     yield plus((1,z),*[(-w*(r+1)*min(v,t),P(t))for t in range(1,T+1)])
  for t in range(cap(l,a)+1):
   H=plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
   mass=Counter()
   inside=Counter();outside=Counter()
   for b in sizes(15,m):
    for h in intersects(a,b,15):
     j=b-h; w=comb(a,h)*comb(r,j)
     y=H if not b or b==15 or a==h==b else {(321,a,b,h,t):1}
     mass.update(plus((w,y)))
     inside.update(plus((w*(2*h-a),y)))
     outside.update(plus((w*(2*j-r),y)))
   yield plus((lo,H),(-1,mass))
   yield plus((-hi,H),(1,mass))
   yield plus((a,H),(1,inside))
   yield plus((r,H),(1,outside))
