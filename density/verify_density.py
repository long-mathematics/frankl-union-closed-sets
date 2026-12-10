"""Exact checks for Frankl's conjecture at density 17/48, research draft.

Python 3 standard library. Arithmetic verification and regression checks
supplement the written proof. No formal verification is claimed.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def require(condition):
    if not condition:
        raise ArithmeticError("exact check failed")


def profile(x):
    """Twice the Takagi function at a rational, using the exact periodic tail."""
    seen = {}
    y, total, scale = x, F(0), F(1)
    while y not in seen:
        seen[y] = total, scale
        total += 2*scale*min(y,1-y)
        y = (2*y) % 1
        scale /= 2
    offset, starting_scale = seen[y]
    return offset + (total-offset)/(1-scale/starting_scale)


def run():
    m = F(7,24)
    R = F(13,576)
    require((1-m)/2 == F(17,48))
    require(2*m*(1-2*m)>2*m*m)
    require(m*m - F(1,16) == R)
    require(2*m*m<F(1,4))
    require(F(1,4) - 2*m*m - (m-F(1,4))**2 == F(5,64))
    # Equation (9) and the four-exception argument
    p = 1 + F(5,64)/R
    H = 64*R*p
    lam = p-F(1,5)
    require(p == F(58,13) and H == F(58,9))
    gaps = {}
    for k in (6,8):
        gaps[f"size_{k}"] = lam-F(2,9*(k-2))*(comb(k,2)+8*H)
    gaps["size_10_squared"] = lam**2-45*H/16
    gaps["two_sets"] = 2*lam - (12+8*(H+1))/9
    gaps["common_triple"] = 5*lam - (30+8*(H+12))/9
    gaps["five_set"] = 5*lam - (30+24*H)/9
    # Indicator of agreement has the stated eight coefficients
    for bits in product([-1,1],repeat=4):
        check = 1 + sum(bits[i]*bits[j] for i in range(4) for j in range(i))
        check += bits[0]*bits[1]*bits[2]*bits[3]
        require(check == 8*int(len(set(bits)) == 1))
    require(F(3,8)-m == F(1,12))
    require(32*R+32*(F(7,64)-F(11,144)) == F(16,9))
    def s(r):
        return (32*r-1)*(1+F(5,64)/r)+F(16,9)+F(1,5)
    low = F(19,1000)
    gaps["small_R"] = -s(low)
    require(s(R)==F(48,65)<F(739,1000))
    gaps["final"] = low/5-4*F(739,1000)**3/432
    require(min(gaps.values())>0)
    # Additional exact samples of the recursive inequality of Section 4
    # The paper establishes the result on the entire continuous triangle.
    n = 768
    values = [profile(F(i,n)) for i in range(n+1)]
    count = 0
    for i in range(n//3,2*n//3+1):
        for j in range(i-n//3, n-i+1):
            require(values[i]+values[j]>=F(4*i,n))
            if i>=7*n//12:
                a = 4*i-2*n
                b = min(2*n-4*j,4*j-n)
                require(n//3 <= a <= 2*n//3 and a-n//3 <= b <= n-a)
                require(4*(values[i]+values[j]-F(4*i,n))
                        == values[a]+values[b]-F(4*a,n))
            count += 1
    def g(y):
        return 2*y+profile(y)
    require(g(F(9,32))+g(F(13,32)) == F(31,8))
    require(g(F(1,3))+g(F(3,8)) == 4)
    return {"threshold":"17/48", "status":"passed",
            "positive_margins":{k:str(v) for k,v in gaps.items()},
            "triangle_grid_points":count}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
