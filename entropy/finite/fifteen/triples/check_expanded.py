"""Expand all orbit certificates into inequalities on each labelled subset.
No group or averaging properties need be trusted: test the projected sum
directly at every individual subset. Python 3.10 or later.
"""
from pathlib import Path
from itertools import combinations, permutations
import json
import sys
if not __debug__:
    raise SystemExit("Run this script without -O.")

def verify(path):
    data = json.loads(path.read_text())
    T, w, transforms, den, rows = (data[k] for k in
        ('triples', 'weights', 'permutations', 'denominator', 'rows'))
    assert len(T) == len(set(T)) and all(t.bit_count()==3 for t in T)
    assert den > 0 and int(den)==den and all(type(a)==int and a>=0 for a in w)
    n = len(w)
    assert sum(w)>0 and transforms
    N = 1 << n
    assert all(0 < t < N for t in T)
    assert all(any(t & (1<<i) for t in T) for i in range(n))
    C = [0]*N
    for perm in transforms:
        assert sorted(perm) == list(range(n))
        image = [sum(1<<perm[i] for i in range(n) if a & (1<<i)) for a in range(N)]
        for mult,z,b,S in rows:
            assert type(mult) == int and mult>0 and len(set(S))==len(S)>0
            assert all(0 <= a < N for a in [z,b,*S])
            u = image[z]
            Bs = [image[a] for a in S]
            # Reach u by taking unions with any of the specified triples
            # lying inside u. No explicit closure of the generators needed.
            for a in Bs:
                r = a
                for t in T:
                    if t | u == u:
                        r |= t
                assert r == u
                C[a] -= mult
            for a,a2 in combinations(Bs,2):
                assert a | a2 == image[b]
            C[u] += mult
            C[image[b]] += (len(S)-1)*mult
    for a,c in enumerate(C):
        lhs = 2*sum(w[i] for i in range(n) if a & (1<<i)) - sum(w)
        assert c == len(transforms)*den*lhs, (path,a,c,lhs)
    # Canonicalize by permuting triples rather than ground elements.
    key = min(tuple(sorted(sum(1<<j for j,t in enumerate(order)
                           if t & (1<<i)) for i in range(n))) for order in permutations(T))
    print('PASS',path.stem,'triples',len(T),'ground',n,
          'labelled rows',len(transforms)*len(rows),'denominator',den)
    return key

if __name__ == '__main__':
    files = sorted(Path(sys.argv[1] if len(sys.argv)>1 else 'certificates').glob('*.json'))
    assert len(files)==17
    assert len({verify(f) for f in files})==17
    print('PASS 17 distinct configurations')
