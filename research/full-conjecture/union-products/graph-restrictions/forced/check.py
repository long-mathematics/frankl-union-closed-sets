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


n = 13
(c, q, s, u, r, t, F, G, D, E, H, K, J) = [
    Row(Q(i == j) for j in range(n)) for i in range(n)]
k = Q(3, 2)


def local(kind, s, u, r, F, D):
    # Each returned form is nonnegative. The second endpoint swaps
    # (s,u), r with t, F with G and D with E.
    ans = [c-s, s-q, 2*q-s, 2*r-s, s-r, F, c-D, D]
    if kind == 2:
        ell = 2*s-q-r
        ans += [2*r-2*s+q, r-2*(s-q), s-q-D, s-r-D,
                D+2*s-c, D+2*s-c-2*q+u,
                c+k*(c-2*s-D)+(k-Q(1,3))*(ell/2+D)-D/3-F]
    else:
        require(kind == 3)
        ans += [c+k*(c-2*s)+Q(3,8)*(2*s-q-r)-F,
                c-k*(2*q-u)+Q(5,8)*(2*s-q-r)-F,
                c+Q(5,8)*(2*s-q-r)-F]
    return ans


def comparisons(d, e, x):
    y = 1-x
    forms = [q, c-q] + local(d,s,u,r,F,D) + local(e,u,s,t,G,E)
    forms.append(J-x*H-y*K)
    for i in range(25, 76, 5):
        z = Q(i,100)
        # Lower bound on the tangent to -log_2 at z.
        A = 1/high-upper_log(z)
        B = 1/(z*low)
        forms += [J-A*c+B*q-phi(x)*(c-t)-phi(y)*(c-r),
                  H-A*c+B*q, K-A*c+B*q, H-A*c+B*r, K-A*c+B*t]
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


def main():
    done = {(d,e):50 for d in (2,3) for e in (2,3)}
    count = 0
    print("types   x range (%)    lower gaps (millionths)")
    for line in Path(__file__).with_name("bases.txt").read_text().splitlines():
        *head, left, right = line.split("|")
        d,e,i,j,z = map(int,head)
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
