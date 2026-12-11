"""Integer positive-part bounds for triples and four exceptions (Python 3.10+)."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb

LABELS = ("abc", "abc cde", "abc abd", "abc cde efg", "abc abd cef",
          "abc cde efg ghi", "abc abd cef fgh")
NAMES = ("P1", "P2", "D2", "P3", "D3", "P4", "D4")
EDGES = [tuple(sum(1 << (ord(x)-97) for x in s) for s in row.split()) for row in LABELS]
TOP = [max(e).bit_length() for e in EDGES]


def joins(edges):
    family = {0}
    for edge in edges:
        family |= {x | edge for x in family}
    return family


BASE = [joins(edges) for edges in EDGES]


def allowed(i, k):
    edges = EDGES[i]
    # Each singleton e-intersection unavailable among internal generators
    # must be supplied by a distinct exceptional generator.
    needs = []
    for e in edges:
        required = e
        for f in edges:
            if (e & f).bit_count() == 1:
                required &= ~(e & f)
        needs.append(required)
    masks = []
    for t in range(1 << TOP[i]):
        # Four different nonempty irredundant trace masks are needed on a
        # non-isolated component. On <=2 points there are at most two.
        if i and t.bit_count() < (0, 1, 2, 3, 3)[k]:
            continue
        if all((need & ~t).bit_count() <= 4-k for need in needs):
            masks.append(t)
    return masks


@cache
def translations(i, k):
    return [tuple({x | t for x in BASE[i]}) for t in allowed(i,k)]


def histogram(values):
    return tuple(sorted(Counter(values).items()))


def envelope(i, k, scores):
    # Upper envelope of all tails, a subprobability after dividing by |base|.
    tails = Counter()
    for translated in translations(i,k):
        values = sorted((scores[x] for x in translated), reverse=True)
        for j,s in enumerate(values):
            tails[s] = max(tails[s], j+1)
    counts = []
    running = 0
    for s,n in sorted(tails.items(), reverse=True):
        if n > running:
            counts.append((s,n-running))
            running = n
    return tuple(counts)


@cache
def local(i, shared, private):
    n = TOP[i]
    degrees = [sum(bool(e & (1 << v)) for e in EDGES[i]) for v in range(n)]
    w = [shared if g==2 else private for g in degrees]
    scores = [sum(-u if x & (1 << v) else u for v,u in enumerate(w))
              for x in range(1 << n)]
    h = histogram(scores[x] for x in BASE[i])
    return (h,) + tuple(envelope(i,k,scores) for k in range(1,5))


def convolve(g,h):
    out = Counter()
    for x,n in g:
        for y,m in h:
            out[x+y] += n*m
    return tuple(out.items())


@cache
def product_histogram(parts, k):
    if not parts:
        return ((0,1),)
    return convolve(product_histogram(parts[:-1],k), local(*parts[-1])[k])


@cache
def isolated_polynomial(case, selection, weight):
    if case == "none":
        return ((0,1),)
    size = selection.bit_count()
    if case == "zero":
        size -= bool(selection & 1)
    elif case == "duplicate":
        size -= (selection & 3) == 3
    else:
        raise ValueError("invalid isolated triple case")
    values = [-3*weight]
    if size < 3:
        values.append((3-2*size)*weight)
    return histogram(values)


def upper_at_size(hist, minimum, maximum):
    """Best score of any submultiset with cardinality in [minimum, maximum]."""
    if minimum > maximum or sum(hist.values()) < minimum:
        return None
    count = score = 0
    for v, available in sorted(hist.items(), reverse=True):
        target = maximum if v > 0 else minimum
        take = min(available, max(0, target-count))
        count += take
        score += take*v
    return score


SIZE_MINIMUM = (11,79,121,425,473,3533,6345)


def excludes(big, case, prices):
    has_isolated = case != "none"
    types = ((0,) if has_isolated else ()) + big
    parts = tuple((i,*prices[i]) for i in types)
    other_parts = tuple((i,*prices[i]) for i in big)
    base = product_histogram(parts,0)
    volume = sum(c for _,c in base)
    # All scanned configurations have a point occurring in two triple generators.
    generators = 4 + sum(len(EDGES[i]) for i in types)
    maximum = min(16*volume, (1 << (generators-1))-1)
    minimum = max(volume, max(SIZE_MINIMUM[i] for i in types))
    for i in types:
        d = max(sum(bool(x & (1<<v)) for x in BASE[i]) for v in range(TOP[i]))
        minimum = max(minimum, 2*d*(volume//len(BASE[i]))+1)
    if minimum > maximum:
        return True
    base_score = sum(s*c for s,c in base)
    price = 0
    for i,shared,private in parts:
        for v in range(TOP[i]):
            repeats = sum(bool(e & (1 << v)) for e in EDGES[i])
            price += shared if repeats == 2 else private
    additional = Counter()
    for selection in range(1,16):
        k = selection.bit_count()
        left = product_histogram(other_parts,k)
        right = isolated_polynomial(case,selection,prices[0][1])
        for x,a in left:
            for y,b in right:
                additional[x+y] += a*b
    surplus = upper_at_size(additional, minimum-volume, maximum-volume)
    return surplus is None or base_score + surplus < price


def price_lists():
    # Each row sets shared-point, private-point and isolated-point weights.
    return [tuple((shared,private) if i else (0,isolated) for i in range(7))
              for shared,private,isolated in ((1,1,1),(1,0,0),(1,0,1),(2,1,1),(3,1,1))]


def sanity_checks():
    # Compare the selection bound against every submultiset in two
    # small examples, including negative optimum and incompatible sizes.
    for sample in ((-5,-4,-2),(-4,0,2,2,4)):
        for a in range(len(sample)+2):
            for b in range(a,len(sample)+2):
                sums = [sum(subset) for k in range(a,b+1) for subset in combinations(sample,k)]
                assert upper_at_size(Counter(sample),a,b) == (max(sums) if sums else None)
    for i in range(2,7):
        for k in range(1,5):
            scores = [TOP[i]-2*x.bit_count() for x in range(1 << TOP[i])]
            largest = sorted((s for s,c in envelope(i,k,scores) for _ in range(c)),reverse=True)
            for translated in translations(i,k):
                actual = sorted((scores[x] for x in translated),reverse=True)
                assert len(actual)<=len(largest) and all(a<=b for a,b in zip(actual,largest))


def main():
    sanity_checks()
    prices = price_lists()
    # P2 is exhausted by two_connected.py. The five other non-isolated
    # types are D2, P3, D3, P4 and D4. At most one P1 can occur.
    checked = 0
    selected = [0]*len(prices)
    for r in range(1,6):
        subtotal = 0
        for big in combinations_with_replacement(range(2,7),r):
            for case in ("none","zero","duplicate"):
                witness = next((j for j,p in enumerate(prices) if excludes(big,case,p)),None)
                assert witness is not None, (big,case)
                selected[witness] += 1
                subtotal += 1
        assert subtotal == 3*comb(r+4,4)
        checked += subtotal
        print(f"{r} non-isolated components: {subtotal} configurations excluded")
    print("First successful price, counts:", selected)
    print("PASS: all", checked, "configurations excluded")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    main()
