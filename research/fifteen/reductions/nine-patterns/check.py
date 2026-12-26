"""Verify integer certificates for five triple configurations."""
from functools import cache
from collections import Counter
from pathlib import Path
import sys,json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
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
def cap(b,k):
    assert 3<=b<=k
    if b==k:return 1
    if b==3:return k//2
    base={(4,5):4,(4,6):6,(4,7):9,(4,8):11,(5,7):13,(6,8):25}
    if (b,k)in base:return base[b,k]
    return k*cap(b,k-1)//(k-b)

@cache
def catalogue(name):
    n=max(marks[name]).bit_length()
    limit=(1<<n)-1
    signatures=[signature(name,x)for x in range(1<<n)]
    keys=sorted(set(signatures))
    orbits=[tuple(i for i,v in enumerate(signatures)if v==k)for k in keys]
    profiles=set()
    count=0
    def dfs(x,chosen):
        nonlocal count
        if x<0:
            count+=1
            profiles.add(tuple(sum(i in chosen for i in group) for group in orbits))
            return
        dfs(x-1,chosen)
        if all((x|y)==x or (x|y)in chosen for y in (*marks[name],*chosen)):
            chosen.add(x);dfs(x-1,chosen);chosen.remove(x)
    dfs(limit-1,{limit})
    print(name,count,'occupied fibres,',len(profiles),'profiles',flush=True)
    assert count=={'P1':90,'D2':2216,'P2':808154}[name]
    return orbits,sorted(profiles)

@cache
def available(name,fix):
    return [profile for profile in catalogue(name)[1] if all(profile[i]==x for i,x in fix)]

def verify(parts):
    data,globalrows,fibres=json.loads((HERE/('cg'+''.join(parts)+'.json')).read_text())
    assert data==parts
    shift=0
    blocks=[];triples=set()
    for name in parts:
        n=max(marks[name]).bit_length()
        blocks.append((name,shift,((1<<n)-1)<<shift))
        triples.update(t<<shift for t in marks[name])
        shift+=n
    assert shift<=15
    free=top^((1<<shift)-1)
    def key(x):
        return (tuple(sorted((name,signature(name,(x&b)>>s))for name,s,b in blocks)),(x&free).bit_count())
    keys=[key(x) for x in range(1<<15)]
    required={0,top}
    for t in triples:required|={x|t for x in required}
    for name,s,b in blocks:
        if name=='P1':continue
        for v in sub(b):
            if name=='D2' or v==0 or v.bit_count()>=3:required.add((top^b)|v)
    forced={keys[x] for x in required}
    forbidden={keys[x] for x in range(1,top+1)if x.bit_count()<=3 and x not in triples}
    assert not forced&forbidden
    assert all((k in forced)==(x in required)for x,k in enumerate(keys))
    weights=Counter();bound=0
    for w,tag,*args in globalrows:
        assert type(w)==int and w>0
        if tag=='upper':
            bound+=1519*w
            for k in keys:weights[k]+=w
        elif tag=='degree':
            i,=args
            assert 0<=i<15
            bound-=w
            for x,k in enumerate(keys):weights[k]+=w*(2*((x>>i)&1)-1)
        elif tag=='floor':
            assert args==[14]
            bound-=12*w
            for i in range(15):weights[keys[top^(1<<i)]]-=w
        elif tag=='host':
            a,b=args
            assert 0<a<=top and 3<=b<a.bit_count()
            c=cap(b,a.bit_count()-1)
            bound+=c*w
            weights[keys[a]]+=w*(c-cap(b,a.bit_count()))
            for y in sub(a):
                if y.bit_count()==b:weights[keys[y]]+=w
        elif tag=='outside':
            a,=args
            assert any(name=='P2' and b==a for name,s,b in blocks)
            bound-=29*w
            for x in sub(a):weights[keys[top^x]]-=w
        else:
            assert tag=='cube'
            t,v=args
            assert any(name=='P1' and b==t for name,s,b in blocks) and 0<=v and not v&~t
            bound-=w
            for f in sub(free):weights[keys[(top^free^t)|v|f]]-=w
    for name,E,W in fibres:
        s,b=next((s,b) for u,s,b in blocks if u==name)
        assert 0<=E<=top and not E&b and len(W)==1<<(b.bit_count())
        groups,_=catalogue(name)
        v=[];fixed=[]
        for i,g in enumerate(groups):
            a,={W[j]for j in g}
            k,={keys[E|(j<<s)] for j in g}
            assert type(a)==int
            weights[k]+=len(g)*a;v.append(a)
            if k in forced:fixed.append((i,len(g)))
            if k in forbidden:fixed.append((i,0))
        # Empty is admitted even when occupied is mandatory. This can only weaken the test.
        bound+=max([0]+[sum(a*x for a,x in zip(v,p))for p in available(name,tuple(fixed))])
    lhs=sum(0 if k in forbidden else w if k in forced else min(0,w)for k,w in weights.items())
    print(' '.join(parts),len(globalrows),'global,',len(fibres),'local, margin',lhs-bound,flush=True)
    assert lhs>bound

if __name__=='__main__':
    for case in ['D2 P1 P1 P1','P2 P1 P1 P1','D2 D2','P2 P2','D2 P2']:verify(case.split())
