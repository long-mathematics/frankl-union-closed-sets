"""Certificate for the pair and triangle estimates. Python 3, integers only.

Variables live in closed intervals. A pair (l,r) covers *all real values*
in [l/N,r/N]. For section densities and influences the scale is Q = 2*N.
No floating-point operations, external modules or input files are used.
"""
from fractions import Fraction as Rat
from itertools import product
from math import comb

N = 75 * 2**15
Q = 2*N
alpha = (8*N//25, N//2)
bias = (0, 18*N//25)
base = 38*N//25
# The truncated Harper profile is linear on the cells of this grid.
cells = 2**11
step = Q//cells


def harper(x):
    value = 0
    length = Q
    while length > step:
        value += 2*min(x % length, -x % length)
        length //= 2
    return value


grid = [harper(i*step) for i in range(cells+1)]


def lower(a, b):
    """Minimum on an outward enlargement with grid endpoints."""
    return min(grid[a//step:(b+step-1)//step+1])


def upper(a, b, g):
    """Upper bound for I plus the signed sum. The stabilizer has mass >= g/Q."""
    out = min(2*Q, 4*(Q-a))
    if g:
        out = min(out, (4*b*(Q-g)+g-1)//g)
    return out


def peak(x):
    """Maximum of the absolute value."""
    return max(-x[0], x[1])


def gap(x):
    """Minimum of the absolute value."""
    return max(0, x[0], -x[1])


def weight(z):
    """Round min(2,z/(1/2-z)) up, using 2 on [1/3,infinity)."""
    if 3*z >= N:
        return 2*N
    return (2*z*N+N-2*z-1)//(N-2*z)


def prove(name, test, start, factors):
    stack = [(start, 0)]
    total = depth = 0
    while stack:
        box, level = stack.pop()
        total += 1
        depth = max(depth, level)
        if test(*box):
            continue
        widths = [c*(v-u) for (u, v), c in zip(box, factors)]
        i = widths.index(max(widths))
        a, b = box[i]
        if b-a <= 1:
            raise ArithmeticError((name, "unresolved box", box))
        mid = (a+b)//2
        for child in [(a, mid), (mid, b)]:
            stack.append((box[:i]+(child,)+box[i+1:], level+1))
    print(name, "verified", total, "boxes, maximum depth", depth)


def pair(p, z, u, b, t, d):
    # p = family density, z = minus the pair coefficient, u and b
    # are the sum and absolute difference of the singleton coefficients,
    # t = sum outside the pair, d = distance between sections 00 and 11.
    if b[0] > u[1] or u[0] > d[1] or u[0]+t[0] > 2*(N-2*p[0]):
        return True
    x, X = 2*p[0]+z[0], 2*p[1]+z[1]
    y, Y = 2*p[0]-z[1], 2*p[1]-z[0]
    A = (x+u[0], min(Q, X+u[1]))
    D = (max(0, x-u[1]), min(Q, X-u[0]))
    M = (max(0, y+b[0]), min(Q, Y+b[1]))
    R = (max(0, y-b[1]), min(Q, Y-b[0]))
    G = x+d[0]
    if G > Q or 5*A[0] > 4*Q or any(a > c for a, c in (A, D, M, R)):
        return True

    # Lower bound for 162*N^2 times Delta. Bound the squared norm
    # of the remaining singleton coefficients by the square of their sum.
    delta = (162*N*N - 1250*(N-2*p[0])**2 + 544*N*(u[0]+t[0])
             - 353*(u[1]**2+b[1]**2+2*t[1]**2))
    c = min(2*N, base+max(0, delta)//(162*N))
    if 3*z[1] <= N and weight(z[1]) <= c:
        return True
    # Failure forces d > 5z-2p-4(1+1/C)z^2, with C >= c/N.
    # For fixed c the lower bound is concave in z.
    if (d[1]+2*p[1])*N*c <= min(5*r*N*c-4*(N+c)*r*r for r in z):
        return True

    high = min(8*(Q-u[0]-t[0]-2*z[0]),
               upper(*A, A[0])+upper(*D, G)+upper(*M, A[0])
               +upper(*R, A[0])-8*t[0])
    # Poincare bound for A,D. Bound 16 sqrt(2Y) by 11 or 14.
    coef = 11 if 256*Y <= 121*N else 14
    alt = ((16*min(x*(Q-x), X*(Q-X))-8*u[1]**2-32*t[1]**2)//Q
           - 4*d[1]-4*Y-coef*t[1])
    low = lower(*M)+lower(*R)+max(alt, lower(*A)+lower(*D))
    return low > high


signs = list(product((-1, 1), repeat=3))
rows = []
for i, s in enumerate(signs):
    parity = s[0]*s[1]*s[2]
    coefs = [parity*v for v in s]+[parity]+[-v for v in s]
    rows.append(([j for j in range(8) if (j | i) == i],
                 [k for k, v in enumerate(coefs) if v == 1],
                 [k for k, v in enumerate(coefs) if v == -1]))
joins = [(i, j, i | j) for i in range(8) for j in range(i)
         if i | j != i]


def triangle(p, r, s, v, t, a, b, c):
    # The pairs opposite the three points are ordered r >= s >= v.
    if r[1] < max(s[0], v[0]) or s[1] < v[0]:
        return True
    pairs, singles = (r, s, v), (a, b, c)
    m = N-2*p[0]
    B = a[0]+b[0]+c[0]
    if B > 2*m:
        return True

    # 81*N^2 times a lower bound for Delta. Each concave singleton
    # contribution is nonnegative, so all further points may be omitted.
    delta = (81*N*N - 625*m*m
             +sum(min(z*(272*N-353*z) for z in q) for q in singles))
    # The sum of three capped weights minus 3 Delta is nonincreasing
    # in Delta. Evaluate at the lower bound, rounding weights upwards.
    cap = min(2*N, base+(delta+81*N-1)//(81*N))
    score = sum(min(weight(peak(q)), cap) for q in pairs)
    if (81*score-191*N)*N <= 3*delta:
        return True
    w = gap(t)
    if w*w+sum(min(z*(N-z) for z in q) for q in singles) > 2*m*m:
        return True

    # Densities on the eight fibres. All are in Q units.
    params = pairs+(t,)+singles
    lo, hi = [], []
    for _, plus, minus in rows:
        l = 2*p[0]+sum(params[k][0] for k in plus)-sum(params[k][1] for k in minus)
        h = 2*p[1]+sum(params[k][1] for k in plus)-sum(params[k][0] for k in minus)
        if l > Q or h < 0:
            return True
        lo.append(max(0, l))
        hi.append(min(Q, h))
    if any(lo[i]*lo[j] > hi[k]*Q for i, j, k in joins):
        return True

    # Total on the three fixed points plus B, in Q units.
    cost = 2*B
    for i in range(3):
        j, k = gap(pairs[i-1]), gap(pairs[i-2])
        cost += max(2*j, 2*k, 2*w, j+k+w-singles[i][1])
    high = 8*(2*Q-cost)
    low = sum(lower(l, h) for l, h in zip(lo, hi))
    if low > high:
        return True
    high = sum(upper(lo[i], hi[i], max(lo[j] for j in rows[i][0]))
               for i in range(8))
    return low > high


def global_checks():
    g = Rat(272, 81)
    K = Rat(162, 625)
    for k in range(3, 7):
        n = comb(k, 2)
        assert 1+n*(g-1)/3 <= g*(k-2)
        assert n*K < k-2
    assert 14*2*g/(2*g+1)+Rat(21, 8) < 5*g-1
    assert Rat(432, 25)*(2*g/(2*g+1)-Rat(1, 18))+Rat(42, 25) < 5*g-1
    assert 2*Rat(432, 25)/(2*g+1)**2 < 5
    for k in range(8, 11):
        assert 1+Rat(432, 25)*2*g/(2*g+1)+Rat(2, 25)*comb(k, 2) < (k-2)*g
    assert Rat(3, 2)*11+13 < 9*g
    print("Verified summation constants")


if __name__ == "__main__":
    global_checks()
    prove("Pairs", pair, (alpha, (3*N//10, 2*alpha[1]), bias, bias, bias, (0, N)),
          (5, 3, 2, 2, 2, 1))
    edge = (-N//4, 2*alpha[1])
    prove("Triangles", triangle,
          (alpha, edge, edge, edge, (-51*N//100, 51*N//100), bias, bias, bias),
          (8, 5, 5, 5, 5, 2, 2, 2))
