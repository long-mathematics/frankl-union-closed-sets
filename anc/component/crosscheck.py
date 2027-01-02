"""Second arithmetic check using all nonempty subfaces and a subset transform."""
from collections import Counter
from pathlib import Path
import json
if not __debug__:
    raise RuntimeError('Enable assertions')

def scan(blocks,values,all_sets):
    q=iter(values)
    pointsets=[{i for i in range(x.bit_length()) if x>>i&1} for x in blocks]
    V=set.union(*pointsets)
    budgets={}
    rows={}
    for v in sorted(V):
        row=[(edge-{v},next(q)) for edge in pointsets if v in edge]
        assert all(type(m)==int and m>=0 for _,m in row)
        budgets[v]=sum(m for _,m in row)
        assert budgets[v]>0
        rows[v]=row
    assert list(q)==[]
    counts=0
    for row in rows.values():
        nears=sorted(set.union(*(p for p,_ in row)))
        N=1<<len(nears)
        poly=[0]*N
        invalid=[False]*N
        for j,t in enumerate(nears):poly[1<<j]=-budgets[t]
        for p,m in row:
            mask=sum(1<<nears.index(i) for i in p)
            x=mask
            while x:
                poly[x]+=m
                x=(x-1)&mask
            if not all_sets:
                for i,t in enumerate(nears):
                    if t not in p:invalid[mask|(1<<i)]=True
        for j in range(len(nears)):
            step=1<<j
            for base in range(0,N,2*step):
                for i in range(base,base+step):
                    poly[i+step]+=poly[i]
                    invalid[i+step]|=invalid[i]
        assert max(d for d,skip in zip(poly,invalid) if not skip)<=0
        counts+=N-sum(invalid)-1
    return counts

parent=Path(__file__).parent
c=Counter()
for file in sorted(parent.glob('*.json')):
    k=0
    for H,m in json.loads(file.read_text()):
        mode=file.stem=='allocations' and all(x.bit_count()<=4 for x in H)
        k+=scan(H,m,mode)
        c['rows']+=1
    c['tests']+=k
    print(file.name,k)
assert (c['rows'],c['tests'])==(10374,2565251)
print('PASS',dict(c))
