"""Exact arithmetic for activation thresholds and selected upper-family profiles."""
from fractions import Fraction as Q
from itertools import product
from math import prod, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def constants():
    # 0.61804 is an upper bound for (sqrt(5)-1)/2.
    r = Q(61804,100000)
    assert r*r + r > 1
    assert 4*(2-2*r) > 3
    for cap, beta, n, u in [(Q(17,40),Q(3,4),27,Q(23,2)), (Q(809,2000),Q(39,50),64,25)]:
        assert 2*beta*(2*r-1+cap) <= 1
        assert n**beta.numerator >= u**beta.denominator
        assert (u-1)*(1/beta-2*r) >= 1
        print("cap",cap,"beta",beta,"n >=",n)


def uppers(rows):
    F=sorted(rows)
    def visit(k,A):
        if k<0:
            if A:
                yield A
            return
        x=F[k]
        yield from visit(k-1,A)
        if all(y in A or x|y!=y for y in F[k+1:]):
            yield from visit(k-1,A+(x,))
    yield from visit(len(F)-1,())


def verify(name,F,powers):
    # Each contribution (i,base,exponent) gives weight exponent*log(base).
    assert all(x|y in F for x in F for y in F)
    D=lcm(*(e.denominator for i,b,e in powers))
    terms=[(i,b,int(e*D)) for i,b,e in powers]
    assert all(b>0 for _,b,_ in terms)
    assert prod(b**e for _,b,e in terms)==len(F)**D
    for i in {i for i,b,e in terms}:
        assert prod(b**e for j,b,e in terms if i==j)>=1
    cnt=0
    for A in uppers(F):
        value=prod(b**(2*e*sum(not x>>i&1 for x in A)) for i,b,e in terms)
        assert value<=len(A)**(len(A)*D)
        cnt+=1
    print(name,"rows",len(F),"nonempty upper sets",cnt)


def entropy_terms(F, offset):
    # Entropy increment of each bit of a uniform row, scaled by 1/2.
    for i in range(max(F).bit_length()):
        for k,sign in [(i,1),(i+1,-1)]:
            bins={}
            for x in F:
                a=x & ((1<<k)-1)
                bins[a]=bins.get(a,0)+1
            for size in bins.values():
                yield (offset+i,Q(size),Q(sign*size,2*len(F)))


def examples():
    # A two-bit cube, then the nine-element block only at the top.
    K={0,*range(8,16)}
    F=set(range(4)) | {3 | y<<2 for y in K}
    verify("entropy weights",F,[(i,Q(2),1) for i in (0,1)]+list(entropy_terms(K,2)))
    # A non-principal condition, then a test on the entire second block.
    G={0,3,5,6,7}
    F={x | (y<<3) | (z<<6) for x,y,z in product(range(8),G,range(2))
       if (not y or x.bit_count()>=2) and (not z or y==7)}
    # Counts 8 -> 24 -> 28. The three equal block weights sum to log 3.
    verify("successive tests",F,[(i,Q(2),1) for i in range(3)]+
           [(i,Q(3),Q(1,3)) for i in range(3,6)]+[(6,Q(7,6),1)])
    # A negatively correlated event above a single pair.
    E={3,7}
    F=G | {x | 8 for x in E}
    assert min(Q(len(set(A)&E),len(A)) for A in uppers(G))==Q(1,3)
    assert 4**4*5**6>=3**3*7**6
    verify("negative correlation",F,[(i,Q(5),Q(1,3)) for i in range(3)]+[(3,Q(7,5),1)])


if __name__=="__main__":
    constants()
    examples()
