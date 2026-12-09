#!/usr/bin/env python3
"""Exact small-poset certificates for entropy improvement by upward transport.

The optimization itself is an elementary finite implementation of isotonic
regression.  The independently checkable optimality witness is an increasing
fitted density and upward transport supported on equal fitted-density levels.
Only the Python standard library is required.
"""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import lcm, log


def min_ideal_fit(states, counts, reference=None):
    """Return rational fitted probabilities and the constant-density blocks.

    `states` are distinct bitmasks, ordered by inclusion.  `counts` and
    `reference` are strictly positive integers, normalized internally.
    This deliberately exponential algorithm is for small certificate blocks.
    """
    m = len(states)
    if reference is None:
        reference = [1] * m
    assert len(set(states)) == m and m > 0
    assert len(counts) == len(reference) == m
    assert all(isinstance(x, int) and x > 0 for x in counts + reference)
    pred = [sum(1 << j for j, y in enumerate(states) if y & x == y)
            for x in states]
    size = 1 << m
    mass, weight, down = [0] * size, [0] * size, [0] * size
    for s in range(1, size):
        bit = s & -s
        j = bit.bit_length() - 1
        rest = s ^ bit
        mass[s] = mass[rest] + counts[j]
        weight[s] = weight[rest] + reference[j]
        down[s] = down[rest] | pred[j]
    remaining = size - 1
    blocks = []
    while remaining:
        best = 0
        s = remaining
        while s:
            if (down[s] & remaining & ~s) == 0:
                if best == 0 or mass[s] * weight[best] < mass[best] * weight[s]:
                    best = s
                elif mass[s] * weight[best] == mass[best] * weight[s]:
                    best |= s
            s = (s - 1) & remaining
        assert best
        blocks.append(best)
        remaining ^= best
    total = sum(counts)
    omega = [F(0)] * m
    for block in blocks:
        for j in range(m):
            if block >> j & 1:
                omega[j] = F(reference[j] * mass[block], total * weight[block])
    return omega, blocks


class Dinic:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, capacity):
        a = [v, capacity, len(self.graph[v])]
        b = [u, 0, len(self.graph[u])]
        self.graph[u].append(a)
        self.graph[v].append(b)
        return a

    def maxflow(self, source, sink):
        ans = 0
        while True:
            level = [-1] * len(self.graph)
            level[source] = 0
            queue = deque([source])
            while queue:
                u = queue.popleft()
                for v, cap, _ in self.graph[u]:
                    if cap and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[sink] < 0:
                return ans
            ptr = [0] * len(self.graph)

            def send(u, amount):
                if u == sink:
                    return amount
                while ptr[u] < len(self.graph[u]):
                    edge = self.graph[u][ptr[u]]
                    v, cap, reverse = edge
                    if cap and level[v] == level[u] + 1:
                        out = send(v, min(amount, cap))
                        if out:
                            edge[1] -= out
                            self.graph[v][reverse][1] += out
                            return out
                    ptr[u] += 1
                return 0

            while True:
                out = send(source, 10**100)
                if not out:
                    break
                ans += out


def check_transport_certificate(states, counts, reference, omega):
    """Verify increasing density and exact upward, same-level coupling.

    These conditions certify the claimed entropy/KL optimum, regardless of
    how the supplied `omega` was obtained.
    """
    m, total, rt = len(states), sum(counts), sum(reference)
    mu = [F(c, total) for c in counts]
    pi = [F(r, rt) for r in reference]
    assert all(q > 0 for q in omega) and sum(omega) == 1
    density = [omega[i] / pi[i] for i in range(m)]
    for i, x in enumerate(states):
        for j, y in enumerate(states):
            if x & y == x:
                assert density[i] <= density[j]
    denom = lcm(*(v.denominator for v in mu + omega))
    source, sink = 2 * m, 2 * m + 1
    network = Dinic(2 * m + 2)
    records = []
    for i in range(m):
        network.add(source, i, int(mu[i] * denom))
        network.add(m + i, sink, int(omega[i] * denom))
    for i, x in enumerate(states):
        for j, y in enumerate(states):
            if x & y == x and density[i] == density[j]:
                edge = network.add(i, m + j, denom)
                records.append((i, j, edge))
    assert network.maxflow(source, sink) == denom
    joint = [[F(0) for _ in states] for _ in states]
    for i, j, edge in records:
        joint[i][j] = F(denom - edge[1], denom)
    assert [sum(row) for row in joint] == mu
    assert [sum(joint[i][j] for i in range(m)) for j in range(m)] == omega
    # Reverse decoder and its row partition functions, also exact.
    decoder = [[joint[i][j] / omega[j] for j in range(m)] for i in range(m)]
    z = [sum(decoder[i][j] * pi[j] / pi[i] for j in range(m))
         for i in range(m)]
    assert z == [mu[i] / omega[i] for i in range(m)]
    return joint, z


