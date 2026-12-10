"""Exact arithmetic audit for the 91/256 density argument.

Run with Python 3 and no external packages. This checks numerical claims
and the finite interpolation table, not the proof's symbolic reasoning.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def require(condition):
    if not condition:
        raise ArithmeticError("failed exact inequality")


def G8(i):
    # 256 times the degree-eight truncation of the boundary profile at i/256
    return 2*i + 2*sum(min(i % (1 << k), (1 << k) - i % (1 << k))
                        for k in range(1, 9))


def run():
    m = F(37, 128)
    R = F(345, 16384)
    q, h = F(1, 4), F(1, 8)
    require(2*m*(1-2*m) > 2*m*m)
    require((1-m)/2 == F(91, 256))
    require(m*m - h/2 == R)
    require(q - 2*m*m - (m-q)**2 == F(1333, 16384))
    require(2*m*m < q)
    # Charge for removing a signed four-coordinate agreement indicator
    for bits in product([-1, 1], repeat=4):
        indicator = int(len(set(bits)) == 1)
        check = 1 + sum(bits[i]*bits[j] for i in range(4) for j in range(i)) \
                + bits[0]*bits[1]*bits[2]*bits[3]
        require(check == 8*indicator)
    x = F('.093')
    M = x*x
    for cap, tau, upper, eps in [(m, F('.095'), F('.01344'), F('.079')),
                                 (F('.28'), h, F('.008275'), F('.04'))]:
        require(cap*cap - h/2 - x/4 + F(1, 64) <= upper)
        require(upper <= eps*(q-eps))
        require(tau*tau + upper + 6*eps*eps < F(1, 16))
    require(F(3, 8) - m == F(11, 128) > F(1, 16))
    require(F(3, 8)-F('.28') == F('.095'))
    require(R < 4*M)
    r, b, K = F('.01486'), F('.0974'), 43
    require(R + M < 2*r)
    require(3*R < 5*r)
    require(r < b*(q-b) and K*(q-b)**2 > 1)
    require(4*comb(4,2)/F((4-2)**2) == 6)
    require(4*comb(6,2)/F((6-2)**2) == F(15,4))
    # The remaining difference between lower and upper bounds is concave
    gaps = []
    for t in [F(0), R]:
        upper = 3*K*t*(t+M) + 4*(F(1,64)-F(K,4096))
        lower = F(1333,16384) + t
        require(upper < lower)
        if t == R:
            require(upper < F('.10121') < F('.1024') < lower)
        gaps.append(str(lower-upper))
    # Grid vertices including both slanting sides
    require(256*(1-m) == 182 and 256*h == 32)
    require((182-32)//2 == 75)
    rows = []
    vertices = 0
    for i in range(75, 87):
        J = list(range(182-i, i+33))
        vertices += len(J)
        low = min(G8(j) for j in J)
        require(G8(i) + low >= 1024)
        rows.append([i, G8(i), low, G8(i)+low])
    require([a[1] for a in rows] == [470,472,478,480,482,480,490,496,502,504,510,512])
    require([a[2] for a in rows] == [554,552,550,544,544,544,542,536,534,528,522,512])
    require(G8(72)+G8(104) == 992) # scalar limit example
    return dict(status="passed", threshold="91/256", endpoint_gaps=gaps,
                grid_vertices=vertices, minimum=sum(min(rows, key=lambda r:r[3])[1:3]),
                headings=["i","H(i)","L(i)","sum"], rows=rows)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
