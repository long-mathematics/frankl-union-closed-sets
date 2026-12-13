"""Rational interval checks for the perturbation on a finite grid."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def log_bounds(x):
    assert x>0
    if x==1:
        return Q(0),Q(0)
    if x<1:
        u,v=log_bounds(1/x)
        return -v,-u
    if x>2:
        u,v=log_bounds(x/2)
        a,b=log_bounds(Q(2))
        return u+a,v+b
    z=(x-1)/(x+1)
    u=sum(2*z**j/j for j in range(1,26,2))
    return u,u+2*z**27/(27*(1-z*z))


def entropy(p):
    values=[log_bounds(1/x) for x in p]
    return tuple(sum(x*v[j] for x,v in zip(p,values)) for j in range(2))


@cache
def data(p):
    score=tuple(sum(y*(x-y)/(x+y) for y in p) for x in p)
    assert sum(x*r for x,r in zip(p,score))==0
    var=sum(x*r**2 for x,r in zip(p,score))
    terms=[(x*y*(x-y)/(x+y), log_bounds(x/y)) for x in p for y in p if x>y]
    D=tuple(sum(coef*v[j] for coef,v in terms) for j in range(2))
    assert 2*var<=D[0] and 0<D[0]
    return score,D,entropy(p)


def check(p,mass):
    score,D,(lo,hi)=data(p)
    t=2*mass/3
    high=tuple(x*(1+t*r) for x,r in zip(p,score))
    low=tuple(x*(1-t*r) for x,r in zip(p,score))
    assert all(u+v==2*x for x,u,v in zip(p,high,low))
    for a in (high,low):
        assert sum(a)==1 and min(a)>0 and tuple(sorted(a))==a
    # Upper bounds on the nine product entropies by the higher tilt in each pair.
    hp,hm=entropy(high),entropy(low)
    gain=mass**2*(lo-(5*hp[1]+3*hi+hm[1])/9)
    cost=2*mass*(hi-(hp[0]+lo+hm[0])/3)
    assert gain-cost>=4*mass**3*D[1]/27
    return gain-cost


def main():
    laws=set()
    for k in range(2,6):
        for v in product(range(1,5),repeat=k):
            if min(v)!=max(v):
                laws.add(tuple(Q(x,sum(v)) for x in sorted(v)))
    count=0
    for p in sorted(laws):
        for a in [Q(1,16),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
            check(p,a)
            count+=1
    print("Distinct nonuniform probability lists",len(laws),"perturbations",count)
    p=tuple(Q(x,9) for x in [1,1,2,2,3])
    a=Q(1,2)
    diff=check(p,a)
    v=data(p)[1][0]
    print("Example guaranteed gain times 10^6, rounded down",10**6*4*a**3*v//27)
    print("Direct lower bound times 10^6, rounded down",10**6*diff//1)


if __name__=="__main__":
    main()
