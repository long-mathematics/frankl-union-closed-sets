"""Forbid two disjoint double overlaps together with a disjoint triple."""
from pathlib import Path
from collections import Counter
from itertools import combinations_with_replacement
import json
if not __debug__:raise RuntimeError('Enable assertions')
U=(1<<15)-1
triples=[7,11,7<<4,11<<4,7<<8]
def block(x):
    return (x&3).bit_count(),(x>>2&3).bit_count()
def orbit(x):
    return tuple(sorted((block(x),block(x>>4)))),(x>>8&7).bit_count(),(x>>11).bit_count()
def catalogue(offset):
    rows=[7,11] if offset==0 else [7]
    top=15 if offset==0 else 7
    # Group masks by identical action under the permutations of one block.
    group=block if offset==0 else int.bit_count
    classes=sorted({group(j) for j in range(top+1)},key=lambda c:min(i for i in range(top+1)if group(i)==c))
    groups=[[i for i in range(top+1) if group(i)==c] for c in classes]
    profiles=set()
    for mask in range(1<<top,1<<(top+1)):
        F={i for i in range(top+1)if mask>>i&1}
        if all((i|j)in F for i in F for j in rows) and all((i|j)in F for i in F for j in F):
            profiles.add(tuple(len(F.intersection(g))for g in groups))
    return groups,profiles
def verify():
    C=Counter()
    rhs=0
    for x,w in [(0,1570561529),(2,1183240967),(8,181276016),(11,129743157)]:
        for A in range(U+1):C[orbit(A)]+=w*(2*(A>>x&1)-1)
        rhs-=w
    for A in range(U+1):
        if A.bit_count()==3:C[orbit(A)]+=2814227835
        if A.bit_count()==14:C[orbit(A)]-=2943970992
    rhs+=7*2814227835-12*2943970992
    for K,w in [(32456,381433175),(32642,795546330)]:
        assert K.bit_count()==9
        for A in range(U+1):
            if A.bit_count()==4 and not A&~K:C[orbit(A)]+=w
        C[orbit(K)]-=8*w
        rhs+=11*w
    forced={0,U}
    for T in triples:forced|={A|T for A in forced}
    mult=Counter(orbit(A)for A in range(U+1))
    fixed=Counter(map(orbit,forced))
    assert all(mult[k]==v for k,v in fixed.items())
    forbidden={orbit(A)for A in range(1,U+1)if A.bit_count()<3}
    assert forbidden.isdisjoint(fixed)
    data={i:catalogue(i)for i in (0,8)}
    records=json.loads((Path(__file__).parent/'disjoint.json').read_text())
    for i,E,W in records:
        groups,P=data[i]
        assert 0<=E<=U and not E&((15 if i==0 else 7)<<i)
        assert all(type(w)==int for w in W)
        must={}
        for j,(g,w)in enumerate(zip(groups,W,strict=True)):
            k,={orbit(E|(x<<i))for x in g}
            if k in fixed:must[j]=len(g)
            if k in forbidden:must[j]=0
            C[k]+=w*len(g)
        rhs+=max([0]+[sum(x*w for x,w in zip(p,W))for p in P if all(p[j]==z for j,z in must.items())])
    lower=sum(v if k in fixed else 0 if k in forbidden else min(0,v)for k,v in C.items())
    assert lower-rhs==21367680698
    print('Two double overlaps and a disjoint triple:',len(records),'local tests, integer margin',lower-rhs)
def seven():
    # Using the separately proved path classification.
    parts={'P1':(1,3),'P2':(2,5),'D2':(2,4),'P3':(3,7),'D3':(3,6)}
    patterns=[]
    for r in range(1,8):
        for p in combinations_with_replacement(parts,r):
            if sum(parts[k][0]for k in p)!=7 or sum(parts[k][1]for k in p)>15:continue
            assert len(p)>=3 and sum(k.startswith('D')for k in p)>=2
            patterns.append(p)
    assert len(patterns)==5
    print('All five seven-triple patterns contain the forbidden configuration.')
if __name__=='__main__':
    verify()
    seven()
