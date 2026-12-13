"""Exact intersection identities and logarithmic Gram matrices, no numerical logs."""
from itertools import combinations_with_replacement
from math import comb,prod
from fractions import Fraction
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import families, upper


def hit(m,k):
    """exp(weight) for any k-subset of the m-1 points other than the top."""
    # Expand (1-u)^k. All coefficients sum to zero.
    return prod(Fraction(m-k+j)**((-1)**(j+1)*comb(k,j)) for j in range(k+1))


def integral_coefficients():
    for m in range(2,17):
        assert all(hit(m,k)>1 for k in range(1,m))
        for a in range(1,m+1):
            # Total exponential weight of subsets hitting an a-row family with the top.
            powers = [0]*(m+1)
            for k in range(1,m):
                for j in range(k+1):
                    powers[m-k+j] += (comb(m-1,k)-comb(m-a,k))*(-1)**(j+1)*comb(k,j)
            assert powers[2:]==[int(i==a) for i in range(2,m+1)]


def main():
    integral_coefficients()
    print("Positive hit weights and norms up to",16,"rows")
    pairs=strict=equal_size=0
    for f in families(4):
        if len(f)<2 or f[0]:
            continue
        for a,b in combinations_with_replacement(upper(f),2):
            A,B=set(a),set(b)
            m,n=len(a),len(b)
            k,u=len(A&B),len(A|B)
            assert {x|y for x in a for y in b}==A&B
            assert k*u<=m*n<=min(m,n)*u
            if not (A<=B or B<=A):
                assert k*u<m*n<min(m,n)*u
                strict+=1
                equal_size+=(m==n)
            else:
                assert k*u==m*n==min(m,n)*u
            assert (u*u>m*n)==(a!=b)
            pairs+=1
    print("Upper pairs",pairs,"incomparable",strict,"of equal size among those",equal_size)
    # Empty set and two disjoint nonempty rows and their union.
    # The cardinality-only test cannot distinguish the two single-branch upper sets.
    assert 1<Fraction(4,3)<2
    assert (Fraction(3,2))**2>2


if __name__=="__main__":
    main()
