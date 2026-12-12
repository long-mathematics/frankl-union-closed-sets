"""Exact checks for the strict half bound. Run with Python 3.10 or newer.

Logarithm, square-root and preorder routines adapted from check_five_eighths.py
in long-mathematics/frankl-union-closed-sets at 092d517.
All decimal inputs are rational. There is no floating-point decision.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ZERO, ONE = F(0), F(1)
U, V = F(".6931"), F(".6932")
delta0 = F(".585")
SCALE = 10**10

def ln_series(x):
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    p = 2*sum(u**j/j for j in range(1, 22, 2))
    return p, p+2*u**23/(23*(1-u*u))

a2, b2 = ln_series(F(2))
assert U < a2 < b2 < V

@lru_cache(None)
def lg(x):
    """Lower and upper bounds on log2(x)."""
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    l, h = ln_series(x)
    return k+F(l*SCALE//b2, SCALE), k+F(h*SCALE//a2+1, SCALE)

@lru_cache(None)
def root(x):
    return F(isqrt(x.numerator*SCALE**2//x.denominator), SCALE)

def up(x):
    return root(x)+F(1,SCALE)

def qlog(x, side):
    return ZERO if not x else x*lg(x)[side]

def entlo(x):
    return -qlog(x,1)-qlog(1-x,1)

def preorders(n):
    if n==1:
        yield (1,)
        return
    for P in preorders(n-1):
        bit=1<<(n-1)
        for A in range(bit):
            if any(P[i]&A and not (1<<i)&A for i in range(n-1)):
                continue
            for D in range(bit):
                if any(((1<<i)&D and P[i]&D!=P[i]) or ((1<<i)&A and P[i]&D!=D)
                       for i in range(n-1)):
                    continue
                yield tuple(P[i]+bit*((A>>i)&1) for i in range(n-1))+(D+bit,)


def constants():
    assert lg(F(3, 2))[1] < delta0
    assert lg(F(10, 7))[1] < F(".515")
    assert lg(F(7, 5))[1] < F(".515")
    assert lg(F(11, 8))[1] < F(".46") < F(7, 16)+1/(64*V)
    assert F(".18")*lg(F(10, 3))[1] < F(".315") < -lg(F(4, 5))[1]
    assert lg(F("2.1"))[1]+F(".315") < F("1.39")
    assert 1+1/(4*V)>F("1.36")
    assert 2*root(F("1.39"))>F("1.36")+F("2.5")*F(".39")
    assert F("1.496")-up(F("1.39"))>F(".315")
    for f in [F(".2"),F(".5")]:
        assert lg(F("1.05")-f/2)[1] < F(".18")*lg(1-f)[0]
    assert lg(F(98,75))[0]>F(".385")
    assert lg(F(6,98))[0]>-F("4.04")
    assert F(".18")*F("4.04") < 2/(3*V)
    assert F(".18")*F(".385") > F(".069")
    assert F(19,32)+F(13,32*6)<F(2,3)
    assert F(13,32)<F(2,3)*5*U
    assert lg(F(8,3))[0]+F(13,8)>3
    # Sections 13 and 14, including the four-generator endpoint.
    assert lg(F(5,4))[1] < F(".322")
    assert lg(F(9,8))[1] < F(".17")
    assert 5 < 8*U
    for w in [ONE,F("1.322")]:
        assert 1-(w-1)/8-w/(2*(w-1)+F("1.5")) > F(".322")
    assert F(".5")-F("1.322")/8>F(".334")
    assert F(".75")/(F(".75")+lg(F(3))[1])>F(".31")
    assert lg(F(8,3))[0]>F("1.26")
    assert F(".4375")-F(".26")-F(".17")>0
    print("Entropy costs, tangents and endpoint estimates passed")

def pair_bound():
    n = 1024
    minima = [ONE,ONE]
    for i in range(n):
        # t=sqrt((1-x)/x) ranges over [a,b], where x is the larger weight.
        a,b=F(i,n),F(i+1,n)
        high,low=1/(1+a*a),1/(1+b*b)
        u=b/(1+b*b)
        w=(a+a*a)/(1+a*a)
        entropy=entlo(high)
        for r,s in [(12,19),(19,12),(8,22),(22,8)]:
            R,S=r*high/32,s*(1-low)/32
            loss=qlog(R+S,1)-qlog(R,0)-qlog(S,0)
            raw=1-2*u+entropy-loss
            for mode,gap in enumerate((raw-F(".515"), raw+F(".069")*w-delta0)):
                assert gap>0,(mode,i,r,s,gap)
                minima[mode]=min(gap,minima[mode])
    print("Pair intervals",n,"orientations per interval",4)
    print("Raw and corrected pair margins in millionths",*(int(10**6*m) for m in minima))

def triple_bound():
    alpha = F(".64")
    def div(x):
        return x/(V if x>=0 else U)
    @lru_cache(None)
    def gap(x):
        return max(ZERO, lg(alpha/x)[0]+div(x/alpha-1))
    g1 = gap(ONE)
    def cost(l,h):
        if l==0 or l<=alpha<=h:
            return ZERO
        return l*gap(h if h<alpha else l)
    def cert(a,b,c,d):
        # Largest X in [a,b], smallest Y in [c,d], middle Z.
        e = max(c,1-b-d)
        f = min(b,1-a-c)
        if e>f or e>b or f<c:
            return True
        ranges = [(a,b),(e,f),(c,d)]
        W = sum(max(ZERO,root(l)-up(j))**2
                for (l,h),(i,j) in combinations(ranges,2))
        correction = min(c*g1, *(cost(l,h) for l,h in ranges))
        # Use the decreasing partial sums bound on the pair coefficients.
        r,s,t = a*e,a*c,e*c
        A = 1-(13*r+16*s+17*t)/16
        return W+correction-lg(alpha)[1]+div(1-A/alpha)>delta0
    stack=[(F(1,3),ONE,ZERO,F(1,3),0)]
    count=depth=0
    while stack:
        a,b,c,d,j=stack.pop()
        if cert(a,b,c,d):
            count+=1
            depth=max(j,depth)
            continue
        assert j<40,(a,b,c,d)
        if j%2==0:
            m=(a+b)/2
            stack.extend([(a,m,c,d,j+1),(m,b,c,d,j+1)])
        else:
            m=(c+d)/2
            stack.extend([(a,b,c,m,j+1),(a,b,m,d,j+1)])
    print("Triple rectangles", count, "maximum bisection depth", depth)

def core_check(n):
    count=0
    minimum=ONE
    for P in preorders(n):
        if len(set(P))==1:
            continue
        count+=1
        M=[[ZERO]*n for _ in range(n)]
        for i in range(n):
            M[i][i]=ONE

        for i,j in combinations(range(n),2):
            def r(i,j):
                m=P[i].bit_count()
                if P[i]>>j&1:
                    k=P.count(P[i])
                    return min(F(1,2)+F(3,4*2**m),F(1,2)+F(1,4*(2**k-1)))
                return min(F(1,2),F(3,2*2**m))
            M[i][j]=M[j][i]=(r(i,j)+r(j,i))/2
        rows = [sum(row)/n for row in M]
        a = sum(rows)/n
        l2 = 4*sum((x-a)**2 for x in rows)
        h = max(sum(abs(x-F(1,2)) for x in row) for row in M)
        P0=F(2,3)*U*(n-1)-h
        R=F(2,3)-a
        assert P0>0 and 4*P0*R>l2
        minimum=min(minimum,R-l2/(4*P0))
    assert count=={4:354,5:6941}[n]
    print("Mask size",n,"preorders checked", count,
          "minimum gap in millionths",int(10**6*minimum))


if __name__ == "__main__":
    constants()
    pair_bound()
    triple_bound()
    core_check(4)
    core_check(5)
