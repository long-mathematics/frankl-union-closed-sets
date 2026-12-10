"""Necessary profile inequalities from the largest member disjoint from each triple."""
from collections import Counter
from itertools import product
from math import comb


def block_words(p):
    """Number of traces on ordered triples with the specified counts at ranks 0..3."""
    remaining = sum(p)
    choices = 1
    for h, count in enumerate(p):
        choices *= comb(remaining, count) * comb(3, h)**count
        remaining -= count
    return choices


def audit_words():
    """Independently build the labelled trace histogram one three-bit mask at a time."""
    words = Counter({(0, 0, 0, 0): 1})
    for blocks in range(7):
        for p, count in words.items():
            if sum(p) != blocks or block_words(p) != count:
                raise ValueError("Incorrect profile multiplicity")
        extended = Counter()
        for p, count in words.items():
            for mask in range(8):
                new = list(p)
                new[mask.bit_count()] += 1
                extended[tuple(new)] += count
        words = extended


def build(fixed, n, j):
    if not 17 <= n <= 21 or not 2 <= j <= n//3:
        raise ValueError("Unexpected ground or triple count")
    exterior = n-3*j
    other_vertices = 3*(j-1)
    profiles = {}
    for p0, p1, p2 in product(range(j+1), repeat=3):
        p3 = j-p0-p1-p2
        if p3 < 0:
            continue
        for b in range(exterior+1):
            a = p1+2*p2+3*p3+b
            if a >= 3 and (a != 3 or p3 == 1):
                profiles[p0, p1, p2, p3, b] = a

    def population(key):
        if key not in profiles:
            return []
        variables = [("mark-profile", *key)]
        if profiles[key] <= n-2:
            variables.append(("profile", *key))
        return variables

    rows = fixed.rank.Rows()
    one_missing_point = (0, 0, 1, j-1, exterior)
    for key in profiles:
        if key[3] != j and key != one_missing_point:
            rows.add([(("mark-profile", *key), 1)], "isolated-mark", *key)

    # A largest disjoint member contains all j-1 other triples.
    for r in range(3, other_vertices):
        rows.add([(("cube", r), 1)], "base-rank", r)
    for s in range(exterior+1):
        for h in range(4):
            counts = [0, 0, 0, j-1]
            counts[h] += 1
            key = (*counts, s)
            multiplicity = j if h == 3 else 1
            terms = [(("cube", other_vertices+s), comb(3, h))]
            terms.extend((v, -multiplicity) for v in population(key))
            rows.add(terms, "typed-cube", s, h)

    missing = [p for p in profiles if p[0]]
    # Every nonempty member avoiding T is contained in its largest disjoint member.
    for key in missing:
        p0, p1, p2, p3, b = key
        ways = block_words((p0-1, p1, p2, p3))
        terms = [(v, p0) for v in population(key)]
        terms.extend((("cube", other_vertices+s), -ways*comb(s,b)) for s in range(b, exterior+1))
        rows.add(terms, "typed-avoid", *key)
    caps = fixed.caps(n, j)
    for a in range(3, n-2):
        terms = [(v, key[0]) for key in missing if profiles[key] == a for v in population(key)]
        for s in range(exterior+1):
            r = other_vertices+s
            if a <= r:
                cap = caps[a][r] if a in caps else comb(r, a)
                terms.append((("cube", r), -cap))
        rows.add(terms, "base-cap", a)

    omit = max(14, (22*(n-3)+30+22)//23)
    rows.add([(v, -key[0]) for key in missing for v in population(key)],
             "disjoint-total", bb=-j*(2*omit+1))
    return rows
