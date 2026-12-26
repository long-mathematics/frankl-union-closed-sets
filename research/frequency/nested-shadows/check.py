"""Exact certificate for Frankl's conjecture at cube density 1/20.

Python 3.10 or later. No numerical packages or optimizers required.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import accumulate
from pathlib import Path
import gzip
import json

GRID = 12288
LAST = 512
SCALE = 10**13
DUAL = 10**12
TARGET = Q(1, 20)


def check(condition, message="invalid data"):
    if not condition:
        raise ValueError(message)


def ceil(x):
    return -(-x // 1)


def integer(x, low=0, high=None):
    check(type(x) is int and x >= low and (high is None or x <= high))
    return x


@cache
def edges(j):
    return sum(i.bit_count() for i in range(j))


def profile(t, m, depth):
    """m times the piecewise linear lower bound psi_depth(t/m)."""
    x = min(t, m-t)
    if depth == 0:
        return min(2*x, m-x)
    check(m % 2 == 0)
    return x + profile(x, m//2, depth-1)


@cache
def grid(depth):
    unit = 6 * 2**depth
    check(GRID % unit == 0)
    return [i*(GRID//unit) for i in range(unit+1) if i % 6 in (0, 2, 3, 4)]


@cache
def ratio(lower, depth=6):
    end = GRID - lower
    knots = [t for t in grid(depth) if 0 < t < end] + [end]
    return min([Q(1)] + [Q(profile(t, GRID, depth), t) for t in knots])


def stability():
    """Lower bounds in units of 1/(m*s), with two face splittings."""
    m, s = 384, 1024
    check(m % (6*2**4) == 0)
    values = [s*profile(i, m, 4) for i in range(m+1)]
    base = [min(a, b) for a, b in zip(values, values[1:])]
    bounds = None
    boxes = 0
    for step in (1, 2):
        rows = []
        for i in range(m//2):
            numerator = 4*s*min(i*(m-i), (i+1)*(m-i-1))
            row = []
            for j in range(i+1):
                def face(t):
                    t = max(0, min(t, m-1))
                    if bounds is None:
                        return base[t]
                    return bounds[t][min(t, m-1-t, 2*j+1)]

                zero = min(face(i+j), face(i+j+1))
                one = min(face(i-j-1), face(i-j))
                lower = max(base[i], numerator//(m+2*(j+1)), s*j + (zero+one)//2)
                if step == 2 and m//4 <= i < m//3 and i-j+1 > m//12:
                    check(3*(lower-2*s*(i+1)) >= s*(i-j+1), "stability")
                    boxes += 1
                row.append(lower if j == 0 else min(row[-1], lower))
            rows.append(row)
        bounds = rows + rows[::-1]
    print("Downset stability at slope 1/3,", boxes, "boxes")


@cache
def base_coefficients(a, u):
    # The coefficient without truncation. Round up on a fixed integer grid.
    return [0] + [ceil(SCALE*(a-2+(1+u)*Q(2*edges(j), j))/j)
                  for j in range(1, LAST+1)]


def correction(c, ell, q, j):
    """Change from the untruncated coefficient, rounded up."""
    tau = max(Q(0), min(Q(1), 2-Q(j, ell)))
    penalty = Q(0)
    if q:
        tau *= min(Q(1), Q(q, j))
        penalty = max(Q(0), min(Q(1, 3*q), Q(1, j)-Q(1, ell)))
    delta = Q(2, j)-Q(2, max(j, ell))-c*tau*Q(2*edges(j), j*j)-penalty
    return ceil(SCALE*delta)


def interval(a, u, left, right, limit, depth, tree):
    integer(limit, 1, LAST-1)
    integer(depth, 0, 10)
    knots = [t for t in grid(depth) if t < right] + [right]
    size = len(knots)
    slack = [profile(t, GRID, depth)-2*t for t in knots]
    check(min(slack) >= 0)
    c = ratio(left, depth)
    base = base_coefficients(a, u)
    tail = ceil(SCALE*(a+9*(1+u)-2)/LAST)

    @cache
    def change(ell, q):
        # The correction is zero when j >= 2*ell.
        return [correction(c, ell, q, j) for j in range(1, min(LAST+1, 2*ell))]

    def leaf(node, low, high):
        check(len(node) >= 4 and len(node) % 3 == 1)
        weights = list(zip(node[1::3], node[2::3], node[3::3]))
        for ell, q, w in weights:
            integer(ell, 1, LAST)
            integer(q)
            check(q == 0 or (2 <= ell <= q))
            integer(w, 1)
        total = sum(w for ell, q, w in weights)
        coef = [t*total for t in base]
        fee = [0]*(limit+1)
        for ell, q, w in weights:
            for j, value in enumerate(change(ell, q), 1):
                coef[j] += w*value
            for j in range(ell, min(limit+1, q or limit+1)):
                fee[j] += w
        price = max(0, total*tail, max(coef[limit+1:]))
        coef[limit+1] = price

        # Prefix maxima. The previous vector contains the best sum with
        # last argument at most the corresponding knot. All states at or
        # above the previous lower bound are reachable.
        previous = [0]*size
        for j in range(1, limit+1):
            slope = coef[j]-coef[j+1]
            cost = SCALE*fee[j]//(j*(j+1))  # subtracted, so round down
            start, end = low[j-1], high[j-1]
            check(start <= end)
            values = [previous[i] + slope*knots[i] - cost*slack[i]
                      for i in range(start, end+1)]
            row = list(accumulate(values, max))
            previous = [None]*start + row + [row[-1]]*(size-1-end)
        return Q(price*right + previous[-1], SCALE*GRID*total)

    def visit(node, low, high):
        integer(node[0], 0, limit)
        if not node[0]:
            yield leaf(node, low, high)
            return
        j, s, less, more = node
        integer(s, low[j-1]+1, high[j-1]-1)
        upper = [min(q, s) for q in high[:j]] + high[j:]
        lower = low[:j-1] + [max(q, s) for q in low[j-1:]]
        yield from visit(less, low, upper)
        yield from visit(more, lower, high)

    return list(visit(tree, [0]*limit, [size-1]*limit))


def score_table(record):
    a, u, high, cap, rows = record
    a = Q(integer(a, 0, 3*300000), 300000)
    u = Q(integer(u, 0, 300000), 300000)
    cap = Q(integer(cap), 10**6)
    left, top, count = 0, Q(0), 0
    for right, limit, depth, tree in rows:
        integer(right, left+1, GRID//3)
        values = interval(a, u, left, right, limit, depth, tree)
        top = max(top, max(values))
        count += len(values)
        left = right
    check(left == integer(high, 1, GRID//3) and top <= cap, "section score")
    print(f"a={a}, u={u}, h={Q(high, GRID)}, {count} leaves, "
          f"score <= {ceil(top*10**9)}/10^9 <= {cap}", flush=True)
    return a, u, high, cap


def unit_classes(k, d):
    # If the ideal has k generators on d bits, its support has size >= r.
    r = (k-1).bit_length()
    capacity = d-r+1
    return 1 + (r+capacity-1)//capacity


def discrete(d, a, first):
    """Unnormalized upper bound using the untruncated cut (ell=1)."""
    kmax = (1 << d)//3
    boundary = [d*k-2*edges(k) for k in range(kmax+1)]
    required = [0] + [unit_classes(k, d) if first else 1 for k in range(1, kmax+1)]
    answers = [] if first else [Q(0)]
    for m in sorted(set(required[1:])):
        best = [None]*(kmax+1)
        best[m] = m*a-boundary[m]
        # Nondecreasing parts. Within a fixed part size, ascending k permits
        # repeats. The first m parts have already been charged.
        for j in range(1, kmax-m+1):
            value = a+Q(2*edges(j), j)
            for k in range(m+j, kmax+1):
                if best[k-j] is None:
                    continue
                trial = best[k-j] + value - Q(boundary[k]-boundary[k-j], j)
                if best[k] is None or trial > best[k]:
                    best[k] = trial
        answers.extend(best[k] for k in range(1, kmax+1) if required[k] == m)
    return max(answers)


def small_dimensions():
    for n in (7, 8, 9):
        contributions = [discrete(n-t, Q(1 if t == 1 else t-2), t == 1)
                         for t in range(1, n-1)]
        total = n + sum(contributions)
        print(f"n={n} total <= {total}, density <= {total/(1 << n)}")
        check(total < TARGET * (1 << n))


@cache
def sign_table(d):
    """T before normalization, for each number of rows on at most six bits."""
    check(2 <= d <= 6)
    size = 1 << d
    cap = size//3
    boundary = [d*k-2*edges(k) for k in range(size+1)]
    ratios = [Q(1)] + list(accumulate((Q(boundary[k], k) for k in range(1, size+1)), min))
    best = [0] + [None]*cap

    def visit(rows, k, last, gain, fee, cost):
        c = min(Q(1), ratios[size-k])
        upper = min(gain-c*charge-price for charge, price in zip(fee, cost))
        parity = rows*d % 2
        value = 2*((upper-parity)//2)+parity
        if best[rows] is None or value > best[rows]:
            best[rows] = value
        for j in range(last, cap-k+1):
            r = Q(2*edges(j), j)
            delta = boundary[k+j]-boundary[k]
            charges, costs = [], []
            for ell in range(1, 9):
                tau = max(Q(0), min(Q(1), 2-Q(j, ell)))
                charges.append(fee[ell-1]+tau*r)
                costs.append(cost[ell-1]+Q(delta, max(j, ell)))
            visit(rows+1, k+j, j, gain+r, charges, costs)

    visit(1, 1, 1, Q(0), [Q(0)]*8, [Q(d, ell) for ell in range(1, 9)])
    return best


@cache
def rounded_score(d, a):
    return max(t+a*m for m, t in enumerate(sign_table(d)))/(1 << d)


@cache
def late(hi, a):
    # hi is measured in grid units. The maximum is at a knot or the endpoint.
    return Q(hi, GRID) + max(((a-1)*t-profile(t, GRID, 6))/GRID
                             for t in grid(6)+[hi] if t <= hi)


def mass_tail(n, N):
    if not n:
        return Q(1, 3 << N)
    return Q(1+sum((1 << (n-t))//3 for t in range(N+1, n-1)), 1 << n)


@cache
def sign_tail(n, N, s):
    # Only used at N=8 or 9, and s <= 8. For n=0 this returns the
    # dimension-free tail. The note justifies using it when n >= 18.
    def term(t):
        k = t-s
        if k >= 5:
            if not n:
                return Q(k-4, 3)
            size = 1 << (n-t)
            return Q((k-4)*(size//3), size)
        bound = [Q(247, 20000), Q(1477, 50000), Q(9, 100)][max(0, k-2)]
        if n and n-t <= 6:
            bound = min(bound, rounded_score(n-t, Q(k-2)))
        return bound
    if not n:
        last = N+5
        return (sum(term(t)/(1 << t) for t in range(N+1, last+1))
                + Q(last-s-2, 3 << last))
    return Q(n-s, 1 << n) + sum(term(t)/(1 << t) for t in range(N+1, n-1))


def combine(n, N, lower, upper, leaf, scores, epsilon=0):
    """Upper bound on total density. Every sign coefficient cancels exactly."""
    indices = range(1, N+1)
    lo = [0] + lower + [0]
    hi = [0] + upper
    if n:
        for t in indices:
            size = 1 << (n-t)
            # Keep a grid index. Tightening by integrality is optional.
            if GRID % size == 0:
                hi[t] = (hi[t]*size//GRID)*(GRID//size)
    m = [Q(DUAL, 1 << t) for t in range(N+1)]
    g = [Q(0)]*(N+1)
    sign = [Q(0)]*(N+1)
    rhs = DUAL*mass_tail(n, N)
    for row in leaf[1:]:
        label, i, *args, w = row
        integer(w, 1)
        if label == "S":
            s, j = integer(i, 0, min(N, 8)), integer(args[0], 0, i)
            rhs += w*(sign_tail(n, N, s)-Q(epsilon*(n-s), 1 << n))
            c = ratio(lo[s+1])
            for t in indices:
                v = Q(w, 1 << t)
                if t <= j:
                    g[t] += (1-c)*v
                else:
                    sign[t] += v
                    m[t] += (s-t if t <= s else t-s-2)*v
            continue
        t = integer(i, 1, N)
        cap = Q(hi[t], GRID)
        if label == "M":
            rhs += w*cap
            m[t] -= w
        elif label == "power":
            ell = integer(args[0], 0, 20)
            rhs += w*cap/(1 << ell)
            g[t] -= w
            m[t] += w*(ell-1)
        else:
            sign[t] -= w
            if label == "phi":
                a, u, bound = Q(2), Q(-1), Q(0)
            elif label == "Q":
                a, u, high, bound = scores[str(integer(args[0]))]
                check(hi[t] <= high)
            elif label == "l":
                a, u = Q(integer(args[0], 12), 4), Q(0)
                bound = late(hi[t], a)
            elif label == "R":
                check(n and 2 <= n-t <= 6)
                a, u = Q(integer(args[0]), 1000), Q(0)
                bound = rounded_score(n-t, a)
            else:
                raise ValueError(label)
            m[t] -= w*a
            g[t] -= w*u
            rhs += w*bound
    for t in indices:
        check(sign[t] == 0, "uncancelled sign")
        rhs += max(0, m[t])/Q(3) + max(0, g[t])/Q(6)
    return rhs/DUAL


def verify_tree(n, N, tree, scores, epsilon=0):
    def visit(node, low, high):
        integer(node[0], 0, N)
        if node[0] == 0:
            yield combine(n, N, low, high, node, scores, epsilon)
            return
        i, cut, left, right = node
        pos = i-1
        integer(cut, low[pos]+1, high[pos]-1)
        left_high, right_low = high.copy(), low.copy()
        left_high[pos] = right_low[pos] = cut
        yield from visit(left, low, left_high)
        yield from visit(right, right_low, high)

    values = list(visit(tree, [0]*N, [GRID//3]*N))
    bound = max(values)
    print(f"n={n or '18+'}, epsilon={epsilon}, {len(values)} boxes, "
          f"density <= {ceil(bound*10**9)}/10^9")
    check(bound < TARGET, "density")
    return bound


def all_dimensions(data, scores):
    for k, a, bound in [(2, 0, Q(247, 20000)), (3, 1, Q(1477, 50000)), (4, 2, Q(9, 100))]:
        check(any(v >= a and u >= 0 and high == GRID//3 and b <= bound
                  for v, u, high, b in scores.values()), f"missing tail bound at {k}")
    check([(n, N) for n, N, tree in data["boxes"]] == [(10, 8), (11, 9), (12, 9), (0, 9)])
    for n, N, tree in data["boxes"]:
        if n == 0:
            for d in range(13, 18):
                verify_tree(d, N, tree, scores)
        verify_tree(n, N, tree, scores)
    for epsilon in (1, 2):
        value = verify_tree(16, 9, data["boxes"][-1][2], scores, epsilon)
        parity = epsilon % 2
        cap = 2*((value*2**16-parity)//2)+parity
        check(cap <= (3243 if parity else 3230), "finite ceiling")
        print(f"n=16, parity {parity}, m <= {cap}")


def main():
    data = json.loads(gzip.decompress(Path(__file__).with_name("certificate.json.gz").read_bytes()))
    stability()
    small_dimensions()
    scores = {key: score_table(record) for key, record in data["scores"].items()}
    all_dimensions(data, scores)


if __name__ == "__main__":
    main()
