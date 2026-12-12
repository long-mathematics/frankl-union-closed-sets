"""Exact comparison of the order-dependent criteria. Python 3.10+."""
from itertools import permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def test(rows, order):
    # For the given order compute the full vector of values of every
    # absence monomial on the actual rows. Bit i stands for index i+1.
    bound = 1 << len(order)
    letters = [1 << i for i in range(len(order))]
    column = {i: frozenset(a for a in rows if v not in a)
              for i,v in zip(letters,order)}
    support = {0: frozenset(rows)}
    for s in range(1,bound):
        i = s & -s
        support[s] = support[s ^ i] & column[i]
    representatives = {support[s]:s for s in reversed(range(bound))}
    K = set(representatives.values())
    assert len(K) == len(rows) and set(letters) <= K
    N = {s:representatives[value] for s,value in support.items()}
    edge = {s for s in range(bound) if s not in K
            and all(s ^ i in K for i in letters if i & s)}
    head = {s:1 << ((N[s]^s).bit_length()-1) for s in edge}
    old, new, need = {}, {}, {}
    for i in letters:
        D = {s|i for s in K if s|i not in K}
        need[i] = len(D)//2+1
        wins = {s for s in D if N[s] == s^i}
        P = {s for s in D if all(v <= i for e,v in head.items() if not e & ~s)
             and any(v == i and not e & ~(2*i-1) & ~s for e,v in head.items())}
        assert wins <= P and (i != 1 or wins == P)
        # For each rule, retain one extra bit: is the right side just
        # the left side minus its head? Propagate failures downwards.
        possible = {s for s in P if s not in edge or N[s] == s^i}
        old[i] = P
        new[i] = {s for s in possible if not any(not s & ~r for r in D-possible)}
        assert wins <= new[i]
        assert len(D)-2*len(wins) == len(rows)-2*len(column[i])

    def accepts(lists):
        for s in range(1,bound):
            use = [i for i in letters if i&s]
            if len(set().union(*(lists[i] for i in use))) < sum(need[i] for i in use):
                return False
        return True

    return accepts(old), accepts(new)


def run(generators):
    rows = {frozenset()}
    for gen in generators.split():
        rows |= {row|frozenset(gen) for row in rows}
    order = '123456'
    print('generators',generators)
    print('size',len(rows),'degrees',*(sum(i in r for r in rows) for i in order))
    print('given order passes necessary tests',*test(rows,order))
    counts = Counter(test(rows,p) for p in permutations(order))
    assert not counts[(False,True)]
    print('orders passing',counts[(True,False)]+counts[(True,True)],counts[(True,True)])


run('256 345 456 26 125 34 156 346')
run('15 45 256 456 156 36 2356 26')
