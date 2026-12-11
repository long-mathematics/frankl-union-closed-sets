"""Exact scalar and imbalance checks; no enumeration of Boolean functions."""
from fractions import Fraction as Q


def edge_profile(n):
    edges = [0]
    for t in range(1 << n):
        edges.append(edges[-1] + t.bit_count())
    return edges


def excess(n, k, edges):
    size = 1 << n
    return Q((n+1)*k-2*edges[k], size//2) - Q(8*k*(size-k), size**2)


def eight_candidates():
    n, size, half = 8, 256, 128
    edges = edge_profile(n)
    def twice_cap(s):
        return 2*edges[s]-min(s,size-s)
    out = {}
    for k in range(1,half+1):
        # Multiply the combined inequality by half^2. A positive gap
        # must be at least (one or two)/half by the parity of the counts.
        step = 1 if k%2 else 2
        ceiling = (n-6)*excess(n,k,edges)*half**2 - (2*n-6)*step*half
        if ceiling < 0:
            continue
        costs = {}
        for d in range(k%2,k+1,2):
            twice_w = twice_cap(k+d)+twice_cap(k-d)-2*twice_cap(k)
            assert twice_w%2 == 0
            price = (2*n-8)*d*(half-d)+(2*d-twice_w//2)*half
            assert price >= 0
            if price <= ceiling:
                costs[d] = price
        def collect(pattern, start, budget):
            if len(pattern) == n:
                if sum(pattern)<k:  # larger total imbalance is settled by Harper
                    positive = tuple(d for d in pattern if d)
                    out.setdefault(positive, []).append(k)
                return
            for d, cost in costs.items():
                if d>=start and cost<=budget:
                    collect(pattern+(d,), d, budget-cost)
        collect((),0,ceiling)
    return out


def main():
    edges = edge_profile(7)
    values = [excess(7,k,edges) for k in range(65)]
    for label, sizes in (("all", range(65)), ("even", range(0,65,2))):
        best = max(values[k] for k in sizes)
        print(f"Seven-cube scalar maximum ({label} sizes): {best} at {[k for k in sizes if values[k]==best]}")
    assert max(values) == Q(441,2048) < Q(2,9)
    assert max(values[::2]) == Q(105,512) < Q(5,24)
    penalty = lambda d: 6*Q(d*(64-d),64**2)
    assert 7*penalty(1) > Q(2,9) and 2*penalty(2) > Q(2,9)
    assert penalty(4) > Q(2,9) and values[62] < penalty(62)
    assert penalty(2)+Q(2,64) > Q(5,24)
    print("All seven-cube strictness margins passed.")
    table = eight_candidates()
    assert set(table)=={(),(2,)} and len(table[()])==58 and len(table[(2,)])==40
    for pattern, sizes in table.items():
        print(f"Eight-cube scalar candidates, nonzero imbalances {pattern}: {len(sizes)} sizes")
        print(*sizes)


if __name__ == "__main__":
    main()
