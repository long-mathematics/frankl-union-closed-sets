"""Finite checks of reverse decoding, weighted signs and projected counts."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from random import Random


def require(value):
    if not value:
        raise ValueError("failed comparison")


def classes(rows, n):
    indices = defaultdict(list)
    for y in range(1 << n):
        covers = [x for x in rows if x & y == y]
        if covers:
            x = covers[0]
            for z in covers:
                x &= z
            require(x in rows)
            indices[x].append(y)
    return indices


def decoding(rows, n):
    size = 1 << n
    cl = classes(rows, n)
    for test in (0, 1, 2):
        # Each p_i is an integer divided by 4.
        bias = [test if test != 1 else (i+1) % 3 for i in range(n)]
        den = 4**n
        value = [0]*size
        free = [0]*n
        status = [size-1]*size
        for x, group in cl.items():
            weight = 1 << (n-x.bit_count())
            for y in group:
                p = weight
                mask = 0
                for i in range(n):
                    bit = 1 << i
                    query = (x & (bit-1)) | (y & -2*bit)
                    if any(not z & bit and z & query == query for z in rows):
                        require((x ^ y) & bit == 0)
                        p *= 4
                    else:
                        require(x & bit)
                        p *= bias[i] if y & bit else 4-bias[i]
                        mask |= bit
                value[y] = p
                status[y] = mask
                for i in range(n):
                    if mask & (1 << i):
                        free[i] += p
            require(sum(value[y] for y in group) == weight*den)
        for i in range(n):
            bit = 1 << i
            drops = [value[y]-value[y | bit] for y in range(size) if not y & bit]
            require(min(drops) >= 0)
            for y in range(size):
                if y & bit:
                    continue
                z = y | bit
                require(status[y] & ~status[z] == 0)
                if test == 2:
                    h = (status[z] ^ status[y]).bit_count()
                    require(value[y] >= (1 << h)*value[z])
            score = sum((1 if x & bit else -1)*(1 << (n-x.bit_count())) for x in rows)
            require(2*den*score == (4-bias[i])*free[i]-2*sum(drops))


def section(rows, t, n):
    return classes({x >> (t+1) for x in rows if x % (2 << t) == (1 << t)-1}, n-t-1)


def project(rows, retained, n):
    sections = [section(retained, t, n) for t in range(n)]
    count = 0
    for s, r in combinations(range(n), 2):
        early, late = sections[s], sections[r]
        if not early or not late:
            continue
        d, nr = r-s-1, 1 << (n-r-1)
        ns = nr << (d+1)
        # Candidate tests use original rows, with s and r unrestricted.
        events = []
        for i in range(s+1, r):
            prefix = ((1 << i)-1) ^ (1 << s)
            covers = [x for x in rows if not x & (1 << i) and x & prefix == prefix]
            events.append({y for y in range(ns) if any(
                ((y << (s+1)) & -(2 << i) & ~(1 << r) & ~x) == 0 for x in covers)})
        late_info = {y: (z, len(group)) for z, group in late.items() for y in group}
        def image(y):
            return None if y & (1 << d) else late_info.get(y >> (d+1))
        seen = Counter()
        for group in early.values():
            j = len(group)
            seen[j] += j
            images = {image(y) for y in group}
            require(len(images) == 1)
            pair = images.pop()
            if pair is None:
                continue
            k = pair[1]
            require(sum(1 << sum(y in event for event in events) for y in group) <= k << d)
        tau = Q(sum(seen.values()), ns)
        sizes = Counter(len(group) for group in late.values())
        # Use every k at which a further late class enters.
        for k in sizes:
            K = k << d
            for mask in range(1 << d):
                factor = prod(1+Q(len(e), ns) for i, e in enumerate(events) if mask >> i & 1)
                scale = 1 << mask.bit_count()
                for B in {scale, 2*scale, K}:
                    lhs = sum(a*max(0, min(B, Q(K, j))-1) for j, a in seen.items())/Q(ns)
                    rhs = sum(a*j*(factor*min(Q(B, scale), Q(k, j))-1)
                              for j, a in sizes.items() if j <= k)*tau/(2*nr)
                    require(lhs >= rhs)
                    count += 1
    return count


def families(n):
    for code in range(1, 1 << (1 << n)):
        rows = {x for x in range(1 << n) if code >> x & 1}
        if all(a & b in rows for a, b in combinations(rows, 2)):
            yield rows


def separation():
    # Entries are masses in units of 1/512. Missing mass is outside the shadow.
    profiles = [{1: 1, 2: 1, 4: 14, 8: 112},
                {1: 4, 2: 12, 8: 112}, {1: 16, 8: 112}, {1: 128}]
    def z(s, k):
        return sum(m for j, m in profiles[s].items() if j <= k)
    for s, r in combinations(range(4), 2):
        d = r-s-1
        for k in range(1, 9):
            require(8*z(s, k << d) >= z(r, k))
        require(2*4**(d+1)*z(s, 1) >= z(r, 1))
    lhs = sum(a*max(0, Q(4, j)-1) for j, a in profiles[0].items())
    rhs = Q(z(3, 1), 8)*(Q(5, 4)**2-1)
    require(lhs == 4 and rhs == 9)
    print(f"Relaxation separation in units of 1/512: {lhs} < {rhs}")


def main():
    separation()
    for n in range(1, 5):
        tests = count = 0
        for rows in families(n):
            decoding(rows, n)
            tests += project(rows, rows, n)
            count += 1
        print(f"n={n}, {count} families, {tests} projection checks")
    rng = Random(20261228)
    for n in (5, 6, 7):
        tests = 0
        for _ in range(200):
            rows = {(1 << n)-1, 0}
            for _ in range(rng.randrange(3, 26)):
                a = rng.randrange(1 << n)
                rows.update({a & x for x in rows})
            decoding(rows, n)
            h = rng.randrange(1, n+1)
            tests += project(rows, {x for x in rows if x.bit_count() <= h}, n)
        print(f"n={n}, 200 sampled families with weight levels, {tests} projection checks")


if __name__ == "__main__":
    main()
