"""Independent exact test of the seven quadratic lower bounds (Python 3.10+).

Call with an optional directory containing the seven JSON files.  By
default read the sharp directory next to this file.  This implementation
checks the base inequalities by trying all possible subsets of the
negative terms and explicitly closing them.  There is no assumption
of symmetry of the family.  Coefficient identities use every monomial
in the labelled cube, after reducing forced products to linear terms.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

if not __debug__:
    raise SystemExit("Use Python without -O or -OO.")

TARGET = {
    "P1": ([7], 4, 9),
    "P2": ([7,28], 23, 47),
    "P3": ([7,28,112], 233, 469),
    "P4": ([7,28,112,448], 1093, 2189),
    "D2": ([7,11], 27, 55),
    "D3": ([7,11,52], 278, 559),
    "D4": ([7,11,52,224], 2171, 4345),
}


def check(folder, name):
    T, a, b = TARGET[name]
    data = json.loads((folder / (name + ".json")).read_text())
    assert sorted(data["triples"]) == T
    w = data["weights"]
    n = len(w)
    N = 1 << n
    top = 0
    for t in T:
        top |= t
    assert top == N-1
    c, d = data["threshold"], data["denominator"]
    assert all(type(v) is int and v > 0 for v in [c, d] + w)
    assert b*c == a*sum(w)
    maps = []
    for perm in data["permutations"]:
        assert all(type(v) is int for v in perm)
        assert sorted(perm) == list(range(n))
        M = [sum(1 << perm[i] for i in range(n) if x & (1 << i))
             for x in range(N)]
        assert sorted(M[t] for t in T) == T
        maps.append(M)
    assert maps
    # H_y = 1 forces H_z = 1 whenever z belongs to force[y].
    force = []
    for y in range(N):
        s = {y}
        for t in T:
            s |= {z | t for z in s}
        force.append(s)

    def product_key(x, y):
        if y in force[x]:
            return (x,)
        if x in force[y]:
            return (y,)
        return tuple(sorted((x,y)))

    coeff = defaultdict(int)
    # In the exterior-empty fibre all nonempty unions of triples
    # are present. If no singleton occurs, some rows are strictly
    # positive even after arbitrary permutations preserving T.
    guaranteed = force[0] - {0}
    bonus = 0
    tests = 0
    for m,x,k,p,q in data["rows"]:
        assert type(m) is int and m > 0
        assert type(k) is int and k in (0,1,2)
        assert all(type(h) is int and 0 <= h < N for h in [x] + p + q)
        if (k == 2 and x.bit_count() == 1) or (k != 2 and x in guaranteed):
            positive = sum(y in guaranteed for y in p)
            negative = sum(y.bit_count() != 1 for y in q)
            bonus += m * max(0, positive - negative)
        # Select any sublist of q.  Every completion must contain the
        # union of every nonempty collection of selected sets, together
        # with the sets obtained by joining any of the triples. When
        # k=0 the factor H_x ensures we may include x in this closure.
        for bits in product((0,1), repeat=len(q)):
            chosen = [y for y,on in zip(q,bits) if on]
            generate = chosen + ([x] if k == 0 else [])
            union_masks = set()
            for z in generate:
                union_masks |= {z} | {y | z for y in union_masks}
            implied = set().union(*(force[y] for y in union_masks))
            assert sum(y in implied for y in p) >= len(chosen), (name,x,k,p,q,bits)
            tests += 1
        for M in maps:
            for terms, sign in ((p, 1), (q, -1)):
                for y in terms:
                    if k == 2:
                        coeff[(M[y],)] += m*sign
                    coeff[product_key(M[x],M[y])] += (-1 if k == 2 else 1)*m*sign
    for y in range(N):
        cost = sum(v for i,v in enumerate(w) if (1 << i) & y) - c
        assert coeff[(y,)] == d*len(maps)*cost, (name,y,coeff[(y,)],cost)
    assert all(not v for mon,v in coeff.items() if len(mon) == 2)
    assert bonus > 0
    print(name, Fraction(c,sum(w)), "strict bonus in integer objective",
          (bonus + d - 1)//d,"of", sum(w), "base tests", tests, "expanded rows",
          len(maps)*len(data["rows"]), "linear coefficients", N,
          "quadratic cancellations", sum(len(mon)==2 for mon in coeff))


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "sharp"
    for name in TARGET:
        check(folder, name)
    print("PASS")
