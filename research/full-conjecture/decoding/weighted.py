"""Direct integer checks. Scale all payments by 2**n."""
from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("weighted payment mismatch")


def test(parts):
    k = len(parts)
    n = 3*k
    size = 1 << n
    top = size-1
    blocks = [sum(1 << i for i in range(r, n, k)) for r in range(k)]
    rows = {0}
    for block in blocks:
        rows |= {x | block for x in rows}
    for r, part in enumerate(parts):
        rows.update(sum(1 << (r+i*k) for i in range(3) if x >> i & 1)
                    for x in part)
    check(all(x & y in rows for x in rows for y in rows))
    free, weights = [], []
    for y in range(size):
        x = top
        for row in rows:
            if row & y == y:
                x &= row
        mask = 0
        for i in range(n):
            bit = 1 << i
            query = (x & (bit-1)) | (y & (-2*bit))
            if not any(row & query == query and not row & bit for row in rows):
                mask |= bit
        free.append(mask)
        weights.append(size >> mask.bit_count())
    check(sum(weights) == size*len(rows))
    total = 0
    for j in range(n):
        bit = 1 << j
        r = j % k
        block = blocks[r]
        internal = outside = missed = mass = 0
        for y, f in enumerate(free):
            if not f & bit:
                continue
            if y & ~block:
                mass += weights[y]
            for i in range(n):
                step = 1 << i
                if y & step and not free[y ^ step] & bit:
                    if not step & block:
                        outside += weights[y]
                    elif y & ~block:
                        internal += weights[y]
                    else:
                        missed += weights[y]
        # Hit ratio 2/3 at first points and weighted ratio 4/8 elsewhere.
        check(3*internal == 2*mass if j < k else 2*internal == mass)
        check(outside <= (k-1)*size//2)
        check(missed <= 3*(len(parts[r])+1)*size)
        sign = sum(1 if row & bit else -1 for row in rows)
        total += sign*size + outside + missed
    return total


parts = []
for mask in range(64):
    part = {i+1 for i in range(6) if mask >> i & 1}
    if all(x & y in part | {0} for x in part for y in part):
        parts.append(part)
for pair in product(parts, repeat=2):
    test(pair)
print(len(parts)**2, "pairs of interleaved triples checked")
# One added singleton per triple. M-2a_j >= k-2.
# Test the local comparisons even though (4) need not hold here.
result = test([{1}]*4)
print("Four triples, one singleton each, bound before taking max, scaled by 4096:", result)
