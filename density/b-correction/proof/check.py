"""Exact checks for the section lemma and the two unrestricted coordinates."""
from fractions import Fraction
from itertools import combinations


def edge_max(k):
    return sum(i.bit_count() for i in range(k))


def statistics(a, n):
    k = len(a)
    e = sum((x ^ (1 << i)) in a for x in a for i in range(n)) // 2
    beta = [sum(1 if x & (1 << i) else -1 for x in a) for i in range(n)]
    b = sum(map(abs, beta))
    return k, 2*(edge_max(k)-e), b, beta


def section(a, i, bit):
    low = (1 << i)-1
    return {(x & low) | ((x >> (i+1)) << i)
            for x in a if (x >> i) & 1 == bit}


def splitting_step(a, n, i):
    k, delta, b, _ = statistics(a, n)
    side = 1 << (n-1)
    c, d = sorted([section(a, i, 0), section(a, i, 1)], key=len)
    x, dx, bx, beta0 = statistics(c, n-1)
    y, dy, by, beta1 = statistics(d, n-1)
    losses = [abs(p)+abs(q)-abs(p+q) for p, q in zip(beta0, beta1)]
    corr = 2*(edge_max(k)-edge_max(x)-edge_max(y)-len(c & d))
    child = dx+bx-min(x, side-x) + dy+by-min(y, side-y)
    exact = corr + y-x - sum(losses) - max(0,2*y-side)
    assert delta+b-k == child+exact
    if not any(losses):
        assert exact >= min(y-x, side-k)
    if y-x <= side//2 and sum(v>0 for v in losses) <= 1:
        assert exact >= len(c ^ d)-sum(losses) >= 0


def run():
    n = 5
    period = 0b00111
    reps = [x for x in range(1 << n) if x < (x ^ period)]
    count = small = equal = unequal_equal = 0
    for k in range(9):
        for selected in combinations(reps, k):
            a = set(selected) | {x ^ period for x in selected}
            size, delta, b, beta = statistics(a, n)
            assert delta+b >= size
            count += 1
            small += 0 < b < size
            equal += delta+b == size
            unequal_equal += 0 < b < size and delta+b == size
            i = min((3,4), key=lambda j: abs(beta[j]))
            splitting_step(a, n, i)
    print(f"Five bits, invariant under flipping 0,1,2, size <=16: {count}")
    print(f"Strict intermediate imbalance 0<b<k: {small}")
    print(f"Equality overall: {equal}; equality with 0<b<k: {unequal_equal}")

    for n in range(1, 12):
        for k in range((1 << n)//3+1, (1 << (n-1))+1):
            c = Fraction(k, 1 << n)
            influence = Fraction(n*k-2*edge_max(k), 1 << (n-1))
            expected_equal = any(c == Fraction(1,3) + Fraction(1,6*4**r)
                                 for r in range(n+1))
            assert (influence+2*c == 2) == expected_equal
    print("Dyadic equality criterion verified through denominator 2048.")
    for n in range(2, 11):
        # A single isolated vertex decreases the lex deficit and imbalance
        # by the asserted amount. Verify the lex increment at all sizes.
        for k in range(1, 1 << (n-1)):
            assert edge_max(k)-edge_max(k-1) == (k-1).bit_count()
    print("Lex single-row increments verified through dimension 10.")

    # The folded quotient argument applies to any collection in which a
    # subcollection sums to the all-bits translation. It suffices to test
    # collections whose own sum is all-bits, since extra costs are positive.
    n = 3
    counted = 0
    for subset in range(1 << ((1 << n)-1)):
        vectors = [v for v in range(1, 1 << n) if subset & (1 << (v-1))]
        total = 0
        for v in vectors:
            total ^= v
        if total != (1 << n)-1:
            continue
        for mask in range(1 << (1 << n)):
            a = {x for x in range(1 << n) if mask & (1 << x)}
            size, deficit, _, _ = statistics(a, n)
            if size <= 1 << (n-1):
                cross = sum(sum((x ^ v) not in a for x in a) for v in vectors)
                assert cross >= sum((x ^ total) not in a for x in a)
                assert deficit+cross >= size
                counted += 1
    print(f"Three-bit quotient sets and extra-vector collections with full XOR: {counted}")


if __name__ == "__main__":
    run()
