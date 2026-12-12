"""Replay of the directional determinant bound. Python 3.10+."""
from fractions import Fraction as Q
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions for the checks")


def alpha(r):
    return sum((Q(1, 1+j.bit_count()) for j in range(r)), Q(0))


def cube_check(n):
    # All labelled vertex subsets in the n-cube. Compute forest size
    # directly by finding connected components, without shifts.
    N = 1 << n
    scale = lcm(*range(1,n+1))
    weights = [int(scale*alpha(j)) for j in range(1+N//2)]
    pairs = [sum(1 << v for v in range(N) if not v&i)
             for i in (1 << j for j in range(n))]
    adj = [sum(1 << (v ^ (1 << j)) for j in range(n)) for v in range(N)]
    for mask in range(1 << N):
        r = [((mask >> (1 << j)) & mask & low).bit_count()
             for j,low in enumerate(pairs)]
        unseen = mask
        rank = mask.bit_count()
        while unseen:
            rank -= 1
            todo = unseen & -unseen
            while todo:
                bit = todo & -todo
                unseen ^= bit
                todo = (todo ^ bit) | (unseen & adj[bit.bit_length()-1])
        assert scale*rank >= sum(weights[t] for t in r)
    print("forest rank:",1 << N,"vertex subsets of the",n,"cube")


def cutoff(m,n,r):
    # Raise to the common denominator before comparing integers.
    e = n*alpha(r)
    a,b = e.numerator,e.denominator
    upper = max(j for j in range(n*m+1) if 4**j <= m**m)
    allowed = [j for j in range(upper+1)
               if 4**(j*b) * (n*m)**(2*a) <=
               m**(m*b) * (4*j*(n*m-j))**a]
    result = max(allowed)
    print(f"m={m} n={n} r>={r}: n alpha(r)={e}, total <= {result}, "
          f"gap >= {n*(m//2+1)-result}")
    return result


cube_check(4)
assert alpha(5) == Q(17,6)
for r in (1,5,6,7,8):
    value = cutoff(245,15,r)
    if r == 5:
        assert value == 964
