"""Six-point sections closed under adjoining two disjoint triples."""
from math import comb
from itertools import product
def section_rows(rays):
    U=[(a,b)for b in range(4)for a in range(b+1)if b]
    for ray in rays:
        assert len(ray)==9 and all(type(w)==int for w in ray)
        for c in (2,3):
            for u in product(range(4),repeat=c-2):
                for j in range(16-3*c):
                    yield {(380,c,*sorted((a,b)+u),j):w*comb(3,a)*comb(3,b)*(1+(a!=b))
                           for w,(a,b) in zip(ray,U) if w}
