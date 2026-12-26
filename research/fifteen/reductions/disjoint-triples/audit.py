"""Direct incidence checks on examples with frequent points."""
from collections import Counter
from math import comb,factorial,prod,lcm
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if not __debug__:raise RuntimeError('Enable assertions')
import model,check

def multiplicity(parts,k):
    return factorial(k)//prod(factorial(v) for v in Counter(parts[:k]).values())

def denominator(key,k):
    if not key:return 1
    if key[0]!=9:
        return multiplicity(key,k)*prod(comb(3,j) for j in key)
    cols=key[1:]
    q=prod(comb(3,a)*comb(a,h)*comb(3-a,b-h) for a,b,h in cols)
    return q*multiplicity(cols,k)

def sample(k,extra):
    F={0}
    gens=[32767]+[7<<(3*j) for j in range(k)]
    if k==5:
        gens+=[32767^(s<<(3*j)) for j in range(5) for s in range(8)]
    for g in gens+extra:
        F|={x|g for x in F}
    counts=Counter({():1})
    for x in F:
        key=model.shape(x,k)
        assert model.base(key,k) is not None
        counts[key]+=1
        for y in F:
            columns=model.joint(x,y,k)
            # Count only the chosen order of the two rows. If symmetric,
            # every ordered pair of the given shape already has this order.
            if columns<=model.joint(y,x,k):
                counts[(9,)+columns]+=1
    scale=lcm(*(denominator(v,k) for v in counts))
    values=Counter({v:c*scale//denominator(v,k) for v,c in counts.items()})
    assert max(values.values())==scale
    return len(F),values

for k in (5,4):
    anchors,_=check.data(k)
    cases=[sample(k,a) for a in [[],[15,75,585],[587,79,31,12291,16377]]]
    for i,z in enumerate(model.rows(k,anchors,[],audit=True)):
        for n,v in cases:
            assert sum(v[key]*c for key,c in z.items())<=0,(k,n,z)
    print(k,'triples, checked',i+1,'local rows on families of sizes',[n for n,v in cases],flush=True)
