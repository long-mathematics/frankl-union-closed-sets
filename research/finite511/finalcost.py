import edge,high,mid,strong,light,binshape
from edge import step,mul,roof,up,el,S
from bounds import eu
from functools import lru_cache
def cover(box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    if h>0:
        z=up(S**3,501*(h*step)**2)
        a=el(arr[0]+sum(arr[8:]))
        credit=max(mul(S-eu(-j*100*step),a)-roof(j*100*step,z) for j in range(31))
        need-=credit//end
        if need<=0:return 4
    if p<370 or q>410 or p-y<150:return False
    central=q<=405
    R=mid if central else edge.forest
    if need>=(strong.cutoff if central else light.cutoff):return False
    base=max(0,need*end-high.fixed(q,k,end))
    if base>=end*R.G:return False
    Q,c,C,d,e,b,v=(595,354,40,530,575,525,541)if central else (590,305,38,526,570,516,540)
    tests=[(440,285,2),(510,285,2),(d,143,2),(e,143,2),(b,125,2),(v,125,2),(420,125,3),(b,125,3),(v,125,3)]
    vals=[x for x,_,_ in binshape.table(box,arr,terms,N,f,pad,c2,tests,5)]
    if min(sum(vals[:2]),sum(vals[2:4]))<base:return False
    bonus=end*min(mul(mul(381*step,j),mul(c*step,Q*step-j)-C*step) for j in (55*step,420*step))
    if min(sum(vals[4:6])+bonus,sum(vals[6:]))<end*need:return False
    return 6 if central else 5
@lru_cache(None)
def bound(q,b,y):
 Q=(1000-q)*step
 final=(Q-up(30*step*S,mid.f(y*step)))//step
 lam=381*step
 def expel(d):
  return mul(mul(lam,d*step),mul(Q-d*step,mid.f((b+y)*step)))>mid.G
 pen=440
 if expel(440):
  lo,hi=440,1000-q
  while lo+1<hi:
   j=(lo+hi)//2
   if expel(j):lo=j
   else:hi=j
  pen=max(440,min(final,lo))
 return min(pen,620),min(final,620)
def bins(box,arr,terms,N,f,pad,c2,mesh,base,end):
 q=box[1]
 assert 370<=box[0]<q<=405 and 10%mesh==0
 tests=[(d,290,2)for d in range(440,621,30)]+[(530,143,2),(575,143,2),(525,125,2),(541,125,2),(420,125,3),(525,125,3),(541,125,3)]
 ret,trace=binshape.table(box,arr,terms,N,f,pad,c2,tests,mesh,True)
 @lru_cache(None)
 def price(d,t):
  assert 440<=d<=620
  lo=(d-440)//30
  def one(i):return min(trace[i][(t-10)//mesh:t//mesh])
  x=one(lo)
  if d==620:return x
  return x+(one(lo+1)-x)*(d-440-30*lo)//30
 def pair(b,y):
  d,e=bound(q,b,y)
  v=price(d,b)
  if base is not None and base>v:
   # Sum of the penultimate charge with the exact forced-absence bound for the final bit.
   for _ in range(3):
    entropy=up((base-v)*S,end*mul(381*step,e*step))
    e=max(e,min(620,(1000-q)-up(entropy*1000,mid.f(y*step))))
  return v+price(e,y),b,y,d,e
 base=min(pair(b,y)for b in range(10,291,10)for y in range(10,291,10))
 vals=[x for x,_,_ in ret[7:]]
 return base,sum(vals[:2]),sum(vals[2:4]),sum(vals[4:])
def stronger(box,arr,terms,N,f,pad,c2,need,end,marks):
 p,q,h,k,w,y=box
 if not (370<=p<q<=405 and p-y>=150 and h>0):return False
 z=up(S**3,501*(h*step)**2)
 a=el(arr[0]+sum(arr[8:]))
 credit=max(mul(S-eu(-j*100*step),a)-roof(j*100*step,z) for j in range(31))
 need-=credit//end
 if need<=0:return 4
 if need>=strong.cutoff:return False
 base=max(0,need*end-high.fixed(q,k,end))
 if base>=end*mid.G:return False
 bonus=end*min(mul(mul(381*step,j),mul(354*step,595*step-j)-40*step) for j in (55*step,420*step))
 for mesh in [5,2]:
  first,second,third,fourth=bins(box,arr,terms,N,f,pad,c2,mesh,base,end)
  slack=min(first[0]-base,second-base,third+bonus-end*need,fourth-end*need)
  if slack>=0:return 7
  if slack<-end*S//5000:return False
 return False

def certify(*args):
    assert 501<=args[-2]<=599 and args[-1]>=15
    return cover(*args) or stronger(*args) or edge.cover(*args)
