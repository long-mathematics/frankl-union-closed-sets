"""Verify exclusions using disjoint marked blocks with other triples unrestricted."""
from functools import cache
from collections import Counter
from pathlib import Path
import sys,json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from system import cap
def sub(mask):
    x=mask
    while x:
        yield x
        x=(x-1)&mask
    yield 0
if not __debug__:raise RuntimeError('enable assertions')
top=(1<<15)-1
marks={'P1':[7],'D2':[7,11],'P2':[7,28]}
def signature(name,x):
    if name=='P1':return (x.bit_count(),)
    if name=='D2':return ((x&3).bit_count(),(x>>2).bit_count())
    return (x>>2&1,*sorted(((x&3).bit_count(),(x>>3).bit_count())))

@cache
def families(k):
    if not k:return (0,1)
    prior=families(k-1)
    result=[]
    for upper in prior:
        active=[i for i in range(1<<(k-1)) if upper>>i&1]
        allow=sum(1<<j for j in range(1<<(k-1)) if all(upper>>(i|j)&1 for i in active))
        result.extend(low|(upper<<(1<<(k-1))) for low in prior if low&~allow==0)
    return tuple(result)
@cache
def catalogue(name):
    n=max(marks[name]).bit_length()
    full=(1<<n)-1
    groups={}
    for x in range(full+1):groups.setdefault(signature(name,x),[]).append(x)
    masks=[sum(1<<x for x in g)for g in groups.values()]
    tests={}
    for x in range(full+1):
        for t in marks[name]:
            z=x|t
            if z!=x and z!=full:tests[z]=tests.get(z,0)|(1<<x)
    profiles=set()
    for family in families(n):
        if not family>>full:continue
        if any(family&v and not family>>z&1 for z,v in tests.items()):continue
        profiles.add(tuple((m&family).bit_count()for m in masks))
    print(name,len(profiles),'profiles')
    return list(groups.values()),profiles
@cache
def permitted(name,fix):
    return [p for p in catalogue(name)[1] if all(p[i]==c for i,c in fix)]

def verify(parts):
    data,W,H=json.loads((HERE/('cg'+''.join(parts)+'.json')).read_text())
    assert data==parts
    blocks=[];offset=0;G={0,top}
    for name in parts:
        n=max(marks[name]).bit_length()
        blocks.append((name,offset,(1<<n)-1))
        for t in marks[name]:G|={x|(t<<offset)for x in G}
        offset+=n
    assert offset<=15
    def key(x):
        return tuple(sorted((name,signature(name,(x>>i)&m)) for name,i,m in blocks)),(x>>offset).bit_count()
    ids=[key(x)for x in range(top+1)]
    fixed=Counter(ids[x]for x in G);mult=Counter(ids)
    assert all(mult[k]==v for k,v in fixed.items())
    forbidden={ids[x]for x in range(1,top+1)if x.bit_count()<3}
    assert forbidden.isdisjoint(fixed)
    counts=Counter();rhs=0
    for w,tag,*rest in W:
        assert type(w)==int and w>0
        if tag=='local':
            x,b=rest;k=x.bit_count()
            assert 0<x<=top and 3<=b<k
            for y in sub(x):
                if y.bit_count()==b:counts[ids[y]]+=w
            counts[ids[x]]+=w*(cap(b,k-1)-cap(b,k))
            rhs+=w*cap(b,k-1)
        elif tag=='rare':
            i,=rest
            assert 0<=i<15
            for y,g in enumerate(ids):counts[g]+=w*(2*(y>>i&1)-1)
            rhs-=w
        elif tag in ('lo','hi'):
            v=w if tag=='hi' else -w
            for g,c in mult.items():counts[g]+=v*c
            rhs+=v*(1525 if v>0 else 301)
        else:
            assert tag in ('cap','floor')
            k,=rest
            assert k in (3,14)
            v=w if tag=='cap' else -w
            for y,g in enumerate(ids):
                if y.bit_count()==k:counts[g]+=v
            rhs+=v*({3:7,14:15}if v>0 else {3:5,14:12})[k]
    for name,E,weights in H:
        i,m=next((i,m)for block,i,m in blocks if block==name)
        assert 0<=E<=top and not E&(m<<i)
        groups,_=catalogue(name)
        fix=[]
        for j,(group,w)in enumerate(zip(groups,weights,strict=True)):
            assert type(w)==int
            k,={ids[E|(x<<i)] for x in group}
            counts[k]+=w*len(group)
            if k in fixed:fix.append((j,len(group)))
            if k in forbidden:fix.append((j,0))
        rhs+=max([0]+[sum(v*w for v,w in zip(p,weights)) for p in permitted(name,tuple(fix))])
    lower=sum(v if k in fixed else 0 if k in forbidden else min(0,v)for k,v in counts.items())
    assert lower>rhs
    print(*parts,len(W),'global tests,',len(H),'local tests, integer margin',lower-rhs)

if __name__=='__main__':
    verify(['P1','P2','P2'])
    verify(['D2','P1','P2'])
