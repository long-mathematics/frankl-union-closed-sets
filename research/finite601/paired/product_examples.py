"""Compare section moments with direct incidence counts."""
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import points, V, closure, improve
from products import C, forms, prod, plus
from collections import Counter

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    F=dict(forms(601,929))
    U=sorted({k for f in F.values() for k in f})
    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(seeds)
        z=direct.check(fam,j)
        def read(form,vals):
            return sum(w*vals[k] for k,w in form.items())
        deg={i:sum(bool(i&A) for A in fam) for i in points}
        h={i:len(fam)-1-2*deg[i] for i in points}
        ctr={i:int(V^i not in fam) for i in points}
        edge={i:sum(A|i in fam for A in fam if not A&i) for i in points}
        counts=[]
        for i in points:
            L={a for a in fam if not a&i}
            A={a^i for a in fam if a&i}
            P=L&A
            v=Counter((t,a.bit_count()) for t,G in enumerate((P,L,A)) for a in G)
            counts.append(v)
            assert read(F['deficit'],v)==h[i]
            assert read(F['edges'],v)==edge[i]-5
            assert read(F['center'],v)==ctr[i]
            assert read(F['all'],v)==sum(h.values())
            assert read(F['global'],v)==sum(h.values())-10*sum(ctr.values())
            assert read(F['others'],v)==sum(h.values())-h[i]
            for tag,f in F.items():
                if type(tag)==tuple and tag[0] in ('shadow','plus','minus','paired'):
                    assert read(f,v)>=0
        for x in U:
            for y in U:
                assert read(C(929,x,y),z)==sum(v[x]*v[y] for v in counts)
        r=plus((1,F['edges']),(5,F['one']))
        assert read(prod(929,F['deficit'],r),z)==sum(h[i]*edge[i] for i in points)
        assert read(prod(929,F['center'],r),z)==sum(ctr[i]*edge[i] for i in points)
        print(len(U)**2,"ordered products checked")
