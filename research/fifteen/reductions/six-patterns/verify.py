"""Check the lifted pair inequalities by summing integer multiples."""
import sys,gzip,json
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from extra import System,Counter,top,M
from itertools import permutations
if not __debug__:raise RuntimeError("Enable assertions")
def validate(s):
 n=s.n;X=range(1<<n);T=s.generators[:2]
 assert (s.name,T,n) in [('D2',[7,11],4),('P2',[7,28],5)]
 maps=[]
 for p in permutations(range(n)):
  a=[sum(1<<p[i]for i in range(n)if x>>i&1)for x in X]
  if {a[t]for t in T}==set(T):maps.append(a)
 for x in X:
  for y in X:assert s.joint[x][y]==min((a[x],a[y])for a in maps)
 # Check orbit reductions, including fixed and forbidden sets.
 d={}
 for x in M:
  sig=(s.joint[x&s.b][0][0],tuple(sorted((x&t).bit_count()for t in s.T)),(x>>s.u).bit_count())
  assert d.setdefault(sig,s.B[x])==s.B[x]
 assert s.k in (0,1)
 assert s.T==([7<<n] if s.k else [])
 assert {x for x in M if s.B[x] is None}=={x for x in M if 0<x.bit_count()<=3 and x not in s.generators}
 assert all(s.C[s.shapes[x]]==sum(1 for y in M if s.shapes[y]==s.shapes[x])for x in s.required)
 for name,gens,tests in [(s.name,T,s.support),('P1',[7],s.traces)]:
  topmask=max(gens).bit_length()
  v=(1<<topmask)-1
  assert all(len(row)==v+1 and all(type(x)==int for x in row)for row in tests)
  used=set()
  # Score vectors per trace permit checks on distinct total score lists.
  def visit(x,F,r):
   if x<0:
    if r not in used:
     used.add(r)
     assert max(r)<=0
    return 1
   count=visit(x-1,F,r)
   if all((x|y)==x or (x|y)in F for y in (*gens,*F)):
    count+=visit(x-1,F|{x},tuple(a+w[x]for a,w in zip(r,tests)))
   return count
  count=visit(v-1,{v},tuple(w[v] for w in tests))
  assert count=={'P2':808154,'D2':2216,'P1':90}[name]
  print(name,count,'occupied fibres,',len(tests),'local inequalities',flush=True)

def replay(name,k,r):
 lo={'D2':551,'P2':467}[name]
 hi=1499 if k else 1495
 with gzip.open(here/f'host_{name}_{k}_{r}.gz','rt')as stream:
  label,num,l,h,A,mode,lam=json.load(stream)
 assert (label,num,l,h,mode)==(name,k,lo,hi,0)
 s=System(name,k,lo,hi)
 s.rmax=r
 assert all(type(x)==int and x in M and s.B[x] for x in A)
 validate(s)
 assert all(type(i)==type(v)==int and i>=0 and v>0 for i,v in lam)
 seen=set();C=Counter();j=0
 for z in s.rows(A,mode):
  if not z:continue
  t=tuple(sorted(z.items()))
  if t in seen:continue
  i=len(seen);seen.add(t)
  if j==len(lam) or i!=lam[j][0]:continue
  w=lam[j][1];j+=1
  for k1,v in z.items():
   assert type(v)==int
   C[k1]+=w*v
 assert j==len(lam)
 c=C.pop((),0)
 penalty=sum(min(0,v) for v in C.values())
 print(name,k,'isolated triples,',len(A),'anchors,',len(lam),'of',len(seen),'rows')
 print('Constant',c,'correction',penalty,'integer margin',c+penalty,flush=True)
 assert c+penalty>0
if __name__=='__main__':replay(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
