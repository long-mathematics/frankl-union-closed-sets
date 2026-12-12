"""Replay linear combinations proving the graph bounds. Standard Python 3."""
from fractions import Fraction as Q
from pathlib import Path


def require(cond):
    if not cond:
        raise ArithmeticError("failed comparison")


def log_bounds(x):
    """Natural logarithm for x between 1 and 2."""
    require(1 <= x <= 2)
    z = (x-1) / (x+1)
    low = 2 * sum(z**i/i for i in range(1, 20, 2))
    return low, low + 2*z**21/(21*(1-z*z))


low, high = log_bounds(Q(2))
require(2 < 3*low and 5*high < 6)


def upper_log(z):
    """Upper bound on log base two for positive z at most one."""
    require(0 < z <= 1)
    shift = 0
    while z < 1:
        z *= 2
        shift -= 1
    return shift + log_bounds(z)[1]/low


def phi(z):
    return -z*upper_log(z) if z else Q(0)


class Row(tuple):
    """Coefficients of an affine form, constant entry first."""
    def __add__(self, other):
        return Row(a+b for a,b in zip(self, other, strict=True))

    def __sub__(self, other):
        return self + (-1)*other

    def __mul__(self, z):
        return Row(a*z for a in self)

    __rmul__ = __mul__

    def __truediv__(self, z):
        return self * (Q(1)/z)


n = 14
(c, q, z, u, eps, t, F, G, D, E, b, H, K, J) = [
    Row(Q(i == j) for j in range(n)) for i in range(n)]
k = Q(3, 2)


def eq(v):
    return [v, -1*v]


def comparisons(d, e, x):
    # H is residual entropy after reserving C for the pendant.
    # K is the ordinary conditional entropy of the other endpoint.
    forms = [q-c/4, c-q, z-q, 2*q-z, u-q, 3*q-2*u, F, G, D, b, E, eps,
             z/2-eps, 2*u-3*q+2*b, q+eps-u, 2*t-u, u-t, H-6*(c-q)/5]
    forms += eq(z-2*(eps+b)) + eq(c-2*D-3*eps-2*b)
    if d == 1:
        forms += eq(z-q) + eq(q+eps-u)
        forms += [q-2*D, q/4+Q('1.085')*D-Q('.915')*b-F]
    else:
        require(d == 2)
        forms += [z-6*D, z-q-2*D, z/3+9*D/8-Q('.915')*b-F]
    ell = 2*u-q-t
    if e == 2:
        forms += [2*t-2*u+q, t-3*(u-q), u-q-E, u-t-2*E,
                  E+2*u-c, E+2*u-c-2*q+z+D,
                  c+k*(c-2*u-E)+(k-Q(1,3))*(ell/2+E)-E/3-G]
    else:
        require(e == 3)
        forms += [c+k*(c-2*u)+3*ell/8-G,
                  c-k*(2*q-z-D)+5*ell/8-G, c+5*ell/8-G]
    V = H+c+Q('1.755')*eps
    P = (c-eps)/2
    forms.append(J-x*H-(1-x)*K)
    for i in range(25, 71, 5):
        a = Q(i,100)
        tangent = (1/high-upper_log(a))*c
        slope = 1/(a*low)
        forms += [V-tangent+slope*q, K-tangent+slope*q, K-tangent+slope*t]
        for j in (18,25,32,40,50,60,70):
            w = Q(j,100)
            forms.append(w*V+(1-w)*K-tangent+slope*q
                         -phi(w)*(c-t)-phi(1-w)*(c-P))
    return forms
def gap(rows, target):
    # Subtract a nonnegative combination giving the exact same
    # nonconstant part as the target. Find coefficients by elimination.
    m = len(rows)
    a = [[v[i] for v in rows]+[target[i]] for i in range(1,n)]
    for j in range(m):
        p = next(i for i in range(j,n-1) if a[i][j])
        a[j], a[p] = a[p], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n-1):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    for j in range(m):
        coefficient = a[j][-1]
        require(coefficient >= 0)
        target = target-coefficient*rows[j]
    require(not any(target[1:]) and target[0] > 0)
    return target[0]


def endpoint(d, e, x, tau, ids):
    X = Q(x,100)
    forms = comparisons(d, e, X)
    rows = [forms[int(i)] for i in ids.split()]
    return gap(rows, J-X*(1+tau)*F-(1-X)*(1+1/tau)*G)


def constants():
    # .584 < log2(3/2) < .585, 4 log2(5/4) < 1.29, 1/ln(2) < 1.45.
    require(2**584 < Q(3,2)**1000 < 2**585)
    require(Q(5,4)**400 < 2**129 and 1/low < Q('1.45'))
    for size in (5,6,7):
        # 2 to the power of five times the convex difference in Section 4.
        ratio = Q(size**(5*size) * 2**6, 2**(11*size)) / Q(3,2)**(15*size-60)
        require(ratio == 1 if size == 6 else ratio > 1)


def main():
    constants()
    done = {(d,e):0 for d in (1,2) for e in (2,3)}
    count = 0
    print("types   x range (%)    lower gaps (millionths)")
    for line in Path(__file__).with_name("bases.txt").read_text().splitlines():
        head, left, right = line.split("|")
        d,e,i,j,z = map(int,head.split())
        require(i == done[d,e] and i < j <= 100 and z > 0)
        a = endpoint(d,e,i,Q(z,100),left)
        b = endpoint(d,e,j,Q(z,100),right)
        print(f"{d} {e}     {i:2} .. {j:3}         {int(a*10**6):5} {int(b*10**6):5}")
        count += 2
        done[d,e] = j
    require(all(i == 100 for i in done.values()))
    print(f"PASS  {count} endpoint comparisons")


if __name__ == "__main__":
    main()
