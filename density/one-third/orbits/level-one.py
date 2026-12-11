"""Exact inequalities for the application of Lei Yu's level-one bound."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def normal_bounds(z):
    # The rational constants follow by squaring and bounding pi.
    c_lo, c_hi = F(39894,100000), F(39895,100000)
    assert 2*F(355,113)*c_lo**2 < 1 < 2*F(333,106)*c_hi**2
    terms = [(-z*z/2)**j/factorial(j) for j in range(16)]
    density = c_lo*sum(terms), c_hi*sum(terms[:-1])
    integrated = [z*a/(2*j+1) for j,a in enumerate(terms)]
    tail = F(1,2)-c_hi*sum(integrated[:-1]), F(1,2)-c_lo*sum(integrated)
    return density,tail


def lift_check(n):
    size = 1 << n
    for h in product((-1,0,1), repeat=size):
        # b=-1 reflects every x bit; the output compares the signed value to b.
        true = [(x,b) for x in range(size) for b in (-1,1)
                if h[x if b==1 else x^(size-1)] == b]
        assert len(true) == sum(v != 0 for v in h)
        assert sum(b for x,b in true) == sum(h)
        for i in range(n):
            assert sum(1-2*((x>>i)&1) for x,b in true) == sum(v*(1-2*((x>>i)&1)) for x,v in enumerate(h))
    return 3**size


if __name__ == '__main__':
    w = F(7,5)
    density,tail = normal_bounds(F(26,25))
    assert tail[1]<F(3,20) and (w*density[0])**2>F(21,200)
    density,tail = normal_bounds(F(389,250))
    assert tail[0]>F(5,84) and w*density[1]<F(1,6)
    print('Certified four strict Gaussian comparisons with rational arithmetic.')
    print(f'Checked the signed-derivative lift on {lift_check(2)+lift_check(3)} ternary functions.')
