"""Recompute every new linear form with labelled bit masks."""
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from replay import folder,json,detailed,hulls
rays=hulls().copy()
rays[6]=json.loads((folder.parent/"sixranks"/"facet6.json").read_text())
blocks=[7,56,448,32256]
def first(B,n):
    mask=0
    for _ in range(n):
        x=B&-B
        assert x
        mask|=x
        B^=x
    return mask
def single(B):
    return (380,3,*sorted((d&B).bit_count()for d in blocks[:3]),(B&blocks[3]).bit_count())
def pair(A,B):
    def joint(X,Y):
        t=[((d&X).bit_count(),(d&Y).bit_count(),(d&X&Y).bit_count())for d in blocks]
        return (382,*sorted(t[:3]),t[3])
    k=joint(A,B)
    return min(k,joint(B,A))if B.bit_count()==4 else k
def direct(tag):
    a,mask,u,absent,index=tag
    A=sum(first(b,n) for b,n in zip(blocks,a))
    C=(A if mask&8 else 0)
    for i in range(3):
        if mask>>i&1:C|=blocks[i]
    parts=[d&A for d in blocks]+[d&~A for d in blocks]
    F=sum(first(b,n)for b,n in zip(parts,u))
    D=C&~F
    n=D.bit_count()
    assert 3<=n<=6 and not(absent and mask&8)
    ray=rays[n][index]
    assert len(ray)==n
    row=Counter()
    y=D
    while y:
        B=F|y
        v=ray[y.bit_count()-1]
        if absent:row[single(B)]+=v
        if B==A or B==32767 or (B<512 and all((B&d)in (0,d)for d in blocks[:3])):
            row[single(A)]+=(-v if absent else v)
        elif B.bit_count()>=4:
            row[pair(A,B)]+=(-v if absent else v)
        y=(y-1)&D
    return {k:v for k,v in row.items() if v}
ids=json.loads((folder/"tags.json").read_text())
assert len(ids)==7570
counts=Counter()
for tag,row in zip(ids,detailed(ids),strict=True):
    assert direct(tag)==row
    counts[tag[3]]+=1
print('Present',counts[0],'absent',counts[1])
