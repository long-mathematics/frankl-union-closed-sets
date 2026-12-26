"""Compare exact sections with explicit samples, excluding the degree-cap constraints."""
from pathlib import Path
import sys
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from examples import closure,points,direct,improve,exact
from status import tags

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    rows=list(tags(929,degree=False))
    assert len(rows)==14468
    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(seeds)
        z=direct.check(fam,j)
        exact(fam,z)
        for row in rows:
            assert sum(v*z[k]for k,v in row.items())<=0
        print(len(rows),"status inequalities checked")
