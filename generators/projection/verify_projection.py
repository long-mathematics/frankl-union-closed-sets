"""Projection recursion with integer upward rounding for absence at every point."""
from math import comb
from fractions import Fraction as R

if not __debug__:
    raise RuntimeError("Enable assertions.")
scale=10**14
def up(x):
    return R(-(-x*scale//1),scale)
def solve(D,K,L):
    """Sizes from K+t to L+t, all integer t>=0, maximum degree D."""
    b=1-R(1,2**(D-1))
    cutoff={2:1,3:1,4:9,5:25}[D]
    C=lambda r,h: 1-(1-b**h)**r
    for r in range(1,D):
        assert C(r,cutoff+1)*(L) <= C(r,cutoff)*(L-1)
    Z={}
    for s in range(1,K+1):
        def bound(d):
            total=prod=R(1)
            for j in range(1,min(d,s-cutoff)+1):
                B=max(Z[s-j][r]*C(r,s-j) for r in range(1,D))
                if D==5: B=up(B)
                prod*=(1-B)**(L-1)
                total+=comb(d,j)*prod*(1-b**(s-1))**(d-j)
                # A downward rounded lower bound for this product is sufficient.
                prod=R((prod*scale)//1,scale)
            return up(1/total)
        Z[s]=[R(1)]+[bound(r) for r in range(1,D)]
    return 1-bound(D)

if __name__=="__main__":
    for D,K,L,p in [(2,3,3,'.5283'),(3,10,10,'.5352'),(3,11,11,'.6385'),
                    (3,12,12,'.7167'),(3,13,13,'.7705'),(3,14,14,'.8055'),
                    (3,15,15,'.8276'),(3,16,16,'.8416'),(3,11,14,'.5081'),(3,12,18,'.5315'),
                    (3,13,25,'.5086'),(3,14,33,'.5156'),(4,29,31,'.5059'),(5,74,74,'.5621')]:
        ans=solve(D,K,L)
        print('D, minimum, maximum, lower:',D,K,L,ans,float(ans))
        assert ans>R(p)
    print('PASS')
