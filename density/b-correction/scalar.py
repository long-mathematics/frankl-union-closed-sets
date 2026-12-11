"""Finite dyadic profiles, conditional deletion cuts, and the odd-mass obstruction."""
from fractions import Fraction as Q
from functools import cache

@cache
def internal(k):
    if k == 0:
        return 0
    j = k.bit_length()-1
    top = 1 << j
    return j*top//2 + k-top + internal(k-top)


def boundary_target(n, k):
    return (n+1)*k-2*internal(k)


def g(x):
    # The orbit under doubling mod 1 is finite for rational x.
    y = x
    terms = []
    positions = {}
    while y not in positions:
        positions[y] = len(terms)
        terms.append(2*min(y,1-y))
        y = (2*y)%1
    start = positions[y]
    prefix = sum(v/2**j for j,v in enumerate(terms[:start]))
    repeat = sum(v/2**j for j,v in enumerate(terms[start:]))
    return 2*x + prefix + repeat/(2**start*(1-Q(1,2)**(len(terms)-start)))


def main():
    assert g(Q(1,3)) == g(Q(3,8)) == 2
    for j in range(1,11):
        assert g(Q(1,3)+Q(1,6*4**j)) == 2
        m = Q(7,24)+Q(1,3*4**(j+2))
        nu = m-Q(1,4)
        c,d=(1-m-nu)/2,(1-m+nu)/2
        assert d==Q(3,8) and c<Q(1,3) and g(c)+g(d)<4
    print("Checked rational violations of the two-section scalar test approaching m=7/24 from above.")
    print("n, consecutive member counts at or just below floor(2^n/3) excluded IF the B-corrected inequality holds:")
    for n in (5,6,10,15,20,25,30,40,60,100):
        N=1<<n
        k=N//3
        while k>1 and boundary_target(n,k)+n-1+2*(k-1).bit_count()>N:
            k-=1
        print(n,N//3-k)


if __name__ == "__main__":
    main()
