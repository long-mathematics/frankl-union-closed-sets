"""Exact local checks for vanishing-fraction.md. Standard library only."""
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions.")
full = 15
families = [
    {0, full},
    {0, 1, 2, 3, full},
    {0, 4, 8, 12, full},
    set(range(16)),
]
for a,b,c in product(range(4), repeat=3):
    if (a | b) & c != (a | b):
        continue
    assert all(x | y in families[c] for x in families[a] for y in families[b])
counts = [len(t)**4 for t in families]
assert counts == [16,625,625,65536]
for i in range(4):
    margins = [(len(t)-2*sum((x>>i)&1 for x in t))*len(t)**3 for t in families]
    assert margins[0] == margins[3] == 0
    assert sorted(margins[1:3]) == [-125,375] and sum(margins) == 250
print("Extensions per active mask", counts)
print("New point margins per paired single-condition prefixes", sum(margins))
# D(m) = d*m + e
d = counts[1]+counts[2]-2*counts[0]
e = counts[3]-counts[0]-d
assert (d,e) == (1218,64302)
m = 200
assert 15*m**2 > d*m+e and 30*m > d
assert 15*250*(m-1) > d*m+e and 15*250 > d
assert d*m+e > 30 and d>0 and m**3>2
print("Margin inequalities hold for every m >= 200")
# Coordinate order for these bits is x, z, one other old coordinate.
new = {6,7}
for old,top in product([0,1,4,5],new):
    assert old | top in new
assert 6 | 5 == 7
print("Two added rows preserve union closure")
