"""Exact count for the nonlinear cyclic example. Uses bitsets, Python 3.10+."""
from itertools import combinations
g=23
bases=[(0,1,3),(0,1,6),(0,2,10),(0,4,11)]
stars={tuple(sorted((i+a)%g for a in B)) for i in range(g) for B in bases}
assert len(stars)==92
generators=[{v for v in stars if i in v} for i in range(g)]
assert all(len(e)==12 for e in generators)
assert {len(e&f) for e,f in combinations(generators,2)}=={0,1,2}

# Position s of each integer bitset indexes the omitted-index set coded by s.
universe=(1<<(1<<g))-1
def channel(i):
    a=1<<i
    x=((1<<a)-1)<<a
    while 2*a<(1<<g):
        x|=x<<(2*a)
        a*=2
    return x
bits=[channel(i) for i in range(g)]
def full(star):
    i,j,k=star
    return bits[i]&bits[j]&bits[k]
valid=universe
for i,gen in enumerate(generators):
    covered=0
    for star in gen:
        covered |= full(star)
    valid &= (universe^bits[i])|covered
m=valid.bit_count()
present=[m-(valid&full(B)).bit_count() for B in bases]
print('Total distinct unions',m)
print('Counts at orbit representatives',present)
assert 100000*sum(present)>51084*4*m
assert m==6081432 and present==[5147422,5146494,5141937,5145294]
