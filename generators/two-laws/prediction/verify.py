"""Exact comparisons for arbitrary overlaps in the two-law bound. Python 3.9+."""
from fractions import Fraction as Q
from math import comb, factorial
import json
from pathlib import Path
SCALE=10**15

def ceilq(x):
    return Q(-((-x*SCALE)//1),SCALE)

def root3(x):
    a,b=0,SCALE
    while Q(b,SCALE)**3<x:
        b*=2
    while b-a>1:
        c=(a+b)//2
        if Q(c,SCALE)**3>=x:
            b=c
        else:
            a=c
    return Q(b,SCALE)

def lnred(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    l=sum(2*z**j/j for j in range(1,40,2))
    u=l+2*z**41/(41*(1-z*z))
    return -ceilq(-l),ceilq(u)

L2,U2=lnred(Q(2))
def ln(x):
    x=Q(x)
    assert x>=1
    k=0
    while x>2:
        k+=1
        x/=2
    l,u=lnred(x)
    return l+k*L2,u+k*U2

def softhi(x):
    n=38
    assert abs(x)<n+2
    u=sum(x**i/factorial(i) for i in range(n+1))
    u+=abs(x)**(n+1)/factorial(n+1)/(1-abs(x)/(n+2))
    return ln(1+ceilq(u))[1]

def slope(x):
    a,b=ln(1+1/x)
    c,d=ln(1+x)
    return x*a-2*d,x*b-2*c

def check_const():
    p,q=Q(19099,100000),Q(191,1000)
    assert slope(p)[0]>0>slope(q)[1]
    assert (3*ln(1+q)[1])**3<Q(1582,1000)**3*p*p

def mul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def addterm(p,c,j,k):
    # add c*u^j*(1-u)^k
    for i in range(k+1):
        p[i+j]+=c*comb(k,i)*(-1)**i

def mean(p,a,b):
    return sum(c*(b**(i+1)-a**(i+1))/(i+1) for i,c in enumerate(p))/(b-a)

def lower(d,r,t):
    n=d-1
    p=[Q(0)]+[-comb(n,i)*(t-1)**i for i in range(1,n+1)]
    for j in range(n):
        c=comb(n,j)*t**j*root3((1-t**(n-j))**2)
        addterm(p,c,j,n-j)
    z=[Q(1)]
    for _ in range(r):
        z=mul(z,p)
    cost=Q(1582,1000)*root3(t*t*(1-t))*mean(z,Q(0),Q(1))
    return t*ln(1/t)[0]+(1-t)*ln(1/(1-t))[0]-cost

def upper(d,r,rows):
    n=d-1
    K=len(rows)
    gains=[Q(0)]*(d+1)
    for k,row in enumerate(rows):
        a,b=Q(k,K),Q(k+1,K)
        Z={(i,j):Q(v,1000) for (i,j),v in zip(
            [(i,j) for i in range(d) for j in range(d-i)],row)}
        assert len(row)==d*(d+1)//2
        for j in range(d):
            f,g=[Q(0)]*d,[Q(0)]*d
            for i in range(j+1):
                for h in range(n-j+1):
                    c=comb(j,i)*comb(n-j,h)
                    addterm(f,c*Z[i,h],i+h,n-i-h)
                    addterm(g,c*Z[i,h]**2,i+h,n-i-h)
            m=mean(f,a,b)
            V=(mean(g,a,b)+(r-1)*mean(mul(f,f),a,b))/r-m*m
            assert V>=0
            L=softhi(m)+V/8
            gains[j]+=(d-j)*L/(K*d)
            gains[j+1]+=(j+1)*(L-m)/(K*d)
    return gains[0],max(gains[1:])

if __name__=='__main__':
    check_const()
    print(' d   r    t      lower     upper     mean >')
    for d,r,K,T,Z in json.loads(Path(__file__).with_name('scores.json').read_text()):
        assert K==len(Z)
        L=lower(d,r,Q(T,1000))
        A,B=upper(d,r,Z)
        assert B>A and 2*L>A+B
        # certified floor rounded strictly down for weighted frequency
        count=-((-(L-A)*10**5)//(B-A))-1
        assert 10**5*(L-A)>count*(B-A)
        print('%2d  %2d  .%03d   .%06d   .%06d   .%05d' %
              (d,r,T,L*10**6//1,-((-(A+B)*10**6)//2),count))
