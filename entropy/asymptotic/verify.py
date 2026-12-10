"""Rational certificates for the entropy and distance argument. Python 3.8+."""
from fractions import Fraction as F
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

lam = F(236068, 10**6)
gamma = F(305, 1000)
rho = (1 + lam) / 2
ceiling = F(1229, 100)


@lru_cache(None)
def log_unit(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**k/k for k in range(1,32,2))
    return lo, lo+2*z**33/(33*(1-z*z))


@lru_cache(None)
def log_bounds(x):
    assert 0 < x <= 1
    shift = 0
    while x < 1:
        x *= 2
        shift += 1
    a,b = log_unit(x)
    c,d = log_unit(F(2))
    return a-shift*d, b-shift*c


def entropy_bounds(x):
    a,b = log_bounds(x)
    c,d = log_bounds(1-x)
    return -x*b-(1-x)*d, -x*a-(1-x)*c


def check_scalar():
    # For r <= 0.7, kappa(r) <= (2-Phi) r < .4 r.
    assert F(2,5)*F(7,10) < gamma
    # For r >= .999 use A = 1 + log(1/epsilon), epsilon = 1-r.
    assert gamma*(1-log_bounds(F(1,1000))[1]) > 2*(log_unit(F(2))[1]+F(2,1000))
    for j in range(700,999):
        a, b, m = F(j,1000), F(j+1,1000), F(2*j+1,2000)
        hlow,hhigh = entropy_bounds(m)
        dlow = log_bounds(1-m)[0]-log_bounds(m)[1]
        dhigh = log_bounds(1-m)[1]-log_bounds(m)[0]
        factor = 2*m-gamma
        for x in [a,b]:
            slope = (2*hlow+factor*dlow if x < m else 2*hhigh+factor*dhigh)
            upper = factor*hhigh + (x-m)*slope
            assert entropy_bounds(x*x)[0] > upper
    print("Scalar bound passed on both tails and 299 closed intervals")


def check_discrete():
    assert (lam + 2)**2 > 5 and 0 < lam < gamma
    f = [0, 1, F(3,2), 2, F(7,3)]
    total = 0
    for k in range(5):
        for t in range(min(2, 4-k)+1):
            u = 4-k-t
            assert f[k] + f[u] >= F(3,2)
            assert 6*f[k] + 6*f[u] + F(5,2)*t >= 14
            total += 1
    assert lam*(F(15,2)-F(5,2))**2 < F(15,2)-1
    assert gamma*(F(15,2)-F(10,3))/2 > F(5,8)
    print(total, "direction profiles passed")


def transformed_values(which, left, right, degree=4):
    # Values on the integer grid of a polynomial after mapping the nonnegative
    # quadrant to the specified rectangle. All operations are rational.
    def at(s,t):
        b = (left + right*s)/(1+s)
        c = (F(15,2) + ceiling*t)/(1+t)
        y = max(F(5,2)-b, (25-6*b)/11)
        L = c-y-b
        B = b/L
        X = (1-y/L)/2
        R = (1+(y+b)/L)/2
        W = 1-2*X+2*X**2+B**2/6
        J = X*(1-X)**2+(3*X-2)*B**2/12
        if which == 1:
            # b L^3 times (G_1 - 1), expanded to avoid division by b at 0.
            p = L**3*(b*(2*rho-1-lam*(W+J)-gamma*X)+gamma*L*(R-rho))
        else:
            # b L^2 times (G_2 - 1).
            p = L**2*(b*(2*(R-B*X)-1-lam*W)-lam*gamma*L*J/2)
        return p*(1+s)**degree*(1+t)**degree
    return [[at(F(s),F(t)) for t in range(degree+1)]
            for s in range(degree+1)]


def coefficients(values):
    """Recover ordinary coefficients from p(0),...,p(d) by forward differences."""
    coef = [F(0)]*len(values)
    basis = [F(1)]
    for k in range(len(values)):
        for j, q in enumerate(basis):
            coef[j] += q*values[0]
        values = [v-u for u,v in zip(values,values[1:])]
        basis = [(p-k*q)/(k+1) for p,q in zip([F(0)]+basis,basis+[F(0)])]
    return coef


def check_rectangle(which, left, right):
    grid = transformed_values(which, left, right)
    rows = [coefficients(row) for row in grid]
    table = [coefficients(col) for col in zip(*rows)]
    least = min(min(row) for row in table)
    print("case",which,"b in",left,right,"least transformed coefficient",least)
    assert least > 0


if __name__ == "__main__":
    check_scalar()
    check_discrete()
    check_rectangle(1,F(0),F(1,2))
    check_rectangle(1,F(1,2),F(7,3))
    check_rectangle(2,F(5,8),F(7,3))
