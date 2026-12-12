"""Exact checks of generator omissions on the patterns from check_four.py."""
from fractions import Fraction
from itertools import permutations, combinations
from collections import Counter
from math import prod
from pathlib import Path
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("check_four.py")))
patterns, unions = helpers["patterns"], helpers["unions"]

if not __debug__:
    raise RuntimeError("Enable assertions")

def checks(P,g,rows):
    # The traces record which generators are contained in a given row.
    n = len(rows)
    full = (1<<g)-1
    joins = unions(P,g)
    G = [joins[1<<j] for j in range(g)]
    traces = {sum(1<<j for j,h in enumerate(G) if h&x==h) for x in rows}
    assert len(traces)==n
    no_cover = all(any((m>>j&1) and all(G[j]&t==G[j] for k,t in enumerate(G) if m>>k&1)
                       for m in P) for j in range(g))
    ideals = [b for b in range(1<<g)
              if all(b>>j&1 or not(b>>k&1) or x&y!=x
                     for j,x in enumerate(G) for k,y in enumerate(G))]
    assert (traces==set(ideals))==no_cover
    count = [sum(not x&b for x in traces) for b in range(1<<g)]
    assert count[full]==1
    maxmask = [m for m in P if not any(m!=r and m&r==m for r in P)]
    possible = 0
    for order in permutations([1<<j for j in range(g)]):
        prev = 0
        # Exponentiate (3) to use exact rational arithmetic.
        w = {}
        for i in order:
            w[i] = Fraction(count[prev],count[prev|i])
            prev |= i
        assert prod(w.values())==n
        good=True
        for m in maxmask:
            if prod(w[i] for i in order if m&i)*count[m] <= n:continue
            good=False
            prev = 0
            neg = False
            for i in order:
                if i & m:
                    d = prev & m
                    for j in order:
                        if j & prev and not j & m:
                            neg |= count[d|i|j]*count[d] < count[d|i]*count[d|j]
                            d |= j
                prev |= i
            assert neg
        if good:possible += 1
    if no_cover:
        for a,b in combinations(range(g),2):
            i,j=1<<a,1<<b
            for d in range(full+1):
                assert count[d|i|j]*count[d]>=count[d|i]*count[d|j]
        assert possible
    return no_cover,possible>0


for g in (3,4):
    c = Counter(checks(P,g,rows) for P,rows in patterns(g))
    print("Generators",g,"patterns",sum(c.values()),"distributive",c[True, True],
          "additional successes",c[False, True],"unresolved by ordering",c[False, False])
