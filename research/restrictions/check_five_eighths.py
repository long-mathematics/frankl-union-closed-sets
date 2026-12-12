"""Rational checks for the strict five-eighths restriction bound. Python 3.10+."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ZERO, ONE = F(0), F(1)
U, V = F(".6931"), F(".6932")
c0, b = F(".477"), F(".8")
theta0, delta0 = F(5, 8), F(".6781")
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

def check_cost():
    assert -lg(theta0)[0] < delta0
    for j in range(200):
        lo,hi = theta0+F(j,4800), theta0+F(j+1,4800)
        assert -(c0-3*(lo-theta0))*lg(1-hi)[0] < -lg(hi)[1]
    assert hi == F(2,3)
    assert F("1.208") > (1+up(F(2)))/2
    assert 1+lg(F(".92"))[0] > F(".875")
    assert lg(F(".92")/F(".08"))[1] < F("3.524")
    for t in theta0, F(2,3):
        c = c0-3*(t-theta0)
        assert F("1.208")*c*F("3.524") < 4*(1-t)/V
        assert 3*F(".6") < 1/(t*V)
    for d in [3,4,5]:
        p0, w = F(1,2**d), F(".001")
        assert lg((1-w)/(1-p0))[0] > tang[d]
        assert lg(w*(1-p0)/(p0*(1-w)))[0] > -8
        assert c0*8 < 2**d/(3*V)
    print("Cost and relative entropy bounds passed")

tang = {3:F(".191"),4:F(".091"),5:F(".044")}

def pair_bound():
    n = 256
    minimum=ONE
    for i in range(n):
        a, h = F(i,n), F(i+1,n)
        y = 1/(1+a*a)
        low = 1/(1+h*h)
        u = h/(1+h*h)
        m = (a+a*a)/(1+a*a)
        z = min(F("2.8"), F(".875")/h)
        gain = m*(z/2 - V*z*z/8)
        for r,s in ((4,6),(6,4),(2,7),(7,2)):
            r,s = F(r,10),F(s,10)
            R, S = r*y, s*(1-low)
            loss = qlog(R+S,1)-qlog(R,0)-qlog(S,0)
            gap = 1-2*u+entlo(y)-loss + c0*gain - delta0
            assert gap>0,(i,r,s,gap)
            minimum=min(minimum,gap)
    print("Pair intervals", n, "minimum gap in millionths", int(10**6*minimum))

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
        gain = root(c)*sum(root(i) for i,j in ranges)*c0*tang[3]
        correction = min(c*g1, *(cost(l,h) for l,h in ranges))
        # Matrices have two equal entries; use the rearrangement inequality.
        r,s,t = a*e,a*c,e*c
        A = 1-min(F(".9")*r+s+t,F(".8")*r+F("1.1")*(s+t),
                  F(".9")*(r+s)+F("1.2")*t)
        return W+gain+correction-lg(alpha)[1]+div(1-A/alpha)>delta0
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
            if not ((P[i]>>j)&1 or (P[j]>>i)&1):
                r=b
            elif P[i]==P[j]:
                k=P.count(P[i])
                r=min(2*(2**(k-1)-1+b)/(2**k-1),1+2*b/2**P[i].bit_count())
            else:
                if P[j]>>i&1:
                    i,j=j,i
                r=F(1,2)+b/2**P[i].bit_count()+b/2**max(1,P[j].bit_count()-1)
            M[i][j]=M[j][i]=r/2
        rows = [sum(row)/n for row in M]
        a = sum(rows)/n
        l = 2*up(sum((x-a)**2 for x in rows))
        h = max(sum(abs(x-F(1,2)) for x in row) for row in M)
        mu = c0*tang[n]
        P0 = 1-mu/n-h/((n-1)*a*U)
        Q = mu*up(F(n-1,n))+l*up(F(1,n-1))/(a*U)
        R = mu-lg(a)[1]-delta0
        assert P0>0 and 4*P0*R>Q*Q,(P,P0,Q,R)
        minimum=min(minimum,R-Q**2/(4*P0))
    assert count=={4:354,5:6941}[n]
    print("Mask size",n,"preorders checked",count,
          "minimum gap in millionths",int(10**6*minimum))

if __name__ == "__main__":
    check_cost()
    pair_bound()
    triple_bound()
    core_check(4)
    core_check(5)
