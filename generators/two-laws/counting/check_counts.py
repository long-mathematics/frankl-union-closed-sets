"""Verify integer inequalities in the generator counting note, no dependencies."""
from math import comb

def checks(k, d, a=1, c=2):
    assert 0 < a <= c and 2 <= d <= 2**k
    count = 0
    for b in range(1, k+1):
        for r in range(k-b+1):
            s = r + (b if b > 1 else 0)
            value = (d-1)*((c-a)*d*s + (a*k if b > 1 else 0))
            for j in range(int(b == 1), r+1):
                value += comb(r, j)*((d-1)*(a*(k-b)-c*b)+2*a*(k-d)*j)
                assert value >= 0, (k,d,a,c,b,r,j,value)
                count += 1
    return count

if __name__ == '__main__':
    total = 0
    for k in range(2,9):
        stop = (2**(k-1) + k - 3)//(k-1)
        count = sum(checks(k,d) for d in range(2,stop))
        total += count
        print('k =', k, '  first degree covered by transversal test =',stop,'  prefix checks =',count)
    print('Total prefix checks for k at most 8 =', total)
    extra = [(9, range(4,7),1,2), (9,[7],3,5), (9,range(25,30),3,8),
             (9,range(30,32),1,4), (10,range(4,6),1,2), (10,[6],4,7),
             (11,[4],1,2),(11,[5],2,3),(12,[4],1,2),(12,[5],7,10),
             (13,[4],1,2),(14,[4],2,3),(15,[4],2,3)]
    print('Extra prefix checks =',sum(checks(k,d,a,c) for k,ds,a,c in extra for d in ds))

def mixed_checks(k):
    from fractions import Fraction as F
    from math import isqrt
    p = 1+F(k-1,5)
    eta = {0:0}
    for r in range(1,k):
        R = 2**(r-1)
        root = F(isqrt(2*(k-1)*10000**2//R),10000)
        eta[r] = min((4*(k-1)-p)/R-2,2*root-F(1,R)-2)
    values=[]
    for b in range(1,k+1):
        for r in range(k-b+1):
            value = p*(r+(b if b>=2 else 0))+(k if b>=2 else 0)
            for j in range(int(b==1),r+1):
                value += comb(r,j)*(k-3*b+eta[r]*j)
                assert value>=0, (k,b,r,j,value)
                values.append(value)
    print('Mixed rank at edge size',k,'  prefixes =',len(values),'  lower bound =',min(values))

if __name__ == '__main__':
    for k in range(3,7):
        mixed_checks(k)