def rational_log_bounds(x, terms=50):
    """Rigorous rational bounds using log x = 2 atanh((x-1)/(x+1))."""
    x = F(x)
    assert x > 0
    if x < 1:
        lo, hi = rational_log_bounds(1 / x, terms)
        return -hi, -lo
    k = 0
    while x > 2:
        x /= 2
        k += 1

    def series(y):
        z = (y - 1) / (y + 1)
        power, answer = z, F(0)
        for j in range(terms):
            answer += 2 * power / (2 * j + 1)
            power *= z * z
        error = 2 * power / ((2 * terms + 1) * (1 - z * z))
        return answer, answer + error

    lo, hi = series(x)
    lo2, hi2 = series(F(2))
    return lo + k * lo2, hi + k * hi2


def linear_logs(terms):
    lo, hi = F(0), F(0)
    for coefficient, argument in terms:
        a, b = rational_log_bounds(argument)
        if coefficient >= 0:
            lo += coefficient * a
            hi += coefficient * b
        else:
            lo += coefficient * b
            hi += coefficient * a
    return lo, hi


def examples():
    states, counts, ref = [0, 1, 2, 3], [5, 1, 1, 3], [1] * 4
    omega, blocks = min_ideal_fit(states, counts, ref)
    assert omega == [F(7, 30)] * 3 + [F(3, 10)]
    _, z = check_transport_certificate(states, counts, ref, omega)
    full = [(F(1, 2), F(15, 7)), (F(1, 5), F(3, 7))]
    scalar = [(F(3, 5), F(6, 5)), (F(2, 5), F(4, 5)),
              (F(1, 2), F(5, 3)), (F(1, 10), F(1, 3))]
    flo, fhi = linear_logs(full)
    slo, shi = linear_logs(scalar)
    assert flo - shi > F(459, 10000)
    print("Full-support strict example:")
    print("  fitted probabilities:", [str(q) for q in omega])
    print("  exact decoder row sums:", [str(q) for q in z])
    print("  joint optimum:", float(flo), float(fhi))
    print("  ordered-singleton optimum:", float(slo), float(shi))
    print("  certified improvement > 0.0459 nats")
    # Group insertion with no available one-coordinate insertion.
    omega, _ = min_ideal_fit([0, 3], [3, 1])
    assert omega == [F(1, 2), F(1, 2)]
    check_transport_certificate([0, 3], [3, 1], [1, 1], omega)
    # A nonuniform reference / Gibbs example.
    omega, _ = min_ideal_fit(states, counts, [1, 2, 2, 4])
    check_transport_certificate(states, counts, [1, 2, 2, 4], omega)
    print("  weighted-reference certificate:", [str(q) for q in omega])


def exhaustive():
    """All 255 nonempty supports in 2^[3], all {1,2} count vectors.

    Two exact reference measures are checked.  Union closure is unnecessary
    for the poset theorem, so this includes every such union-closed support.
    """
    checked = 0
    for support in range(1, 1 << 8):
        states = [i for i in range(8) if support >> i & 1]
        for cc in product((1, 2), repeat=len(states)):
            counts = list(cc)
            for ref in ([1] * len(states), [2 ** x.bit_count() for x in states]):
                omega, _ = min_ideal_fit(states, counts, ref)
                check_transport_certificate(states, counts, ref, omega)
                checked += 1
    assert checked == 2 * (3**8 - 1)
    print(f"Exact transport optimality certificates checked: {checked}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive", action="store_true")
    args = parser.parse_args()
    examples()
    if args.exhaustive:
        exhaustive()
