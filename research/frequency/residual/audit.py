"""Separate interval replay. Run in a SageMath Python environment."""
from sage.all import RealIntervalField, QQ

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

I = RealIntervalField(128)
a = I(2).log()


def h(x):
    return -x*x.log()-(1-x)*(1-x).log()


def hp(x):
    return ((1-x)/x).log()


def verify(l, r, fn, depth=0):
    if fn(I(l, r)):
        return 1
    assert depth < 25, (l, r)
    m = (l+r)/2
    return verify(l, m, fn, depth+1)+verify(m, r, fn, depth+1)


def contact(x):
    s = x**8
    p = s*(2*x-1)
    assert 2*p > 1
    f = h(p)
    fp = 2*s*hp(p)
    fpp = -4*s**2/(p*(1-p))
    beta = (a+f-x*fp)/(h(x)-x*hp(x))
    alpha = fp-beta*hp(x)
    peak = 1/(1+(-alpha/beta).exp())
    return (0 < beta < 2*s and 2*s*peak > 1 and
            alpha*peak+beta*h(peak) < 2*a and
            fpp+beta/(x*(1-x)) > 0)


def run(n):
    # Use a wider bracket in the n=8 case and exact nodes for n>8.
    L = (I("0.926889") if n == 8 else (-a/(n+1)).exp())
    H = (-a/(n+2)).exp()
    stop = 1-QQ(1)/(18*(n+2))
    assert L < H < stop
    if n == 8:
        assert 10*h(L)+(1-L).log() > 0
        q = I("0.9269")
        assert 10*h(q)+(1-q).log() < 0
    else:
        assert (n+2)*h(L)+(1-L).log() < 0
    assert H**n*(2*H-1) < I(1)/2 and stop**n < I("0.995")**8
    for q in (L, H):
        y = I(stop)
        assert (q/y)**n*(2*q-1)*h(y**n) > a*(q/y)*h(y)/h(q)

    def comparison(z):
        p = z**n*(2*z-1)
        if 2*p <= 1:
            return True
        for q in (L, H):
            if (q/z)**n*((q/z)*(h(p)+a)-a) <= 0:
                return False
            if not (q/z)**n*((q/z)*(h(p)+a)-a) > a*(q/z)*h(z)/h(q):
                return False
        return True

    return verify(H.lower().exact_rational(), stop, comparison)


print("Sage contact boxes", verify(QQ(942)/1000, QQ(995)/1000, contact))
for n in range(8, 19):
    print("n", n, "Sage comparison boxes", run(n))
