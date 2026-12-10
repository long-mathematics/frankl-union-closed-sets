"""Rank inequalities from completing subsets of the given disjoint triples."""
from collections import Counter, defaultdict
from itertools import product
from math import comb


def add_orbit_rows(model, rank, triples, points=15):
    residual_ranks = range(3, points-1)
    profiles = {}
    for r0, r1, r2 in product(range(triples+1), repeat=3):
        r3 = triples-r0-r1-r2
        if r3 < 0:
            continue
        for outside in range(points-3*triples+1):
            a = r1 + 2*r2 + 3*r3 + outside
            if 0 < a < 3 or (a == 3 and r3 != 1):
                continue
            profiles[(r0, r1, r2, r3, outside)] = a

    def residual(p):
        return ("profile", *p)

    def marked(p):
        return ("mark-profile", *p)

    def count(p):
        a = profiles[p]
        if a == 0:
            # The empty set and the top each occur exactly once.
            return [rank.S(points)]
        return [marked(p)] + ([residual(p)] if a in residual_ranks else [])

    for a in range(3, points+1):
        layer = [p for p in profiles if profiles[p] == a]
        model.eq([(marked(p), 1) for p in layer] + [(rank.S(a), -1)], "marked-profile", a)
        if a in residual_ranks:
            model.eq([(residual(p), 1) for p in layer] + [(rank.F(a), -1)], "resid-profile", a)
            for j in range(4):
                u = a+3-j
                if u <= points:
                    model.eq([(residual(p), p[j]) for p in layer] + [(rank.k(a, 3, u), -1)],
                             "triple-type", a, j)

    containments = defaultdict(Counter)
    unions = defaultdict(Counter)
    for p, a in profiles.items():
        r0, r1, r2, r3, outside = p
        for s0, s1, s2 in product(range(r0+1), range(r1+1), range(r2+1)):
            filled = s0+s1+s2
            q = (r0-s0, r1-s1, r2-s2, r3+filled, outside)
            b = profiles[q]
            ways = comb(r0,s0)*comb(r1,s1)*comb(r2,s2)
            if filled:
                # A preimage recovers s0 empty blocks, s1 singleton blocks,
                # and s2 pair blocks among the q3 complete triples.
                inverse = comb(q[3],s0)*comb(q[3]-s0,s1)*comb(q[3]-s0-s1,s2)*3**(s1+s2)
                model.add([(x,ways) for x in count(p)] + [(x,-inverse) for x in count(q)],
                          "shadow", *p, s0, s1, s2)
            if a not in residual_ranks:
                continue
            if filled:
                containments[a,b][residual(p)] += ways
            for h in range(r3+1):
                k = h+filled
                if k:
                    unions[a,k,b][residual(p)] += ways*comb(r3,h)

    def partners(a, b, u):
        return [(rank.W(a,b,u), -1)] + ([(rank.k(a,b,u), -1)] if b in residual_ranks else [])

    for (a,b), terms in containments.items():
        model.add(list(terms.items()) + partners(a,b,b), "completion", a,b)
    for (a,k,u), terms in unions.items():
        model.add(list(terms.items()) + partners(a,3*k,u), "union-traces", a,k,u)
