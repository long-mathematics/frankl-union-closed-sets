"""The split examples and the top-row split, checked with integer powers."""
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def closed(n):
    families = [()]
    for x in reversed(range(1<<n)):
        families += [(x,)+a for a in families if all((x|y) in a for y in a)]
    return families[1:]


def count(a,b):
    return len({x|y for x in a for y in b})


def score(a,b,i):
    # Numerator and denominator for exp(|a||b| s_i).
    z = [x for x in a if not x&i]
    o = [x for x in a if x&i]
    m,n,u,v = len(a),len(b),len(z),len(o)
    k = sum(not y&i for y in b)
    assert u*v
    return (count(a,b)**(m*n)*(u**u*v**v)**k,
            (count(z,b)**u*count(o,b)**v)**n*m**(m*k))


def example(k):
    return [tuple(x for x in range(1<<k) if (x>>j)&1)+((2<<k)-1,)
            for j in range(k)]


def bad(t, exclude_self):
    for j,a in enumerate(t):
        assert all((x|y) in a for x in a for y in a)
        for i in range(len(t)+1):
            if i==j:
                continue
            p,q = zip(*(score(a,b,1<<i) for b in t if not exclude_self or a!=b))
            assert prod(p)<prod(q)


def top(a,b,z):
    # 2^(m*n times the difference in the top-row inequality), in bits.
    m,n = len(a),len(b)
    assert a[-1]==2*z-1 and all(not x&z for x in a[:-1])
    free = a[-2] & ~a[0]
    missing = sum((free&~y).bit_count() for y in b)
    h = sum(not y&z for y in b)
    return (count(a,b)**(m*n)*(m-1)**(m*h),
            count(a[:-1],b)**((m-1)*n)*count(a[-1:],b)**n*2**missing*m**(m*h))


def main():
    small,large = example(3),example(4)
    bad(small,True)
    bad(large,False)
    print("Strictly negative averages with separate laws",9,"with one law",16)
    checks = 0
    for a in large:
        for b in large+[(x,) for x in range(32)]:
            p,q = top(a,b,16)
            assert p>=q
            checks += 1
    print("Five-point comparisons including singleton partners",checks)
    inputs = closed(4)
    assert len(inputs)==4959
    a = tuple(range(8))+(15,)
    for b in inputs:
        p,q = top(a,b,8)
        assert p>=q
    print("Four-point top-row comparisons",len(inputs))
    b = (8,9,12,13,31)
    assert all((x|y) in b for x in b for y in b)
    p,q = top(large[0],b,16)
    assert p<q
    print("Failure with an extra forced point",b)


if __name__=="__main__":
    main()
