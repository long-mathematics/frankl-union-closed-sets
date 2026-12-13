"""Integer Gram tests and an interval check of the 640-point example."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def require(ok):
    if not ok:
        raise ArithmeticError("failed comparison")


def compare_costs(ref, joint, mu, base):
    # Compare KL(joint || ref) <= 2 KL(mu || base) in multiplicative form.
    n, d = sum(joint), sum(ref)
    require(n == sum(mu) > 0 and d == sum(base) > 0)
    def ratio(a, b):
        return F(prod(x**x for x in a if x),
                 prod(y**x for x, y in zip(a, b, strict=True) if x))
    require(n**n * ratio(joint, ref) <= d**n * ratio(mu, base)**2)


def small():
    # Omission masks. The two retention probabilities are 2/3 and 3/4.
    rows = range(4)
    def thin(z, x):
        if x & ~z:
            return 0
        return prod(s if not z & i else t if x & i else s-t
                    for i, t, s in [(1, 2, 3), (2, 3, 4)])
    tested = 0
    for subset in range(1, 16):
        latent = [z for z in rows if (subset >> z) & 1]
        P = [sum(thin(z, x)*thin(z, y) for z in latent)
             for x in rows for y in rows]
        base = [sum(P[4*x:4*x+4]) for x in rows]
        require(sum(P) == 144*len(latent))
        for x in rows:
            for z in rows:
                mass = sum(P[4*x+y] for y in rows if x & y == z)
                require(12*mass == base[x]*thin(x, z))
        for u in product(range(3), repeat=4):
            V = [P[4*x+y]*u[x]*u[y] for x in rows for y in rows]
            if not sum(V):
                continue
            mu = [sum(V[4*x:4*x+4]) for x in rows]
            # Check both copies of the prescribed marginal.
            require(mu == [sum(V[y::4]) for y in rows])
            compare_costs(P, V, mu, base)
            R = [base[x]*thin(x, z) for x in rows for z in rows]
            G = [sum(V[4*x+y] for y in rows if x & y == z)
                 for x in rows for z in rows]
            compare_costs(R, G, mu, [12*b for b in base])
            tested += 1
    print("Two-coordinate scalings checked", tested)


def log2_bounds(x):
    # Exact range reduction to [1,2) followed by the atanh series.
    x = F(x)
    require(x > 0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    x /= F(2)**k
    if x < 1:
        k -= 1
        x *= 2
    require(1 <= x < 2)
    def log_interval(y):
        t = (y-1)/(y+1)
        s = 2*sum(t**j/j for j in range(1, 27, 2))
        return s, s+2*t**27/(27*(1-t*t))
    a, b = log_interval(x)
    c, d = log_interval(F(2))
    # Round outwards before combining intervals with large denominators.
    scale = 10**12
    return k+F((scale*a)//d, scale), k-F((-scale*b)//c, scale)


def h_upper(num, den):
    p = F(num, den)
    return -p*log2_bounds(p)[0] - (1-p)*log2_bounds(1-p)[0]


def display(name, value):
    a = (value*10**6).__floor__()
    print(name, ">", f"{a//10**6}.{a%10**6:06d}")
    require(value > F(a, 10**6))


def example():
    # Count rows twice, by inclusion-exclusion and by the number of
    # nonempty omission patterns in consecutive blocks.
    n, blocks, size, forced, missing = 640, 128, 5, 13, 368
    active = n - forced*size
    require(F(missing, n) == F(23, 40))
    require(F(missing, active) == F(16, 25) < F(20, 23))
    counts = {}
    poly = [1] + [0]*missing
    for k in range(blocks-forced+1):
        j = blocks-k
        inclusion = sum((-1)**i * comb(k, i) * comb(size*(k-i), missing)
                        for i in range(k+1))
        require(poly[missing] == inclusion >= 0)
        counts[j] = comb(blocks, j)*inclusion
        poly = [sum(comb(size, i)*poly[l-i] for i in range(1, min(l, size)+1))
                for l in range(missing+1)]
    N = sum(counts.values())
    L = comb(blocks, forced)
    require(sum(v*comb(j, forced) for j, v in counts.items()) ==
            L*comb(active, missing))
    entropy = log2_bounds(N)[0]
    credit = sum(F(v, N)*log2_bounds(comb(j, forced))[0]
                 for j, v in counts.items() if v)
    cost = active*h_upper(missing, active)+log2_bounds(L)[1]-entropy-credit
    reserve = n*(1-h_upper(missing, n))
    require(entropy > F('593.8199') > active)
    require(cost < F('5.5781') and reserve-cost > F('4.8486'))
    print("Points", n, "omissions", missing, "forced blocks at least", forced)
    display("Input entropy (bits)", entropy)
    display("Gain before divergence (bits)", reserve)
    display("Credit for multiple descriptions (bits)", credit)
    display("Union entropy gain (bits)", reserve-cost)
    display("Union entropy (bits)", entropy+reserve-cost)
    require(1-h_upper(23, 40) > F('0.01629'))
    display("Gain per coordinate at zero cost (bits)", 1-h_upper(23, 40))


if __name__ == "__main__":
    small()
    example()
