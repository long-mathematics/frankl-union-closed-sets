"""Replay linear row multipliers and Gram squares over the integers."""
from pathlib import Path
import sys,gzip,json
from collections import Counter
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if not __debug__: raise RuntimeError('Enable assertions.')
import system

def check(R,B,fn):
    with gzip.open(HERE/fn,'rt') as f:
        weights,directions=json.load(f)
    assert len(directions)==len(B)
    A=Counter()
    for i,v in weights:
        assert type(i)==type(v)==int and 0<=i<len(R) and v>0
        for key,c in R[i].items():
            assert type(c)==int
            A[key]+=c*v
    for block,vecs in zip(B,directions,strict=True):
        n=len(block)
        for q in vecs:
            assert len(q)==n and all(type(x)==int for x in q)
        for i,line in enumerate(block):
            assert len(line)==n
            for j,z in enumerate(line):
                assert z==block[j][i]
                w=sum(q[i]*q[j] for q in vecs)
                for key,c in z.items():
                    assert type(c)==int
                    A[key]-=w*c
    margin=A.pop((),0)+sum(min(0,x) for x in A.values())
    print(fn,len(weights),'of',len(R),'inequalities,',len(B),'blocks,',sum(map(len,directions)),'squares')
    print('Margin',margin)
    assert margin>0

if __name__=='__main__':
    for name in ('D2','P2'):
        R,B,mass=system.setup(name,5)
        check(R,B,'cert'+name+'_5_0.gz')
    import large
    for name in ('D2','P2'):
        H=549 if name=="D2" else 465
        R,B,mass=large.form(name,23,2,1,H)
        check(R,B,'apex'+name+'_23_2_1_'+str(H)+'.gz')
