"""Use integer multipliers only. No optimizer is needed."""
import gzip,json,sys
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if not __debug__:raise RuntimeError('Enable assertions')
import model
def data(k):
    with gzip.open(HERE/f'{k}.gz','rt') as f:
        mode,anchors,lam=json.load(f)
    return anchors,lam

def local():
    count=0
    for F in range(256):
        H={x for x in range(8) if F>>x&1}
        if not H or 7 not in H or any(x|y not in H for x in H for y in H):continue
        count+=1
        for z in model.local():
            assert sum(z[x] for x in H)<=0
    assert count==90
    print('Verified five local inequalities on',count,'occupied fibres')

def check(k,H):
    anchors,lam=data(k)
    weights=dict(lam)
    assert len(weights)==len(lam)
    assert all(type(i)==type(v)==int and i>=0 and v>0 for i,v in lam)
    acc=Counter()
    for i,z in enumerate(model.rows(k,anchors,[(1,H)])):
        v=weights.pop(i,0)
        for u,c in z.items():
            assert type(c)==int
            acc[u]+=v*c
    assert not weights
    const=acc.pop((),0)
    penalty=sum(min(0,v) for v in acc.values())
    print(k,'triples, ceiling',H,'anchors',anchors)
    print(len(lam),'of',i+1,'rows,',len(acc),'nonconstant variables')
    print('Constant',const,'correction',penalty,'margin',const+penalty,flush=True)
    assert const+penalty>0
if __name__=='__main__':
    local()
    check(5,1519)
    check(4,465)
