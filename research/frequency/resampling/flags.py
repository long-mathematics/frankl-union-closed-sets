"""Verify the three forecast types in the aligned resampling lemma."""
from fractions import Fraction as F
from functools import cache
from math import isfinite

# Logarithms are enclosed in units of 10^-14. All acceptance tests use integers.
S = 10**14
R = 10**10
D = 154
powers = [75, 25, 25, 75]
kap = F(77,100)
x = F(643,1000)
v = x/(1+x)
a, b, m, o = map(lambda n: F(n,10**8), (99844480,120961216,112263504,82670464))
s, w, theta = map(lambda n: F(n,10**8), (20080445,45753579,11205137))

def require(ok, what):
    if not ok:
        raise ArithmeticError(what)

def small_log(y):
    require(1 <= y <= 2, "normalized logarithm")
    z = (y-1)/(y+1)
    n,d = z.numerator,z.denominator
    # Even at z=1/3 the remainder in 2*atanh(z) is below 1/S.
    l = sum((2*S*n**j)//(j*d**j) for j in range(1,37,2))
    return l,l+19

log2 = small_log(F(2))

@cache
def bounds(y):
    require(y > 0, "positive log argument")
    k = y.numerator.bit_length()-y.denominator.bit_length()
    r = y / F(2)**k
    if r < 1:
        k -= 1
        r *= 2
    l,u = small_log(r)
    return l+k*log2[k<0], u+k*log2[k>=0]

def lo(y):
    return bounds(y)[0]

def hi(y):
    return bounds(y)[1]

def ent(t):
    if t in (0,1):
        return 0
    return -t*hi(t)-(1-t)*hi(1-t)

# For each class, store z_0, sum_{j>0} z_j, conditional masses on
# labels 1,2,3, three feature values, and the signed mixed indicator.
cells = {
    "A": (a,b,[v,v,1-2*v],[s,s,-2*v*s/(1-2*v)],0),
    "M": (0,m,[x,0,1-x],[w,0,-x*w/(1-x)],1),
    "W": (0,m,[0,x,1-x],[0,w,-x*w/(1-x)],-1),
    "O": (0,o,[0,0,1],[0,0,0],0)
}

def weights(first,second):
    a0,z,r,h,t = cells[first]
    a1,y,p,k,u = cells[second]
    require(sum(r)==sum(p)==1 and min(r+p)>=0,"probability vectors")
    f = 1+theta*t*u
    b0,cs = 0,[]
    for i in range(3):
        for j in range(3):
            g = f*(1+h[i]*k[j])
            require(g>0,"positive kernel")
            coeff = z*y*r[i]*p[j]*g
            if i<2 and j<2:
                cs.append(coeff)
            else:
                b0 += coeff
    require(b0>0,"empty pattern")
    return a0*a1,b0,cs

def certify(label,A,B,C):
    # Only C_i with positive coefficients can carry mass.
    keep = [i for i,c in enumerate(C) if c]
    n = 0
    depth = 0
    margin = 10**30
    if not keep:
        require(A==0 and B<=1, "constant case")
        print(label, "constant, upper bound", B)
        return
    def box(l,r,q,d):
        nonlocal n,depth,margin
        n += 1
        depth = max(depth,d)
        mid = (l+r)/2
        odds = mid/(1-mid)
        y = float(odds)
        # Floating point only proposes an interior probability vector.
        for _ in range(30):
            vals = [float(C[i])*((y+q[j])/(1-q[j]))**(powers[i]/D)
                    for j,i in enumerate(keep)]
            total = sum(vals)+float(B)
            q = [u/total for u in vals]
        require(all(isfinite(t) for t in q),"finite proposal")
        mstar = [F(max(1,round(R*t)),R) for t in q]
        tail = 1-sum(mstar)
        require(tail>0 and min(mstar)>0,"trial simplex")
        left = D*hi(A) if A else 0
        common = 0
        candidates = [D*hi(B/tail)]
        for i,t in zip(keep,mstar):
            if A:
                left += powers[i]*hi((odds+t)/odds)
            common += powers[i]*hi(1-t)
            candidates.append(D*hi(C[i]/t)+powers[i]*hi((odds+t)/(1-t)))
        right = common+max(candidates)
        surplus = min((sum(powers)-D)*ent(t)-t*left-(1-t)*right for t in (l,r))
        if surplus >= 0:
            margin = min(margin,surplus)
            return
        require(A>0 and d<23, (label, l, r, surplus))
        box(l,mid,q,d+1)
        box(mid,r,q,d+1)

    box(F(0), F(int(A>0)), [.15]*len(keep), 0)
    print(label, n, "interval tests, depth", depth, "scaled margin >=", int(margin))

def main():
    require(sum(powers)==200 and max(powers)*2 <= D and kap*sum(powers)==D,"powers")
    require(0<theta<1, "alignment parameter")
    for i,first in enumerate(cells):
        for second in list(cells)[:i+1]:
            certify(first+second,*weights(first,second))
    g = x*x
    AA = 2*kap*(ent(g)+g*lo(a)+(1-g)*lo(b))
    AM = 2*kap*lo(m)
    OO = 2*kap*lo(o)
    require(AA-2*AM+OO>0, "quadratic convexity")
    c = (1+kap)*(-x*lo(x)-(1-x)*lo(1-x))
    p = F(598,1000)/x
    value = p*p*AA+2*p*(1-p)*AM+(1-p)**2*OO-c*p
    slope = 2*p*(AA-2*AM+OO)+2*(AM-OO)-c
    require(value>S*F(47,10**6) and slope>0,"quadratic margin")
    print("PASS at q >= 0.598, surplus at least", int(value), "/", S)

if __name__=="__main__":
    main()
