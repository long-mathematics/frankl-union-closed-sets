"""Evaluate every occupied-trace row on generated, explicitly closed families."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify15 import fibres
from fibres import patterns
from exp import S,W,k,Rows
from collections import Counter,defaultdict
from random import Random
from itertools import product

def run(T,h,rng,seed):
    n=15
    ground=(1<<n)-1
    triples=[7<<(3*i) for i in range(T)]
    rest=ground^sum(triples)
    # One star of size h at the high end, all other points isolated.
    star=((1<<h)-1)<<(n-h)
    center=1<<(n-h)
    marked=[ground]+[ground^(star if 1<<i==center else 1<<i) for i in range(n)]
    gens=set(marked+triples)
    for j in range(4):
        row=sum(1<<i for i in rng.sample(range(n),rng.randint(4,10)))
        if row&star:
            row|=center
        gens.add(row)
    family={0}
    for z in sorted(gens):
        family.update([x|z for x in family])
    ordinary=family-set(marked)-{0}
    assert {x for x in family if x.bit_count()==3}==set(triples)
    r=Rows()
    r.masks=[(('order',0,0),marked)]
    fibres(r,n,T,range(3,n-1))
    v=Counter()
    v['order',0,0]=1
    for x in marked:
        v[S(x.bit_count())]+=1
    for x in ordinary:
        a=x.bit_count()
        # The self-pair in the following loop already records F(a).
        for y in ordinary:
            b=y.bit_count()
            if a<=b:
                v[k(a,b,(x|y).bit_count())]+=1
        for y in marked:
            v[W(a,y.bit_count(),(x|y).bit_count())]+=1
    def occup(x,blocks):
        return tuple(sorted((x&z).bit_count() for z in blocks))
    for x in family:
        v['occ',occup(x,triples),(x&rest).bit_count()]+=1
    lookup={p:j for j,p in enumerate(patterns())}
    for t in triples:
        cells=defaultdict(list)
        for x in family:
            cells[x&~t].append(x&t)
        for base,traces in cells.items():
            assert t in traces
            f=Counter(z.bit_count() for z in traces)
            pairs=Counter()
            for a,b in product(traces,repeat=2):
                if a!=b and a.bit_count()<=b.bit_count():
                    pairs[a.bit_count(),b.bit_count(),(a|b).bit_count()]+=1
            j=lookup[tuple(f[i] for i in range(4)),tuple(sorted(pairs.items()))]
            v['fibre',(base&rest).bit_count(),occup(base,set(triples)-{t}),j]+=1
    for name,(row,rhs) in r.items():
        assert sum(v[x]*a for x,a in row)<=rhs,(T,h,seed,name)
    return len(r)

if __name__=='__main__':
    rng=Random(117)
    counts=[run(t,h,rng,i) for t in range(1,6) for h in range(1,4)
            if h==1 or h<=15-3*t for i in range(5)]
    print('Trace profiles',len(patterns()))
    print('Families',len(counts),'verified inequalities',sum(counts))
    import runpy
    audit=runpy.run_path(str(Path(__file__).resolve().parents[1]/'finite161'/'audit.py'))['audit']
    audit(15,680,804,m=197,c=1)
    audit(15,1130,1318,m=197,c=1)
