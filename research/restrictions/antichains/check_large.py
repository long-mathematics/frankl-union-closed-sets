"""Rational checks for the antichain estimate in mask sizes four and up."""
from pathlib import Path
from runpy import run_path
from functools import lru_cache
from itertools import permutations

base = run_path(str(Path(__file__).with_name("bounds.py")))
F, lg, U, V, root, up, preorders = (base[k] for k in
                                    ("F","lg","U","V","root","up","preorders"))
if not __debug__:
    raise RuntimeError("Enable assertions")
t0, c0 = F(".59"), F(".585")
b = 1/(2*t0)
mu = {3:F(".191"),4:F(".091"),5:F(".044"),6:F(".021")}

def check_KL():
    for n in (3,4,5,6):
        w=F(".001")
        r=F(1,2**n)
        assert lg((1-w)/(1-r))[0]>mu[n]
        assert lg(w*(1-r)/(r*(1-w)))[0]>-8
        assert 2**n*(1-t0)/V>8*c0
    print("Relative entropy tangents and costs passed")

def directional(P):
    n=len(P)
    R=[[F(0)]*n for _ in range(n)]
    for i,p in enumerate(P):
        k=P.count(p)
        m=p.bit_count()
        for j in range(n):
            if i==j:
                R[i][j]=F(1)
            elif p>>j&1:
                R[i][j]=min(F(1,2)+b/2**m,F(1,2)+(b-F(1,2))/(2**k-1))
            else:
                R[i][j]=b/2**max(1,m-1) if P[j]>>i&1 else b/2
    return R

def variants(P):
    # The two exceptional types are tested in fixed label order.
    if len(P)==4:
        for perm in permutations(range(4)):
            Q=tuple(sum(((P[i]>>j)&1)<<k for k,j in enumerate(perm)) for i in perm)
            if Q==(1,3,5,9):
                R=directional(Q)
                R[1][2]=R[0][2]=b/4
                yield Q,R
                R=directional(Q)
                for j in (1,2,3):
                    R[j][0]=F(1,2)+b/16
                yield Q,R
                return
            if Q==(1,3,5,11):
                R=directional(Q)
                R[3][2]=R[1][2]=R[0][2]=b/4
                yield Q,R
                return
    yield P,directional(P)

@lru_cache(None)
def rate(a,n,k):
    if not k:
        return F(0)
    # Lower bound for (-2 ln s + s - 1)/k, with s <= 1.
    t=2*U/(t0*2**n)
    s=min(F(1),2/(1+root(1+4*t*a*k)))
    v=(-2*U*lg(s)[1]+s-1)/k
    assert v>0
    return F(int(v*10**7),10**7)

def variance_test(P,R):
    n=len(P)
    M=[[(R[i][j]+R[j][i])/2 for i in range(n)] for j in range(n)]
    rows=[sum(row)/n for row in M]
    a=sum(rows)/n
    h=max(sum(abs(x-F(1,2)) for x in row) for row in M)
    g=[]
    for i in range(n):
        lower=[j for j,p in enumerate(P) if i!=j and p>>i&1]
        g.append(rate(a,n,len(lower))*sum(1-R[j][i] for j in lower))
    z=[v-2*t/a for v,t in zip(g,rows)]
    zm=sum(z)/n
    m=mu[n]*c0
    A=(1-m/n)*U-h/((n-1)*a)
    B=m*V*up(F(n-1,n))+up(sum((v-zm)**2 for v in z)/(n-1))
    c=m+lg(t0/a)[0]
    C=c*(U if c>=0 else V)+sum(g)/n
    assert A>0 and 4*A*C>B*B,(P, A,B,C)
    return C-B*B/(4*A)

def core_tests(n):
    count=checks=0
    gap=F(1)
    seen=set()
    for P in preorders(n):
        if len(set(P))==1:
            continue
        assert P not in seen and all((p>>i&1) and all(not(p>>j&1) or P[j]&p==P[j]
                     for j in range(n)) for i,p in enumerate(P))
        seen.add(P)
        count+=1
        for Q,R in variants(P):
            checks+=1
            gap=min(gap,variance_test(Q,R))
    assert count=={4:354,5:6941}[n]
    print("Size",n,"preorders",count,"quadratics",checks,
          "margin in millionths of a nat",int(gap*10**6))

def directional_tests():
    gap=F(1)
    for n in range(6,30):
        a0=F(1,2)+b/2**n
        m6=c0*mu[6] if n==6 else F(0)
        alpha=1/F(n)+(1-F(1,n))*a0 if n==6 else t0
        for m in range(1,n+1):
            p=F(1,2)+b/2**m
            r=b/2**max(m-1,1)
            v=F(m-1,n-1)
            a=v*p+(1-v)*r
            assert a<=a0
            z=(p-r)*up((m-1)*(1-v))+(a0-a)*up(F(n-1,n))
            A=alpha*U*(1-m6/n)-(1-a0)/(n-1)
            B=z*up(F(1,n-1))+alpha*V*m6*up(F(n-1,n))
            c=lg(t0/alpha)[0]+m6
            C=alpha*(1+c*(U if c>=0 else V))-F(1,n)-a*F(n-1,n)
            assert A>0 and 4*A*C>B*B,(n,m,A,B,C)
            gap=min(gap,C-B*B/(4*A))
    print("Sizes 6 through 29, minimum scaled margin in millionths",int(gap*10**6))

def tail_test():
    assert F(1,2)+b/16<F(".553")
    assert b/2<F(".553")
    for m in (2,3):
        assert (m-1)*(F(1,2)+b/2**m-b/2)<F(".37")
    A=29*t0*U-F(".447")
    B=F(".37")
    C=t0-F(".553")-F(".817")/30
    assert A>0 and 4*A*C>B*B
    print("All sizes from 30 passed")

def separated_traces():
    # Section 12. The two halves meet at variance 0.12.
    a=F(".12")
    assert lg(1+F("1.5")*a)[1]<2*a
    assert 2*U*(1+F("1.5")*a)>F("1.5")
    assert (lg(F(3))[0]+lg(F(3,2))[0])/2+(2-F(15,8)/U)*a>1
    assert F(3,4)<3*U/2
    print("Incomparable high trace bounds passed")

if __name__=="__main__":
    separated_traces()
    check_KL()
    directional_tests()
    tail_test()
    core_tests(4)
    core_tests(5)
