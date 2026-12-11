"""Exact checks for the intersection transfer and all small union-closed families."""
from fractions import Fraction
from itertools import combinations
from math import comb
from functools import reduce
from operator import and_

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def kappa(c,r):
    assert type(c) is type(r) is int and c>=1 and 2<=r<=c+1
    q=r*c//(r-1)
    return Fraction(comb(q,r),q-c)


def closed(family):
    return all(a|b in family for a in family for b in family)


def test_scalar():
    count=0
    for c in range(1,101):
        for r in range(2,c+2):
            value=kappa(c,r)
            for d in range(0,4*c+11):
                assert value*max(0,d-c)<=comb(d,r)
                count+=1
            assert value==min(Fraction(comb(d,r),d-c) for d in range(c+1,4*c+11))
        assert kappa(c,2)==2*c-1
    print('Exact scalar comparisons passed',count)


def test_families():
    tested=0
    for n in range(1,5):
        for mask in range(1,1<<(1<<n)):
            family={a for a in range(1<<n) if mask>>a&1}
            if not closed(family):
                continue
            m=len(family)
            degrees=[sum(bool(a>>i&1) for a in family) for i in range(n)]
            # The half-frequency theorem on at most four points is checked
            # directly here, so B(c)=2c needs no external result in this test.
            assert family=={0} or 2*max(degrees)>=m
            for r in range(2,5):
                assert sum(comb(d,r) for d in degrees)==sum(reduce(and_,rows).bit_count() for rows in combinations(family,r))
            for c in range(1,m+1):
                assert m<=2*c+sum(max(0,d-c) for d in degrees)
                for r in range(2,min(c+1,4)+1):
                    lhs=kappa(c,r)*(m-2*c)
                    rhs=sum(comb(d,r) for d in degrees)
                    assert lhs<=rhs
            for block in range(1<<n):
                fibers={}
                for a in family:
                    fibers.setdefault(a&~block,set()).add(a&block)
                assert all(closed(g) for g in fibers.values())
                for c in range(1,min(m,6)+1):
                    rhs=sum(comb(sum(bool(a>>i&1) for a in g),2) for g in fibers.values() for i in range(n) if block>>i&1)
                    assert (2*c-1)*(m-2*c*len(fibers))<=rhs
            tested+=1
    print('Union-closed families and all coordinate fibers passed',tested)


if __name__=='__main__':
    test_scalar()
    test_families()
