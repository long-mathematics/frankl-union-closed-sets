"""Integer replay for components with at most four generators. No solver."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions")

SCALE = 10**12


def unit(x):
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    lo = 2*sum(t**k/k for k in range(1, 42, 2))
    return lo, lo+2*t**43/(43*(1-t*t))


L2,U2 = unit(Q(2))


@cache
def log_bounds(k):
    j = k.bit_length()-1
    a,b = unit(Q(k,1 << j))
    return int(SCALE*(a+j*L2)), 1+int(SCALE*(b+j*U2))


def unions(P,g):
    # Entry J lists which markers are hit by the selected generators J.
    return [sum(1 << k for k,i in enumerate(P) if i & j) for j in range(1 << g)]


def patterns(g):
    full = (1 << g)-1
    relabel = [[sum(v for j,v in enumerate(p) if x >> j & 1)
                for x in range(full)] for p in permutations([1 << i for i in range(g)])]
    seen = set()
    for mask in range(1 << (full-1)):
        if mask in seen:
            continue
        P = tuple(i for i in range(1,full) if mask >> (i-1) & 1)
        for perm in relabel:
            seen.add(sum(1 << (perm[i]-1) for i in P))
        if any(not any(x & j and x & (full ^ j) for x in P) for j in range(1,full)):
            continue
        rows = unions(P,g)
        if any(rows[1 << j] == a for j in range(g)
               for k,a in enumerate(rows) if not k >> j & 1):
            continue
        yield P,set(rows)


def packing(P,g,d,a):
    misses = [min(d[i] for i in P if i >> j & 1) for j in range(g)]
    for v in product((6,4,3,2,0),repeat=g):
        total = sum(v)
        if total < 6 or a**(total-6) < prod_int(x**y for x,y in zip(misses,v)):
            continue
        if all(sum(y for j,y in enumerate(v) if i >> j & 1) <= 6 for i in P):
            return True
    return False


def prod_int(seq):
    value = 1
    for x in seq:
        value *= x
    return value


@cache
def entries(P,g,weights):
    # Prices are in tenths. Each triple represents one possible minimum trace.
    costs = [sum(x for j,x in enumerate(weights) if k >> j & 1)
             for k in range(1 << len(P))]
    masks = set(unions(P,g))
    data = set()
    for t,h in enumerate(costs):
        forced = {x | t for x in masks}
        data.add((len(forced),h,sum(costs[x]-h for x in forced)))
    return sorted(data)


def certify(P,g,d,a,weights,mult):
    # Check ln(k/a) + mult/10 * (h + excess/k - q/a) > 0.
    q = sum(d[i]*w for i,w in zip(P,weights))
    upper = log_bounds(a)[1]
    for l,h,excess in entries(P,g,weights):
        k0 = max(l, mult*excess//10)
        for k in (k0,k0+1):
            if (10*a*k*(log_bounds(k)[0]-upper)
                    + SCALE*mult*((h*k+excess)*a-q*k) <= 0):
                return False
    return True


def path():
    # Middle marker count r, sum of the two end marker counts s.
    assert 14*(log_bounds(64)[0]-log_bounds(7)[1]) > 29*SCALE
    tested = 0
    for k in range(1,64):
        for r in range(1,k+1):
            for s in range(1,2*k+1):
                if s*r < 2*k or (s*s)**k*r**r*(k-r)**(k-r) < (4*k*k)**k:
                    continue
                # ln(k/7) + r/k + 7s/(4k) - 29/14 > 0.
                assert (28*k*(log_bounds(k)[0]-log_bounds(7)[1])
                        + SCALE*(28*r+49*s-58*k) > 0)
                tested += 1
    return tested


def classify(P,g,rows):
    a = len(rows)
    d = {i:sum(not (x >> j & 1) for x in rows) for j,i in enumerate(P)}
    if packing(P,g,d,a):
        return "packing"
    if P == (3,6,9):
        assert g == 4 and a == 7 and [d[i] for i in P] == [4,3,3]
        return "path"
    if P == (3,4,6,8,9):
        assert g == 4 and a == 12 and certify(P,g,d,a,(2,1,3,1,3),5)
        return "unequal"
    for size in range(1,min(5,len(P))+1):
        for markers in combinations(P,size):
            if 2*sum(d[i] for i in markers) > a*size:
                continue
            for mult in range(1,151):
                if certify(markers,g,d,a,(1,)*size,mult):
                    return "equal"
    raise AssertionError((P,rows))


if __name__ == "__main__":
    print("Path integer comparisons",path())
    for g in range(2,5):
        counts = Counter(classify(P,g,rows) for P,rows in patterns(g))
        print("Generators",g,"total",sum(counts.values()),"packing",counts["packing"],
              "equal",counts["equal"],"unequal",counts["unequal"],"path",counts["path"])
    print("PASS")
