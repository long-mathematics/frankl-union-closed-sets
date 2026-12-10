"""Check the fifteen-point pair-moment certificates with integer arithmetic."""
from collections import Counter
from functools import cache, reduce
import json
from math import comb, gcd
from pathlib import Path

N = 15
TOP = (1 << N) - 1


def require(ok, message):
    if not ok:
        raise ValueError(message)


def subsets(mask):
    sub = mask
    yield sub
    while sub:
        sub = (sub - 1) & mask
        yield sub


def rank_cap(n, j):
    direct = {(5, 4): 4, (6, 4): 6, (7, 4): 9, (8, 4): 11,
              (7, 5): 13, (8, 6): 25}
    if (n, j) in direct:
        return direct[n, j]
    if (j == 4 and n > 8) or (j in (5, 6) and n > j + 2):
        return n * rank_cap(n - 1, j) // (n - j)
    return comb(n, j)


@cache
def closed_families(k):
    """Split off one coordinate. Lower traces must preserve upper traces by union."""
    if k == 0:
        return (0, 1)
    small = closed_families(k - 1)
    width = 1 << (k - 1)
    result = []
    for upper in small:
        members = [i for i in range(width) if upper >> i & 1]
        allowed = sum(1 << i for i in range(width)
                      if all(upper >> (i | j) & 1 for j in members))
        result.extend(lower | (upper << width) for lower in small if lower & ~allowed == 0)
    return tuple(result)


@cache
def occupied_profiles(k, low):
    masks = [sum(1 << s for s in range(1 << k) if s.bit_count() == j) for j in range(k)]
    excluded = sum(masks[:low])
    families = closed_families(k)
    require(len(families) == {4: 4960, 5: 2771104}[k], 'trace family census')
    return {tuple((f & m).bit_count() for m in masks[low:]) for f in families
            if f >> ((1 << k) - 1) and not f & excluded}


def orbit(a, b, minimum):
    na, nb = a.bit_count(), b.bit_count()
    if 0 < na < minimum or 0 < nb < minimum:
        return None
    nonconstant = sorted({s for s in (a, b) if s not in (0, TOP)})
    if not nonconstant:
        return ()
    if len(nonconstant) == 1:
        return (nonconstant[0].bit_count(),)
    return (*sorted((na, nb)), (a & b).bit_count())


def representative(a, b, h):
    require(0 <= a <= N and 0 <= b <= N and max(0, a + b - N) <= h <= min(a, b),
            'infeasible pair type')
    return (1 << a) - 1, (1 << h) - 1 | ((1 << (b - h)) - 1) << a


def reconstruct(name, k, threshold):
    kind, *args = name
    out = Counter()

    def add(coef, a, b=0):
        key = orbit(a, b, k)
        if key is not None:
            out[key] += coef

    if kind in ('union', 'marginal', 'lower'):
        a, b, h, *rest = args
        x, y = representative(a, b, h)
        if kind == 'lower':
            add(1, x)
            add(1, y)
            add(-1, x, y)
            add(-1, 0)
        else:
            t, = rest
            require(t in (a, b), 'choice of member')
            member = x if t == a else y
            add(1, x, y)
            add(-1, member, (x | y) if kind == 'union' else 0)
    elif kind == 'fibre':
        a, e, *coeff = args
        require(k <= a <= 5 and 1 <= e <= N - a, 'anchor or exterior size')
        s, base = representative(a, e, 0)
        low = max(0, k - e)
        weights, limit = coeff[:-1], coeff[-1]
        require(len(weights) == a - low and
                all(sum(c*v for c,v in zip(weights, profile)) <= limit
                    for profile in occupied_profiles(a, low)), 'invalid fibre inequality')
        for sub in subsets(s):
            h = sub.bit_count()
            if low <= h < a:
                add(weights[h - low], s, base | sub)
        add(-limit, s, base | s)
    else:
        gate = args.pop()
        require(gate in ('present', 'absent'), 'unknown gate')
        terms = []
        if kind == 'inside':
            r, j, h, a = args
            require(k <= j < r <= N, 'invalid local rank')
            anchor, b = representative(a, r, h)
            prev, cur = rank_cap(r - 1, j), rank_cap(r, j)
            terms.extend((1, mask) for mask in subsets(b) if mask.bit_count() == j)
            terms.extend([(prev-cur, b), (-prev, 0)])
        elif kind == 'rare':
            a, inside = args
            require(k <= a <= N and inside in (0, 1) and (inside or a < N), 'rarity point')
            anchor = (1 << a) - 1
            p = 1 if inside else 1 << a
            terms.extend((1 if mask & p else -1, mask) for mask in range(TOP + 1))
            terms.append((1, 0))
        elif kind == 'threshold':
            a, = args
            require(k <= a <= N, 'threshold anchor')
            anchor = (1 << a) - 1
            terms.extend((-1, mask) for mask in range(TOP + 1) if mask.bit_count() == k)
            terms.append((threshold, 0))
        else:
            raise ValueError(kind)
        for coeff, mask in terms:
            if gate == 'absent':
                add(coeff, mask)
                add(-coeff, mask, anchor)
            else:
                add(coeff, mask, anchor)
    g = reduce(gcd, out.values(), 0)
    require(g > 0, 'empty row')
    return {key: coeff // g for key, coeff in out.items() if coeff}


def check(file, minimum, threshold):
    cert = json.loads(file.read_text())
    require((cert['ground'], cert['minimum'], cert['threshold']) == (N, minimum, threshold),
            'wrong hypotheses or threshold')
    total = Counter()
    for name, weight in cert['rows']:
        require(type(weight) is int and weight > 0, 'invalid multiplier')
        for key, value in reconstruct(name, minimum, threshold).items():
            total[key] += weight * value
    margin = total.pop((), 0) + sum(min(0, v) for v in total.values())
    require(margin > 0, 'nonpositive contradiction margin')
    print(f'Minimum at least {minimum}: at most {threshold-1} sets of size {minimum}. '
          f'{len(cert["rows"])} rows, integer contradiction margin {margin}.')


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    check(here / 'minimum-4.json', 4, 139)
    check(here / 'minimum-5.json', 5, 992)
