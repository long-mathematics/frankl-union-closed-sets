"""Exact multi-erasure bounds. All displayed ceilings are rounded up."""
from fractions import Fraction as Q
from math import factorial
from itertools import combinations

def ceil(x):
    return -(-x.numerator//x.denominator)

def low(x):
    assert x>=1
    a=0
    while x>=2:
        a+=1
        x/=2
    def series(t):
        z=(t-1)/(t+1)
        return sum(2*z**j/j for j in range(1,41,2))
    # Omitted part per logarithm <= 2*(1/3)^41 / (41*(1-1/9)).
    assert 0<=a<=12
    return Q(int((series(x)+a*series(Q(2)))*10**15),10**15)

def high(x):return low(x)+Q(2,10**15)

def ratio(w):
    z=Q('8.32')*w-Q('3.27')*w*w
    assert 0<=z<=2
    return Q(ceil((sum(z**i/factorial(i)for i in range(20))+2*z**20/factorial(20))*10**9),10**9)

def check_patterns(r):
    masks=range(1<<r)
    count=0
    for bits in range(1,1<<(1<<r)):
        Y=[s for s in masks if bits>>s&1]
        if not all(x|y in Y for x in Y for y in Y):continue
        missing=[x for x in masks if x not in Y and all(x|y in Y for y in Y)]
        for k in range(1,len(missing)+1):
            for T in combinations(missing,k):
                if not all(s|t in Y for s,t in combinations(T,2)):continue
                count+=1
                excess=k-min(y.bit_count()for y in Y)
                if excess<=0:continue
                assert r==3 and excess==1
                # For each possible maximizer two other lifts cost at most
                # one extra bit in the tilt ratio.
                for y in Y:assert sum((z&~y).bit_count()<=1 for z in Y)>=3
    print('Erased',r,'admissible nonempty selections',count)

def check(r,k,w):
    C=ratio(Q(w))
    R=(1+C)**r
    B=r*Q('.406')
    if r==3:B+=Q('.054')/low(1+2/C)
    a=Q('.616')
    b=B/k
    alpha=low(1+b/a)
    eta=max(((high(1+R/C)-alpha)*x+R*high(1+C/R))/
            (x*low(1+1/x)+low(1+x)) for x in (Q(1),C))
    assert eta>0
    bound=high(1+b/a)*a+high(1+a/b)*b+eta*Q('.018')
    result=ceil(10**5*bound)
    print(r,k,w,result)
    assert result<44000

def main():
    for r in (1,2,3):check_patterns(r)
    for args in [(1,3,'.200'),(2,5,'.070'),(2,6,'.180'),(2,7,'.200'),(3,8,'.025'),(3,9,'.095')]:
        check(*args)
    assert Q('1.618')*Q('.021')*Q('.440')>Q('8.4214')/599
    assert 599*Q('.440')*(Q('.044')*Q('.594')-Q('.050')*Q('.440'))>Q('1.07363')

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
