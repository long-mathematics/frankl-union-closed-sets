"""Exact comparisons with direct unions on small, possibly nonclosed supports."""
from check import orders,power,S
from math import comb
from random import Random

def audit():
    rng=Random(43317)
    tests=0
    for n in (2,3,4,7,10,15,16,17,18,19,20,21,22,23,24):
        for trial in range(24):
            w=[rng.randrange(0,12) for _ in range(n)]
            if trial%4==0:w=[1]*n
            if trial%4==1:w=[0]*(n-1)+[1]
            W=sum(w)
            if W==0:continue
            X=[rng.randrange(1<<n) for _ in range(10)]
            a=[rng.randrange(1,100) for _ in X]
            A=sum(a)
            def wt(row):return sum(t for i,t in enumerate(w) if row>>i&1)
            s=[wt(x) for x in X]
            Y=[(u*v,W-wt(x|y)) for x,u in zip(X,a) for y,v in zip(X,a)]
            for k in sorted(set(b for b,_,_ in orders)):
                # Multiply the moment inequality by (n-1) A^2 W^(2k).
                lhs=sum(r*t**k for r,t in Y)*W**k
                zero=sum(r*(W-t)**k for r,t in zip(a,s))
                two=sum(r*t*(W-t)**(k-1) for r,t in zip(a,s))
                assert (n-1)*(lhs-zero**2)>=comb(k,2)*two**2
                tests+=1
    print('Compared the trace inequality with direct unions',tests)
    tests=0
    for k in sorted({d for b,_,_ in orders for d in (b,b-1)}):
        for i in range(1001):
            a,b=power(i*S//1000,k)
            assert a*1000**k<=S*(1000-i)**k<=b*1000**k and b-a<=1
            tests+=1
    print('Checked directed power evaluations',tests)
