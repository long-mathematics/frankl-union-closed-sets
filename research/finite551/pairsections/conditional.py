"""Further sections with the four-set status fixed."""
from flag4 import D,canon,sub,vol,plus,joint,hulls,X
from collections import Counter
from pathlib import Path
from functools import cache
import json
@cache
def tests(n):
    if n==6:return json.loads((Path(__file__).resolve().parent.parent/'sixranks'/'facet6.json').read_text())
    return hulls()[n]
def shape(a,mask):
    # Low three bits select the triples, high bit selects A.
    return tuple(int((mask&8 and i<4) or ((i%4)<3 and mask&(1<<(i%4))!=0))for i in range(8))
def data(a,mask,u,absent):
    assert sum(a)==4 and all(0<=j<=d for j,d in zip(a,D,strict=True))
    assert 0<mask<16 and absent in (0,1) and not(absent and mask&8)
    d=a+tuple(z-v for z,v in zip(D,a))
    assert all(0<=x<=m for x,m in zip(u,d,strict=True))
    v=tuple((m-x)*b for m,x,b in zip(d,u,shape(a,mask)))
    n=sum(v)
    assert 3<=n<=6
    L=[Counter()for _ in range(n)]
    for y in sub(v):
        if not sum(y):continue
        b=tuple(z+x for z,x in zip(u,y))
        J=joint(a,b[:4],b[4:])
        if absent:J=plus((1,X(tuple(b[i]+b[i+4]for i in range(4)))),(-1,J))
        L[sum(y)-1].update(plus((vol(v,y),J)))
    return L
def rows(tags):
    for a,mask,u,absent,idx in tags:
        L=data(tuple(a),mask,tuple(u),absent)
        yield plus(*zip(tests(len(L))[idx],L,strict=True))
