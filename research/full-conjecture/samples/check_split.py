"""Check the integer split inequality and the lattice examples directly."""
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def counts(g):
    return [sum(bool((1 << i) & x) for x in g) for i in range(4)]


def score(g):
    d = counts(g)
    return sum(2*max(d[i] for i in range(4) if (x ^ y) & (1 << i))-len(g)
               for x, y in combinations(g, 2))


def split(g, x, u):
    a = {y for y in g if not x & y}
    b = {y ^ x for y in g if y & x}
    if not a or len(b) < len(a):
        return 0, False
    s, t = len(a), len(b)
    ca, cb = counts(a), counts(b)
    delta = [s*d-t*c for c, d in zip(ca, cb)]
    up, down = max(delta+[0]), -min(delta+[0])
    # up and down are multiplied by s*t. Compare with no rounding.
    slack = s*t*(t-s)-(s-1)*down-(t-1)*up
    assert s*t*u >= (s+t)*(t*score(a)+s*score(b)) + s*t*slack
    if a <= b:
        assert up <= s*(t-s) and down <= s*(t-s)
        if not min(up, down):
            assert slack >= s*(t-s)
    return 1, a <= b and down == 0


def check():
    families = splits = lattices = 0
    for mask in range(1, 1 << 16):
        g = {x for x in range(16) if mask & (1 << x)}
        if len(g) == 1:
            continue
        u = score(g)
        ok = False
        for x in (1, 2, 4, 8):
            n, valid = split(g, x, u)
            splits += n
            ok |= valid
        families += 1
        if not all(x | y in g and x & y in g for x, y in combinations(g, 2)):
            continue
        lattices += 1
        # Reduce constants and duplicate columns first for singleton existence.
        if 0 in g and all(any(bool(x & i) != bool(x & j) for x in g)
                          for i, j in combinations([1, 2, 4, 8], 2)):
            assert ok
        assert u >= 0
    print("Arbitrary families:", families, "eligible splits:", splits)
    print("Union- and intersection-closed families of size at least two:", lattices)


check()
