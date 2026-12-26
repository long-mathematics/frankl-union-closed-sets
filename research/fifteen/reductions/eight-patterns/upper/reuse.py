"""Eliminate the histories once, retaining only the rank pairs and selected marks."""
from itertools import islice
from bridge import *
def keep(k):
    return (not k or k[0]<100 or
            (k[0] in (301,306,308) and k[1:3]==((15,),3)) or
            (k[0]==320 and k[1]==3))

def roots(s):
    yield from islice(family(s,[]),8)

def project(z,core):
    rem=z.copy()
    for w,line in core:
        rem.subtract({k:w*v for k,v in line.items()})
    for k in list(rem):
        if not keep(k):rem[()]+=min(0,rem.pop(k))
    return rem
def anchors(s,lo,hi,t):
 yield from model(15,s,lo)
 yield from more(s,lo,hi)
 yield from order_rows(s)
 yield {():12,(14,):-15}
 for a in sizes(15,s):
  dev=Counter({var(0,a,0,15):-t})
  for h in intersects(a,3,15):dev[var(a,3,h,15)]+=comb(a,h)*comb(15-a,3-h)
  yield dev
  if t==7:yield plus((-1,dev))
 if t==7:yield {(3,3,2):455*36,():-6}
 yield from cuts(s,15)
def tags(t):
 for d in range(13):
  H=(301,(15,),3,1,d)
  z=Counter({H:1-t})
  for j in range(3):
   for k in intersects(3-j,d,12):
    i=3-j-k
    if i==1 and k==0:continue
    z[320,3,d,i,k,j]+=comb(3,j)*comb(d,k)*comb(12-d,i)
  yield z
  if t==7:yield plus((-1,z))
 if t==7:
  yield {():12,(3,3,2):-2*455*36,(3,3,1):-455*198}

def verify(root,record,t,l,h,target):
    import gzip,json
    from fractions import Fraction
    assert 1<=t<=3 and 1201<=l<=h<=1541
    with gzip.open(root/f'tag{t}-{l}-{h}.gz','rt')as file:
        lo,hi,ray,u,lam,dirs,alpha,_=json.load(file)
    assert (lo,hi,ray,alpha)==(l,h,0,0)
    assert type(u)==int and u>0 and all(type(w)==int and w>=0 for w in lam)
    rows=list(anchors(3,lo,hi,t))
    rows.extend(record[k][0]for k in ('bri','par'))
    rows.extend(r for _,r in record['bri'][1])
    rows.extend(tags(t))
    z=Counter()
    for r,w in zip(rows,lam,strict=True):
        assert all(type(v)==int for v in r.values())
        z.update({k:v*w for k,v in r.items()})
    for (U,G,_),D in zip(roots(3),dirs,strict=True):
        assert all(len(v)==len(U) and all(type(x)==int for x in v)for v in D)
        for i,line in enumerate(G):
            for j,c in enumerate(line):
                w=sum(d[i]*d[j]for d in D)
                z.subtract({k:v*w for k,v in c.items()})
    for a in sizes(15,3):z[var(0,a,0,15)]-=comb(15,a)*u*u
    upper=Fraction(-z.pop(())-sum(min(0,w)for w in z.values()),u*u)
    print('Triple case',t,'interval',l,h,'rows',len(rows),'blocks',len(dirs),'upper',upper,'floor',int(upper),flush=True)
    assert upper < target+2
