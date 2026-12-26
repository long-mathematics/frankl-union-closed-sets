"""Check the 3/50 density certificate using exact arithmetic. Python 3.10+."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json

N = 512
L = Q(4, 3)
P = Q(5759, 96000)


def require(test):
    if not test:
        raise ValueError("invalid certificate")


@cache
def edges(m):
    return sum(i.bit_count() for i in range(m))


@cache
def profile(x, depth):
    """Lower boundary profile, interpolated linearly between grid points."""
    x = min(x, 1 - x)
    if depth == 0:
        return min(2*x, 1 - x)
    return x + profile(2*x, depth - 1) / 2


@cache
def grid(depth):
    m = 2**depth
    return sorted({(i + t)/m for i in range(m)
                   for t in (Q(0), Q(1, 3), Q(1, 2), Q(2, 3), Q(1))})


def ratio(lo, depth):
    # For z <= 1-lo, psi(z) >= c*z. Check all ends of linear pieces.
    limit = 1 - lo
    points = [t for t in grid(depth) if 0 < t < limit] + [limit]
    return min(Q(1), min(profile(z, depth)/z for z in points))


@cache
def uncut(a, j):
    return (a + Q(2*edges(j), j) - 2)/j


def coefficients(a, c, weights, H):
    """Average the cut inequalities. C and D are cumulative sums of
    the probabilities of the cuts and of those probabilities divided
    by the cut index, respectively.
    """
    total = sum(weights.values())
    k = max(weights)
    C, D = [Q(0)], [Q(0)]
    for ell in range(1, k + 1):
        p = Q(weights.get(ell, 0), total)
        C.append(C[-1] + p)
        D.append(D[-1] + p/ell)
    A = [None]
    for j in range(1, N + 1):
        if j >= 2*k:
            A.append(uncut(a, j))
            continue
        # Average of min(1, max(0, 2-j/ell)).
        h, u = (j - 1)//2, min(j - 1, k)
        tau = 1 - C[u] + 2*(C[u] - C[h]) - j*(D[u] - D[h])
        r = min(j, k)
        cost = C[r]/j + D[-1] - D[r]  # average of 1/max(j,ell)
        A.append((a + (1 - c*tau)*Q(2*edges(j), j))/j - 2*cost)
    # For j > 512 use (a + log2(j) - 2)/j at 512.
    M = max([Q(0), (a + 9 - 2)/N] + A[H+1:])
    A[H+1] = M
    terms = [(A[j] - A[j+1], C[min(j, k)]/(j*(j+1))) for j in range(1, H+1)]
    return M, terms


def bound_leaf(a, c, H, knots, slack, low, high, leaf):
    require(len(leaf) >= 3 and len(leaf) % 2 == 1)
    require(all(type(x) is int and x > 0 for x in leaf[1:]))
    w = dict(zip(leaf[1::2], leaf[2::2]))
    require(max(w) <= N and 2*len(w) + 1 == len(leaf))
    M, terms = coefficients(a, c, w, H)
    # At the end of step i, best[s] is the maximum for the first
    # i+1 arguments with their final argument at most knots[s].
    best = [Q(0)]*len(knots)
    for i, (b, e) in enumerate(terms):
        new = []
        run = None
        for s, z in enumerate(knots):
            if low[i] <= s <= high[i] and best[s] is not None:
                val = best[s] + b*z - e*slack[s]
                if run is None or val > run:
                    run = val
            new.append(run)
        best = new
    require(best[-1] is not None)
    return M*knots[-1] + best[-1]


def interval(a, lo, hi, depth, H, tree):
    # "lo" bounds every inherited shadow from below.
    # "hi" bounds the section shadow from above.
    require(0 <= lo <= Q(1, 3) and 0 < hi <= Q(1, 3))
    require(type(depth) is int and 0 <= depth <= 10)
    require(type(H) is int and 0 < H < N)
    knots = [t for t in grid(depth) if t < hi] + [hi]
    slack = [profile(z, depth) - 2*z for z in knots]
    require(min(slack) >= 0)
    c = ratio(lo, depth)

    def visit(node, low, high):
        if node[0] == 0:
            yield bound_leaf(a, c, H, knots, slack, low, high, node)
        else:
            j, s, left, right = node
            require(type(j) is int and type(s) is int)
            require(1 <= j <= H and low[j-1] < s < high[j-1])
            # On the left z_j <= knots[s], on the right z_j >= knots[s].
            yield from visit(left, low, [min(r, s) for r in high[:j]] + high[j:])
            yield from visit(right, low[:j-1] + [max(l, s) for l in low[j-1:]], high)

    return list(visit(tree, [0]*H, [len(knots)-1]*H))


def table(a, cap, start, end, rows):
    # The first row covers every kappa <= its right endpoint by the
    # external guarantee "start". Later rows use the previous endpoint.
    lo = Q(start)
    values = []
    require(len(rows) > 0)
    for right, depth, H, tree in rows:
        require(type(right) is str)
        hi = Q(right)
        require(not values or lo < hi)
        values.extend(interval(a, lo, hi, depth, H, tree))
        lo = hi
    require(lo == end)
    top = max(values)
    ceiling = -((-top*10**9)//1)
    print(f"{a}  {cap}  {len(rows)} ranges  {len(values)} leaves  <= {ceiling}/10^9")
    require(top <= cap)


def partitions(n, start=1):
    """All nondecreasing strings of positive parts with sum at most n."""
    yield ()
    for j in range(start, n + 1):
        for tail in partitions(n - j, j):
            yield (j,) + tail


def six_bits():
    """The exceptional first section at n=7. Counts here are unnormalized."""
    boundary = [6*z - 2*edges(z) for z in range(65)]
    count = 0
    for tail in partitions(20):
        sizes = (1,) + tail
        k = sum(sizes)
        c = min(Q(1), min(Q(boundary[z], z) for z in range(1, 65 - k)))
        # Apply the cut directly. For sorted class sizes, the cost
        # telescopes against successive increments of the boundary.
        for ell in range(1, 6):
            z, bound = 0, Q(0)
            for j in sizes:
                tau = min(Q(1), max(Q(0), 2 - Q(j, ell)))
                bound += (1 - c*tau)*Q(2*edges(j), j)
                bound -= Q(boundary[z+j] - boundary[z], max(j, ell))
                z += j
            # Each row contributes an even integer to the sign sum.
            if 2*(bound//2) + L*len(sizes) <= Q(2, 3):
                break
        else:
            raise ValueError(sizes)
        count += 1
    print(f"First section on six bits: {count} partitions, score <= 2/3")


def main():
    path = Path(__file__).with_name("certificate.json.gz")
    rows = json.loads(gzip.decompress(path.read_bytes()))
    A, B, C = Q(67, 2000), Q(1, 100), Q(139, 1000)
    D, E, G = Q(7, 1000), Q(63, 500), Q(11, 400)
    u, p, r = Q(1, 3), Q(7, 24), Q(3, 10)
    specs = [(L, A, 0, u), (L-1, B, 0, u), (L+1, C, 0, u),
             (L-1, D, p, u), (L+1, E, 0, r), (L, G, r, p)]
    require(len(specs) == len(rows))
    for spec, pieces in zip(specs, rows):
        table(*spec, pieces)
    overhead = A/2 + (L + 1)/48
    for x, y, z in [(D, A, C), (B, A, E), (B, G, C)]:
        result = (overhead + x/4 + y/8 + z/16)/L
        print("Density <=", result)
        require(result <= P < Q(3, 50))
    six_bits()
    require(7 - 1 + L + Q(2, 3) + Q(2, 3) + Q(4, 3) < L*P*128)
    require(8 - 1 + L + 128*A + 64*B + Q(5, 3) + 2*L + L+1 < L*P*256)
    n = 16
    loss = (4*n + L - 20 + sum((L + t - 5)*(2**(n-t) % 3)
                              for t in range(5, n-1)))/(3*L)
    bound = P*2**n - loss
    for parity in (1, 0):
        cap = bound - (1 - parity)*(n-1)/L
        print("n=16, parity", parity, "maximum allowed", 2*((cap - parity)//2) + parity)


if __name__ == "__main__":
    main()
