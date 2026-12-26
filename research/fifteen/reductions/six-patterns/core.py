from math import comb
import json
from pathlib import Path
from collections import Counter
from functools import cache
def cap(i,j):
 if i==3:return j//2 if j>=4 else 1
 direct={(4,5):4,(4,6):6,(4,7):9,(4,8):11,(5,7):13,(6,8):25}
 if (i,j)in direct:return direct[i,j]
 if i==j:return 1
 return j*cap(i,j-1)//(j-i)
def inter(a,b,n):return range(max(0,a+b-n),min(a,b)+1)
def sub(mask):
 x=mask
 while x:yield x;x=(x-1)&mask
 yield 0
def setup(name,tlo=0,thi=3,audit=False,keys=False):
 data=json.loads((Path(__file__).parent/(name+'.json')).read_text())
 W=data['weights'];t=data['threshold'];triples=data['triples']
 n=len(W);r=15-n;full=(1<<n)-1
 G={0}
 for a in triples:G|={s|a for s in G}
 maps=data['permutations']
 def act(p,s):return sum(1<<j for i,j in enumerate(p)if s>>i&1)
 S={s:min(act(p,s) for p in maps)for s in range(1<<n)}
 size=Counter(S.values())
 U=sorted(size)
 cost={s:sum(w for i,w in enumerate(W)if s>>i&1)-t for s in U}
 assert all(cost[S[s]]==sum(w for i,w in enumerate(W)if s>>i&1)-t for s in S)
 # label 0 = pure 1 = occupied
 def X(i,s):
  if i==0 and s in G or i==r and s==full:return ()
  if i+s.bit_count()<=2 or i+s.bit_count()==3 and s and s not in triples:return None
  if thi==0 and i==3 and not s:return None
  return (1,i,S[s])
 def Q(k,a,i,s,h):
  if k<0:return X(i,s)
  x=X(a,k*full);y=X(i,s)
  if x is None or y is None:return None
  if x==():return y
  if y==():return x
  if a==i==h:
   if k==1:return y
   if s in G:return x
  if s in (0,full) and y<x:x,y=y,x
  return 2,x,y,h
 if keys:
  def F(a,x,i,y,h):
   assert x in (0,full)
   return Q(int(x==full),a,i,y,h)
  return X,F,S,r,full,G,U
 def plus(*terms):
  z=Counter()
  for w,k in terms:
   if k is not None:z[k]+=w
  return {k:w for k,w in z.items()if w}
 def neg(z):return {v:-w for v,w in z.items()}
 # local inequalities for marked traces
 @cache
 def local(i):
  L=[]
  for s in U:
   for g in G:
    if s|g!=s:L.append([(1,s),(-1,s|g)])
  for d,a,b,c in ([(1,0,69,0),(3,16,-145,-368)] if name=='P2' else [(1,0,50,0),(7,4,342,-40),(3,8,90,-80)]):
   L.append([(size[s]*(a-d*cost[s]),s)for s in U]+[(b,full),(c-b,0)])
  for s in U:
   if s.bit_count()<=1:continue
   L.append([(1,s^(1<<j))for j in range(n)if s>>j&1]+[(1-s.bit_count(),s),(-1,full)])
  return L
 @cache
 def rank(i,s):
  k=i+s.bit_count()
  L=[]
  for b in sorted(set([3,4,5,6,k-1])):
   if b<3 or k<=b:continue
   c=cap(b,k-1)
   z=[(-c,0,0),(c-cap(b,k),i,s)]
   for j in sub(s):
    h=b-j.bit_count()
    if 0<=h<=i:z.append((comb(i,h),h,j))
   L.append(z)
  return L
 def rows():
  if name in ('P2','D2'):
   # project each trace onto exterior masks. charge impurities at most once per impure index.
   for a in range(4,r+1):
    for i in range(3,a):
     C=cap(i,a);d=comb(a,i)
     yield plus(*[(d*size[s],Q(0,a,i,s,i))for s in U],
                *[(-C*size[s],Q(0,a,a,s,a))for s in U],
                (-d*full,Q(0,a,i,full,i)),(d*full,Q(0,a,i,0,i)))
     for s in U:
      yield plus((d,Q(0,a,i,s,i)),(-C,Q(0,a,a,s,a)),(-d,Q(0,a,i,full,i)),(d,Q(0,a,i,0,i)))
   for i in range(r):
    for s in U:
     if X(i,s)is None:continue
     # At least r - 3 - i occupied coatoms contain a fixed i-set
     yield plus((r-3-i,X(i,s)),(i-r,Q(1,r-1,i,s,i)))
   # Pure anchors forcing any marked partner into larger fibres,
   # counting all pure anchors of the same size at once.
   for i in range(r+1):
    for s in U:
     if X(i,s)is None:continue
     for a in range(3,r+1):
      for b in range(max(i,a),min(i+a,r)+1):
       h=a+i-b
       # For fixed J = union, pure A inside J covering J-I. Bound their number.
       C=min(cap(a,b),comb(i,h))
       yield plus((comb(i,h),Q(0,a,i,s,h)),(-C,Q(0,b,b,s,b)),(-C,X(b,s)),(C,Q(0,b,b,s,b)))
       # If J absent as pure then at most cap(a,b-1) proper pure subsets
       if b>a:
        c=min(C,cap(a,b-1))
        yield plus((comb(i,h),Q(0,a,i,s,h)),(c-C,Q(0,b,b,s,b)),(-c,X(b,s)))
     # count pure lower A against partner I with trace s. If I pure, all such traces over A also occur over I.
     for a in range(3,i):
      yield plus((comb(i,a),Q(0,i,a,s,a)),(-comb(i,a),Q(0,i,i,s,i)))
   # Conditioning the local score on the PURE indicator of the same fibre.
   # If A is pure and I is contained in A then all traces over I occur at A.
   for a in range(3,r+1):
    for s in U:
     for i in range(a):
      yield plus((1,Q(0,a,i,s,i)),(-1,Q(0,a,a,s,a)))
  for i in range(r+1):
   for s in U:
    for z in rank(i,s):yield plus(*[(w,X(q,j))for w,q,j in z])
  cases=[(-1,0)]+[(k,a)for k in range(2)for a in range(r+1)if X(a,k*full)]
  for k,a in cases:
   anchor=() if k<0 else X(a,k*full)
   f=[Counter({anchor:1})for _ in range(n)]+[Counter({anchor:a}),Counter({anchor:r-a})]
   mass=Counter();tri=Counter();coat=Counter()
   for i in range(r+1):
    for h in inter(a,i,r):
     w=comb(a,h)*comb(r-a,i-h)
     def Y(s):return Q(k,a,i,s,h)
     for j in range(n):
      for s in S:
       v=Y(s)
       if v is not None:f[j][v]+=w*(2*((s>>j)&1)-1)
     for s in U:
      v=Y(s)
      if v is None:continue
      u=w*size[s];mass[v]+=u
      f[n][v]+=u*(2*h-a)
      f[n+1][v]+=u*(2*(i-h)-(r-a))
      if i+s.bit_count()==14:coat[v]+=u
      if i==3 and not s:tri[v]+=u
      if k<0:continue
      y=X(i,s);b=a+i-h
      yield plus((1,v),(-1,y))
      yield plus((1,v),(-1,anchor))
      yield plus((1,anchor),(1,y),(-1,v),(-1,()))
      c=s if k==0 else full
      yield plus((1,v),(-1,Q(k,a,b,c,a)))
      if s in (0,full):yield plus((1,v),(-1,Q(int(s!=0),i,b,c,i)))
      # Y(s) and anchor force occupied at output; pure at anchor preserves traces.
      if k==0:yield plus((1,v),(-1,Q(1,b,i,s,i)))
     for z in local(i):
      yield plus(*[(w,Y(s))for w,s in z])
      if k>=0:yield plus(*[(w,X(i,s))for w,s in z],*[(-w,Y(s))for w,s in z])
   if audit:continue
   for z in f:yield z
   yield plus((351,anchor),*[(-v,w)for w,v in mass.items()])
   yield plus((-1519,anchor),*[(v,w)for w,v in mass.items()])
   yield plus((12,anchor),*[(-v,w)for w,v in coat.items()])
   yield plus((tlo,anchor),*[(-v,w)for w,v in tri.items()])
   yield plus((-thi,anchor),*[(v,w)for w,v in tri.items()])
  # For two exterior masks, gate the inequalities by extra class of impure rows.
  for a in range(3,r+1):
   if not X(a,0):continue
   f=[Counter({X(a,full):1,X(a,0):-1})for _ in range(n)]+[Counter(),Counter()]
   T=Counter();mass=Counter();coat=Counter()
   for i in range(r+1):
    for h in inter(a,i,r):
     w=comb(a,h)*comb(r-a,i-h)
     def Y(s):return plus((1,Q(1,a,i,s,h)),(-1,Q(0,a,i,s,h)))
     for j in range(n):
      for s in S:
       for v,u in Y(s).items():f[j][v]+=u*w*(2*((s>>j)&1)-1)
     for s in U:
      y=Y(s)
      yield neg(y)
      for v,u in y.items():
       z=u*w*size[s]
       mass[v]+=z;f[n][v]+=z*(2*h-a);f[n+1][v]+=z*(2*(i-h)-(r-a))
       if i+s.bit_count()==14:coat[v]+=z
       if i==3 and s==0:T[v]+=z
     for z in local(i):
      p=Counter()
      for v,s in z:
       for q,u in Y(s).items():p[q]+=v*u
      yield p
   A=plus((1,X(a,full)),(-1,X(a,0)))
   for j,q in [(n,a),(n+1,r-a)]:
    for v,u in A.items():f[j][v]+=u*q
   if audit:continue
   for z in f:yield z
   def mix(u,y,v,z):
    out=Counter()
    for m,H in [(u,y),(v,z)]:
     for k,w in H.items():out[k]+=m*w
    return out
   yield mix(351,A,-1,mass)
   yield mix(-1519,A,1,mass)
   yield mix(tlo,A,-1,T)
   yield mix(-thi,A,1,T)
   yield mix(12,A,-1,coat)
  # exterior ideals and filters using a member with specified trace
  for i in range(r+1):
   for s in U:
    if X(i,s)is None:continue
    for a in range(r+1):
     for h in inter(a,i,r):
      for k in range(2):
       # B together with an exterior anchor forces union; cap conditional
       W=comb(i,h)*comb(r-i,a-h)
       if k==0 and a>=3:
        yield plus((W,Q(0,a,i,s,h)),(-cap(a,r),X(i,s)))
       if a<r and a>0:
        # each a+1 host missing (at pure/occupied level) has <=1 present immediate subset
        for H in inter(a+1,i,r):
         if h!=max(0,a+i-r):break
         z=[(-1,X(i,s)),(-a,Q(k,a+1,i,s,H))]
         if H:z.append((H,Q(k,a,i,s,H-1)))
         if a+1>H:z.append((a+1-H,Q(k,a,i,s,H)))
         yield plus(*z)
  # shell cap for any marked fibre
  for k,a in cases[1:]:
   for i in range(r+1):
    for h in inter(i,a,r):
     for b in range(3,min(i+n,6)+1):
      if b<i:continue
      yield plus(*[(size[s],Q(k,a,i,s,h))for s in U if s.bit_count()+i==b],(-cap(b,i+n),Q(k,a,i,full,h)))
  if name in ('P2','D2'):
   for k,a in cases[1:]:
    for i in range(r+1):
     for h in inter(a,i,r):
      for s in U:
       for b in sorted({3,4,5,6,i+s.bit_count()-1}):
        y=i+s.bit_count()
        if y<=b or b<3:continue
        c=cap(b,y-1)
        terms=[(-c,X(a,k*full)),(c-cap(b,y),Q(k,a,i,s,h))]
        for j in sub(s):
         e=b-j.bit_count()
         if 0<=e<=i:
          for g in inter(h,e,i):
           terms.append((comb(h,g)*comb(i-h,e-g),Q(k,a,e,j,g)))
        yield plus(*terms)
   # Local caps inside the family of pure exterior rows, with arbitrary anchor.
   for i in range(r+1):
    for s in U:
     if X(i,s)is None:continue
     for a in range(4,r+1):
      for h in inter(a,i,r):
       for b in range(3,a):
        c=cap(b,a-1)
        yield plus((-c,X(i,s)),(c-cap(b,a),Q(0,a,i,s,h)),*[(comb(h,g)*comb(a-h,b-g),Q(0,b,i,s,g))for g in inter(h,b,a)])
 out=[];seen=set()
 for row in rows():
  sig=tuple(sorted((k,v) for k,v in row.items()if v))
  if sig not in seen and any(v>0 for k,v in sig):
   seen.add(sig);out.append(dict(sig))
 return out
