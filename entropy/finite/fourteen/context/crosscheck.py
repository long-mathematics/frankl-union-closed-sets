"""Second check of the capacity arithmetic via explicit integer feasibility.
Assumes the local inequalities from overlap.py. Does not import that program.
Run with Python 3.10+ and assertions enabled.
"""
import math
import itertools
from functools import cache

if not __debug__:
    raise SystemExit("Use Python without -O.")


@cache
def allocations(n, bins, low=0):
    if bins == 0:
        return [()]
    return [(a,)+rest for a in range(low, n//bins+1)
            for rest in allocations(n-a, bins-1, a)]


def rule_out(need, C, ell, b, strong):
    # Ground size 1, or only one maximal support.
    assert C < need
    if C < ell:
        return
    # Two maximal supports. u=2 has at most three nonempty members.
    for u in range(2, C//ell+1):
        if u == 2 and 3*b < need:
            continue
        assert 2*C-(u-1)*ell < need
    for u in range(3, C//ell+1):
        for v in range(ell, b+1):
            if (2**u-1)*v < need:
                continue
            f = C-v-(u-1)*ell
            if f < 0:
                continue
            R = need-v-u*ell
            for j in range(3, u+1):
                if R > j*f:
                    continue
                B = 2**(u-j)*v
                for h in range(j+1):
                    must = [i for i in range(2,min(h,j-2)+1)
                            for _ in range(math.comb(h,i))]
                    per_vertex = ell*sum(must)//max(1,h)
                    if per_vertex > f:
                        continue
                    A = max(sum(min(f-per_vertex, v*2**a) for a in row)
                            for row in allocations(u-j, h))
                    # Upper and lower bounds on total excess over 2 per
                    # residual row. A matched coatom instead reduces A by
                    # the same amount in the combined inequality.
                    low = sum(i-2 for i in must)*ell
                    high = j*f+A-2*R
                    if strong and u == j and j >= 4 and h >= 2:
                        matches = 3 if h == j == 4 else min(h-1,j-3)
                        if high < low+matches*max(0, A//h-ell):
                            continue
                    if high < low:
                        continue
                    # Test the graph constraints without eliminating H,
                    # the total weight of residual rows of size >= 3
                    # on maximal supports.
                    for H in range(high+1):
                        if strong and j >= 5:
                            pairs_needed = max(0, R-H-A)
                            if pairs_needed > B*(j//2+2*H//ell):
                                continue
                            if h and pairs_needed > f+B*(H//ell):
                                continue
                        raise AssertionError((need,C,ell,b,u,v,j,h,H))


for case in [(5,141,69,47,69,6,5,72,1224,17,(225,240),(231,244)),
             (4,110,54,66,50,7,3,28,289,6,(265,280),(269,284))]:
    d,a,z,base,imp,ell,s,L,G,imax,plain,refined = case
    for strong,cutoffs in enumerate([plain,refined]):
        # Only the smallest need at each fixed C needs to be ruled out.
        frontier = {}
        for m in range(1,max(cutoffs)):
            if m >= cutoffs[1-m%2]:
                continue
            for w in range(3,imax+1):
                t = (m-1)//2
                budget = a*t-z*m-base-25*max(w-4,0)
                if budget < 0:
                    continue
                assert budget < 4*imp
                C = (L*(t-(14-d)*ell)+s*budget-G)//L
                frontier[C] = min(m-t-w, frontier.get(C,m))
        for C,need in sorted(frontier.items()):
            rule_out(need,C,ell,2**d,strong)
        print("PASS", 6-d, cutoffs, "distinct capacities", len(frontier))
