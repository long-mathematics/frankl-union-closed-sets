"""Replay the size calculation after checking the continuous comparisons."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import check,scalar,tables
if not __debug__:raise RuntimeError('Enable assertions')

def walk(box,node):
    if node=='skip':
        p,q,h,k,w,y=box
        assert w>q or y*1000<p*p
        yield None
    elif len(node)==3:
        i,high,low=node
        assert type(i) is int and i in range(3)
        a,b=box.copy(),box.copy()
        a[2*i+1]=b[2*i]=(box[2*i]+box[2*i+1])//2
        assert a!=box and b!=box
        yield from walk(a,low)
        yield from walk(b,high)
    else:
        assert len(node)==2
        yield box,node

intervals=((31,159),(161,299),(301,399),(401,459),(461,499),(501,519))
assert [m for a,b in intervals for m in range(a,b+1,2)]==list(range(31,520,2))

def verify(leaf):
    box,node=leaf
    v=check.cell(box,node,[(15,31,519)])
    if v>=0:return (v,)
    result=tuple(check.cell(box,node,[(15,a,b)]) for a,b in intervals)
    assert min(result)>=0,(box,result)
    return result

if __name__=='__main__':
    scalar.scalar()
    tree=json.loads((root/'sizes.json').read_text())
    raw=list(walk([0,500,70,1000,0,500],tree))
    leaves=[leaf for leaf in raw if leaf is not None]
    assert len(leaves)==1090 and raw.count(None)==49
    assert check.rates[:164]==tables.a+tables.b+tables.c
    print("Empty boxes",raw.count(None))
    print("Comparison rows",len(tables.used()))
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        results=list(pool.map(verify,leaves))
    print("Full interval",sorted(Counter(v[0] for v in results if len(v)==1).items()))
    split=[v for v in results if len(v)>1]
    print("Subdivided leaves",len(split))
    for j,t in enumerate(intervals):print(t,sorted(Counter(v[j] for v in split).items()))
    print("All",len(results),"nonempty boxes passed")
