"""Exact proof of the classification of FC triple systems. Python 3.10+.
Only the standard library and the seventeen adjacent JSON certificates are used.
"""
import json
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from pathlib import Path

if not __debug__:
    raise SystemExit("Verification needs assertions. Do not use -O or -OO.")

HERE = Path(__file__).resolve().parent

# Triple labels use 1..9,a,b. All bit indices in certificate permutations are zero-based.
POS = {
    "M1": "123 124 134", "M2": "123 124 125",
    "M3": "123 134 145", "M4": "123 134 156", "M5": "123 145 167",
    "T1": "123 124 345", "T2": "123 345 156",
    "X": "127 348 569 789", "D": "125 346 578 678",
    "E": "123 124 356 567", "4": "135 237 458 678",
    "E1": "123 124 356 467", "E2": "123 124 356 456",
    "P": "123 345 567 789 9ab", "Z": "123 124 356 678 79a",
    "Y": "124 346 578 678 129", "C": "123 345 567 789 19a",
}
# Values are positive coefficients on the unscaled single-coordinate tests.
NEG = {
    "P1": ("123", [1,1,1]),
    "P2": ("123 345", [1,1,2,1,1]),
    "P3": ("123 345 567", [12,12,28,15,28,12,12]),
    "P4": ("123 345 567 789", [36,36,92,51,108,51,92,36,36]),
    "D2": ("123 124", [5,5,2,2]),
    "D3": ("123 124 356", [84,84,64,30,27,27]),
    "D4": ("123 124 356 678", [240,240,208,81,96,172,66,66]),
}


def parse(s):
    masks = tuple(sum(1 << (int(i,16)-1) for i in t) for t in s.split())
    assert len(set(masks)) == len(masks) and all(x.bit_count() == 3 for x in masks)
    return masks


def union(T):
    U = 0
    for t in T:
        U |= t
    return U


def closure(T):
    G = {0}
    for t in T:
        G |= {g | t for g in G}
    return G


def act(p, x):
    return sum(1 << p[i] for i in range(len(p)) if x >> i & 1)


def positive(name, text):
    """Expand all rows, with no orbit compression at verification time."""
    data = json.loads((HERE / "certificates" / (name+".json")).read_text())
    T = parse(text)
    assert list(T) == data["triples"]
    w, den, perms = data["weights"], data["denominator"], data["permutations"]
    n = len(w)
    N = 1 << n
    assert union(T) == N-1
    assert all(type(c) is int and c >= 0 for c in w) and sum(w) > 0
    assert type(den) is int and den > 0 and perms
    maps = []
    for p in perms:
        assert sorted(p) == list(range(n))
        assert {act(p,x) for x in T} == set(T)
        maps.append([act(p,x) for x in range(N)])
    G = closure(T)
    lhs = [0]*N
    for mult, z, b, X in data["rows"]:
        assert type(mult) is int and mult > 0 and X and len(X) == len(set(X))
        assert all(type(a) is int and 0 <= a < N for a in X+[z,b])
        # Any selected source forces z. Any two sources force b.
        assert all(any(x | g == z for g in G) for x in X)
        assert all(x | y == b for x,y in combinations(X,2))
        for P in maps:
            lhs[P[z]] += mult
            lhs[P[b]] += mult*(len(X)-1)
            for x in X:
                lhs[P[x]] -= mult
    for x in range(N):
        signed = sum(c if x >> i & 1 else -c for i,c in enumerate(w))
        assert lhs[x] == den*len(maps)*signed, (name,x,lhs[x],signed)
    print("FC", name, "support", n, "rows", len(data["rows"]),
          "permutations", len(maps), "denominator", den)
    return len(data["rows"]), N


