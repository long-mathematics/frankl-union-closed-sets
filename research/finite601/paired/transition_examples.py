"""Check every scalar transition inequality for the interval 601 through 633."""
from math import isqrt


def check(k, b):
    c = 317  # (633+1)/2
    price = [0] + [d * isqrt((b*b)//d) for d in range(1, k)]
    highest = max(price)
    profiles = tests = 0
    for j in range(1, 15):
        d = max(k-j, 0)
        for m in range(601, 634, 2):
            half = (m-1)//2
            for delta in range(half-5+1):
                s = half+1+delta
                # r ranges from 5 to the degree, and u=s-r.
                lo, hi = 1+2*delta, s-5
                profiles += hi-lo+1
                points = {lo, hi}
                # The gap as a polynomial in u has quadratic coefficient
                # 4(c-5)(k-j). Check the two integers flanking its minimum
                # when convex. Otherwise the minimum is at an endpoint.
                if j < k:
                    v = ((s-c)*d + 2*price[d]) // (2*d)
                    points.update((v, v+1))
                for u in points:
                    if not lo <= u <= hi:
                        continue
                    r = s-u
                    actual = 2*j*r*u
                    # The transition at j has v_t = u for t <= j and zero later.
                    lower = 2*k*r*u + (4*price[d]-2*c*d)*u + 10*max(0, j-k)*u
                    gap = 2*(c-5)*(actual-lower)
                    gap += 4*b*b*(c-5+delta-u*(j >= k))
                    gap += (c-5)*(4*highest*delta+(k-1)*delta*delta)
                    assert gap >= 0, (m, k, b, j, delta, r)
                    tests += 1
    return profiles, tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    counts = [check(k, factor*(k-2)) for k in range(3, 10)
              for factor in (25, 32, 40)]
    print("Scalar profiles covered", sum(n for n, _ in counts))
    print("Endpoint and vertex tests", sum(n for _, n in counts))
