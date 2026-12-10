"""Exact rational certificate for the symmetric triangle bound.
No nonstandard libraries or numerical estimates are used.
"""
from collections import defaultdict
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

class Polynomial(dict):
    """Six-variable polynomials indexed by exponent tuples."""

    def __add__(left, right):
        result = Polynomial(left)
        for key, value in right.items():
            result[key] = result.get(key, 0) + value
        return result

    def __neg__(self):
        return Polynomial((k, -v) for k, v in self.items())

    def __sub__(left, right):
        return left + (-right)

    def __mul__(left, right):
        if not isinstance(right, Polynomial):
            return Polynomial((k, v * right) for k, v in left.items())
        result = defaultdict(int)
        for i, a in left.items():
            for j, b in right.items():
                result[tuple(x+y for x, y in zip(i,j))] += a*b
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 1
        return self if n == 1 else self * (self**(n-1))


def certify():
    def positive(poly, strict=False):
        assert poly and all(v >= 0 for v in poly.values())
        if strict:
            # Positive values at both vertices ensure strict positivity.
            n = max(sum(k) for k in poly)
            assert poly[0,0,0,0,n,0] > 0 and poly[0,0,0,0,0,n] > 0

    v = [Polynomial({tuple(int(i==j) for j in range(6)):1}) for i in range(6)]
    L,R = v[4:]
    H = L+R
    d = L*F(3,8) + R*F(21,50)
    t = F(12,25)*H
    den = 2*(6*d*t - d*H - t*H)
    num = 12*d**3 - 6*d**2*t - 8*d**2*H + 6*d*t*H + d*H**2 - t*H**2
    positive(den, True)
    positive(num, True)
    positive(t*den - 2*num, True)
    positive(t*num + num*d - d*d*den + F(1,20)*(t-d)*den*H)
    positive(4*t*(t*den-2*num)*den - ((2*t-F(7,20)*H)*den-num)**2)
    half = H*F(1,2)
    O = (0*H,)*3
    A = (0*H,0*H,d)
    B = (0*H,F(1,2)*d,F(1,2)*d)
    C = (F(1,6)*H,)*3
    D = (half-d,half-d,2*d-half)
    E = (half-d,F(1,2)*d,F(1,2)*d)
    W = sum(v[:4], Polynomial())
    for face in [(O,A,D,E),(O,A,E,B),(O,C,D,E)]:
        a,b,c = [sum((Q[i]*w for Q,w in zip(face,v)), Polynomial())
                 for i in range(3)]
        x,y,z = b+c,a+c,a+b
        T = t*W
        def term(x,y,z):
            h = T*num*W + num*x*W - x*x*den
            return h * (y+z-T) * (T-y) * (T-z)
        rhs = term(x,y,z) + term(y,z,x) + term(z,x,y)
        lhs = (den*(x*x+y*y+z*z)-3*t*num*W*W)*(T-x)*(T-y)*(T-z)
        positive(rhs-lhs)
    print('Verified the symmetric triangle bound on [3/8, 21/50].')

if __name__ == '__main__':
    certify()
