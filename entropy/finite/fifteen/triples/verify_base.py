"""Sharp score corrections for the fibre with empty exterior.
Requires Python 3.10+ and standard library, with assertions enabled.
"""
from verify import NEG, HERE, parse, closure, act, patterns
from fractions import Fraction
from collections import Counter
import json, csv

B = {'P1':1, 'P2':47, 'P3':804, 'P4':4204, 'D2':66, 'D3':429, 'D4':7344}
def check(tag,rows):
    data = json.loads((HERE/'sharp'/(tag+'.json')).read_text())
    T = parse(NEG[tag][0])
    w,t,maps = (data[k] for k in ('weights','threshold','permutations'))
    G = closure(T)
    N = max(G)+1
    assert data['triples']==list(T) and N==1<<len(w) and maps
    costs = [sum(v for i,v in enumerate(w) if a>>i&1)-t for a in range(N)]
    assert costs[0]<0
    residual = [len(maps)*v for v in costs]
    for p in maps:
        assert sorted(p)==list(range(len(w))) and {act(p,y) for y in T}==set(T)
        for m,z,x in rows:
            assert type(m)==int and m>0 and 0<=x<z<N
            u,v=act(p,x),act(p,z)
            assert any(u|g==v for g in G)
            residual[u]+=m
            residual[v]-=m
    lower = sum(y if a in G else min(0,y) for a,y in enumerate(residual)
                if a.bit_count() not in (1,2))
    assert lower==B[tag]*len(maps)
    # The base bound is attained in isolation, with no claim about the full family.
    H = G|({228} if tag=='D4' else set())
    assert all((x|y) in H for x in H for y in H)
    assert sum(costs[a] for a in H)==B[tag]
    W=sum(w)
    def bound(e):
        m=-(-(2*B[tag]+e*W)//(W-2*t))
        return m+((m-e)%2)
    print(tag,'cost',B[tag],'rows',len(rows),'odd',bound(1),'even',bound(2))

def counts(q):
    A=patterns(q)
    small=[r for r in A if not set(r[2])&{'D4','P4'}]
    counts=Counter(t for n,t,parts in small)
    print('ground',q,'before',len(A),'after',len(small),[counts[j] for j in range(max(counts)+1)])
    assert (len(A),len(small))=={15:(63,49),16:(78,59),17:(95,70)}[q]
    if q==15:
        with (HERE/'patterns_15.csv').open() as src:
            data=list(csv.DictReader(src))
        keys=[(int(r['support_size']),int(r['triple_count']),tuple(r['components'].split())) for r in data]
        assert sorted(keys)==sorted(A)
        for r,p in zip(data,keys):
            assert int(r['passes_path_exclusion'])==int(p in small)
            assert int(r['linear'])==int(all(t.startswith('P') for t in p[2]))
            assert int(r['disjoint'])==int(all(t=='P1' for t in p[2]))
            assert int(r['free_points'])==q-p[0]

if __name__=='__main__':
    base=json.loads((HERE/'base_costs.json').read_text())
    for tag in NEG:
        check(tag,base[tag])
    counts(15)
    counts(16)
    counts(17)
    print("PASS")
