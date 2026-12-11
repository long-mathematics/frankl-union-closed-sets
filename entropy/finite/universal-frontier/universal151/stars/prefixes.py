"""Unweighted prefix entropy for stars at 18 points and 149 members."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "weighted"))
from model import cell_base, g, locked_base, rank, split_cost
sys.path[:0] = [str(FRONT / "universal147/higher"), str(FRONT / "universal147/ground18")]
from entropy_gain import reserved_gain

N, M, L, K, Q, TARGET = 18, 149, 129, 56, 73, 700
BASE = rank.entropy(N, L)


@cache
def input_term(x):
    return x * rank.logs(L, x)[1] if x else 0


@cache
def output_term(x):
    return x * rank.logs(L * L, x)[0] if x else 0


def adjustment(x, y, degrees):
    phi_upper = (1618034 * Q * sum(map(input_term, x)) + 999999) // 1000000
    deficits = sum(K - d for d in degrees)
    charged = (448 * rank.LOG * deficits + 99) // 100
    return sum(map(output_term, y)) - phi_upper - charged


def union_counts(x):
    y = Counter()
    for a, u in x.items():
        for b, v in x.items():
            y[a | b] += u * v
    return y


@cache
def comparable_cases():
    locked = locked_base(N, L)
    cases = []
    for c in range(6, K + 1):
        for l in range(2, c - 3):
            x = {0: L-c, 1: c-l, 3: l}
            value = adjustment(x.values(), union_counts(x).values(), (c, l))
            if value + locked - BASE < TARGET * rank.LOG and reserved_gain(N, M, l, l) < TARGET:
                cases.append((value, c, l))
    caps = tuple(max((L-c, c-l, l)[i] for _, c, l in cases) for i in range(3))
    return min((v + cell_base(N, L, caps) - BASE) // rank.LOG for v, _, _ in cases), cases


@cache
def pair_table():
    """Every allowed unordered pair of residual point degrees and its intersection."""
    out = {}
    lower = min(d for d in range(2, K+1) if reserved_gain(N, M, d, d) < TARGET)
    for a in range(lower, K+1):
        for b in range(a, K+1):
            for c in range(max(0, a+b-L), a+1):
                if a+b-2*c < 1:
                    continue
                x = {0: L-a-b+c, 1: a-c, 2: b-c, 3: c}
                v = adjustment(x.values(), union_counts(x).values(), (a, b))
                gain = (v + locked_base(N, L) - BASE) // rank.LOG
                if gain < TARGET:
                    out[a, b, c] = gain
    return out


@cache
def block_base(bits, sizes=()):
    """Keep the prefix coordinates to the end of the original edge deletion process.

    When sizes is present, every positive entry counts an occupied prefix cell
    and stays positive throughout the free-coordinate deletions.
    """
    edges = [0] * (L + 1)
    for t in range(2, L+1):
        edges[t] = max(edges[v] + edges[t-v] + v for v in range(1, t//2+1))
    impossible = 10**80
    assert L - 2**bits >= Q

    @cache
    def free_edges(s):
        if not sizes:
            return edges
        values = [0] + [-impossible] * L
        for size in filter(None, sizes):
            after = [-impossible] * (L+1)
            cap = min(size, 2**(s-bits))
            for identified, value in enumerate(values):
                if value >= 0:
                    for count in range(1, min(cap, L-identified)+1):
                        after[identified+count] = max(after[identified+count], value + edges[count])
            values = after
        return values

    @cache
    def best(s, j, previous):
        if j >= Q:
            return 0
        if s <= bits or L-j > 2**s:
            return impossible
        lower = max((previous+1)//2, (3*(N-s+1)+1)//2-j, 2 if j < 2 else 1)
        upper = min(K, (L-j)//2, free_edges(s)[L-j]//(s-bits))
        return min((split_cost(Q, j, d) + best(s-1, j+d, d)
                    for d in range(lower, upper+1)), default=impossible)

    dp = best(N, 0, 2)
    assert 0 <= dp < impossible
    return (16180339*Q*L*rank.logs(L)[0] + 3819660*dp)//10**7


def fork_scores():
    pairs = [(c,l) for _,c,l in comparable_cases()[1]]
    for (c,l), (other,r) in product(pairs, repeat=2):
        if c != other or l > r:
            continue
        for z in range(l+r-c, min(l,r)+1):
            x = {0:L-c, 1:c-l-r+z, 3:l-z, 5:r-z, 7:z}
            if l+r-2*z < 3 or x[1] > min(x[3], x[5])+1:
                continue
            v = adjustment(x.values(), union_counts(x).values(), (c,l,r))
            yield (v + block_base(3) - BASE)//rank.LOG


def double_scores():
    cases = [(c,l) for _,c,l in comparable_cases()[1]]
    support = pair_table()

    def allowed(a, b, t):
        return (min(a,b), max(a,b), t) in support

    for (c,l), (d,r) in product(cases, repeat=2):
        if (c,l) > (d,r):
            continue
        # Each chain has states absent, center only, center with leaf.
        # Choose the lower right two-by-two block; margins force all other cells.
        for middle in range(min(c-l,d-r)+1):
            for right in range(c-l-middle+1):
                for lower in range(d-r-middle+1):
                    for both in range(min(l-lower,r-right)+1):
                        left = c-l-middle-right
                        top = d-r-middle-lower
                        bottom_left = l-lower-both
                        top_right = r-right-both
                        neither = L-c-top-top_right
                        x = {0:neither, 4:top, 12:top_right, 1:left, 5:middle, 13:right,
                             3:bottom_left, 7:lower, 15:both}
                        if min(x.values()) < 0:
                            continue
                        intersections = (both, lower+both, right+both, middle+right+lower+both)
                        types = ((l,r), (l,d), (c,r), (c,d))
                        if any(not allowed(a,b,t) or a+b-2*t < dist
                               for (a,b), t, dist in zip(types, intersections, (1,2,2,3))):
                            continue
                        v = adjustment(x.values(), union_counts(x).values(), (c,l,d,r))
                        simple = block_base(4)
                        score = (v + simple - BASE)//rank.LOG
                        if score < TARGET:
                            score += (block_base(4, tuple(x.values())) - simple)//rank.LOG
                        yield score
