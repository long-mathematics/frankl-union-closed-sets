"""Block calculations for the obstruction to using large coordinate sets."""
from fractions import Fraction as Q


def require(value):
    if not value:
        raise ValueError("comparison failed")


def block_entries(b):
    # Rows of one unperturbed block are the empty and full sets.
    full = (1 << b)-1
    masses = []
    for word in range(1 << b):
        x = full if word else 0
        mask = 0
        for i in range(b):
            bit = 1 << i
            query = (x & (bit-1)) | (word & -(2*bit))
            if not any(row & query == query and not row & bit for row in (0, full)):
                mask |= bit
        want = (0 if not word else full-1 if word == 1 else full)
        require(mask == want)
        masses.append(Q(1, 1 << mask.bit_count()))
    require(sum(masses) == 2)
    entry = sum(masses[1 << i] for i in range(b))
    require(entry == Q(b+1, 1 << b))
    return entry


def bounds(b, k):
    n = b*k
    outside = Q(n-b, (1 << (n-b))-1)
    a = 1 << (k-1)
    joint = (a-1)*Q(b+1, 1 << b)-(a+1)*(Q(b, (1 << b)-1)+outside)
    partial = (a-1)*Q(1, 1 << b)-(a+1)*outside
    return joint, partial, n*(n-2)


if __name__ == "__main__":
    for b in range(3, 11):
        block_entries(b)
        k = next(k for k in range(2, 64) if min(bounds(b, k)[:2]) > bounds(b, k)[2])
        joint, partial, cost = bounds(b, k)
        print(f"b={b} k={k} full>={joint//1} partial>={partial//1} cost={cost}")
    require(min(bounds(3, 16)[:2]) > 48*46)