def negative(name, pair):
    """A concrete positive integer combination strictly penalizes every point."""
    text, coeff = pair
    T = parse(text)
    n = len(coeff)
    assert union(T) == (1 << n)-1 and all(q > 0 for q in coeff)
    total = [0]*n
    base = closure(T)
    size = len(base) + (1 << n)
    freq = [sum((a >> j) & 1 for a in base) + (1 << (n-1)) for j in range(n)]
    for i,mult in enumerate(coeff):
        # All subsets omitting i and all those that contain a marked triple through i.
        B = {x for x in range(1 << n)
             if (x >> i & 1) == 0 or any((t >> i & 1) and (t | x) == x for t in T)}
        assert all((a|t) in B for a in B for t in T)
        assert all((a|b) in B for a in B for b in B)
        size += 2*mult*len(B)
        for j in range(n):
            freq[j] += 2*mult*sum((a >> j) & 1 for a in B)
            total[j] += mult*sum(1 if (a >> j & 1) else -1 for a in B)
    assert max(total) < 0
    assert 5000*max(freq) < 2499*size
    print("non-FC", name, "combined signed counts", total,
          "example size", size, "maximum marked count", max(freq))


def components(T):
    todo = set(T)
    while todo:
        C = {todo.pop()}
        while True:
            V = union(C)
            fresh = {t for t in todo if t & V}
            if not fresh:
                break
            C.update(fresh)
            todo.difference_update(fresh)
        yield tuple(sorted(C))


def key(T):
    """Complete invariant. Record the multiset of point incidence columns
    in a triple ordering, then minimize over all orderings of the triples.
    """
    return canonical(tuple(sorted(T)))


@cache
def canonical(T):
    assert 1 <= len(T) <= 5
    places = [1 << j for j in range(union(T).bit_length()) if union(T) >> j & 1]
    return min(tuple(sorted(sum(1 << i for i,t in enumerate(S) if t & p)
                            for p in places)) for S in permutations(T))


def structure():
    pos = {key(parse(t)): tag for tag,t in POS.items()}
    neg = {key(parse(t)): tag for tag,(t,c) in NEG.items()}
    assert len(pos)==17 and len(neg)==7 and not (pos.keys() & neg.keys())
    for t in list(POS.values()) + [s for s,c in NEG.values()]:
        assert len(list(components(parse(t)))) == 1
    # Removing any triple from a positive system gives only negative components.
    for text in POS.values():
        T = parse(text)
        for x in T:
            assert all(key(C) in neg for C in components(set(T)-{x}))
    # A connected system can be grown one triple at a time. Up to relabelling
    # a new triple that meets its predecessor system uses at most two new points.
    hit = set()
    for name,(text,coeff) in NEG.items():
        T = parse(text)
        n = len(coeff)
        outcomes = Counter()
        for triple in combinations(range(n+2), 3):
            x = sum(1 << i for i in triple)
            if x in T:
                continue
            assert x & union(T)
            B = T+(x,)
            if key(B) in neg:
                outcomes["listed"] += 1
                continue
            found = {pos[key(S)] for k in range(3,len(B)+1)
                     for S in combinations(B,k) if key(S) in pos}
            assert found, (text, triple)
            hit.update(found)
            outcomes["obstruction"] += 1
        print("extensions", name, dict(outcomes))
    assert hit == set(POS)


def patterns(limit):
    """All multisets of negative components, with optional unused ground points."""
    names = list(NEG)
    def visit(start, support, triples, parts):
        yield (support,triples,tuple(parts))
        for i in range(start,len(names)):
            t,c = NEG[names[i]]
            if support+len(c) <= limit:
                yield from visit(i,support+len(c),triples+len(t.split()),parts+[names[i]])
    return list(visit(0,0,0,[]))


def main():
    checks = [positive(k,t) for k,t in POS.items()]
    print("total rows, coefficient identities", tuple(map(sum, zip(*checks))))
    for name,pair in NEG.items():
        negative(name,pair)
    structure()
    A = patterns(15)
    linear = [r for r in A if all(t.startswith("P") for t in r[2])]
    disjoint = [r for r in A if all(t=="P1" for t in r[2])]
    assert (len(A),len(linear),len(disjoint)) == (63,23,6)
    for name,B in (("all",A), ("linear",linear), ("disjoint",disjoint)):
        C = Counter(t for s,t,p in B)
        print("q=15", name, len(B), [C[i] for i in range(max(C)+1)])
    print("PASS")


if __name__=="__main__":
    main()
