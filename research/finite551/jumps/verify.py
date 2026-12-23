"""Rational endpoint checks for one-coordinate erasure."""
from fractions import Fraction as Q
from math import factorial

def log_upper(x):
    assert x>=1
    t=(x-1)/(x+1)
    z=t
    s=0
    for i in range(60):
        s+=2*z/(2*i+1)
        z*=t*t
    return s+2*z/(121*(1-t*t))

def ratio_upper(w):
    z=Q('8.32')*w-Q('3.27')*w*w
    assert 0<=z<=2
    return sum(z**i/factorial(i) for i in range(20))+2*z**20/factorial(20)

def main():
    p=Q('.406')
    for k,weight,before in [(3,'.070','.018'),(4,'.200','.018'),(7,'.060','.155'),(8,'.120','.155'),(9,'.150','.155')]:
        a,b=k*(1-p),p
        cost=a*log_upper(1+b/a)+b*log_upper(1+a/b)
        w=Q(weight)
        bound=Q(before)+cost/k+Q('.018')*ratio_upper(w)
        ceiling=-(-bound*100000//1)
        print(k,weight,before,ceiling)
        assert ceiling<40000
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
