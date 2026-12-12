"""Exact three-generator check. Standard library only, assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")

# All probability bounds have denominator 59*48, enough for b/16, (1+b)/3.
B = F(50,59)
C = F(277,1000)
DEN = 59*48
UNIT = 10**10
N = 2**16
MU = F(111,1000)
DELTA = F(762,1000)

def ln(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    p = 2*sum(z**k/k for k in range(1,22,2))
    return p,p+2*z**23/(23*(1-z*z))

U,V = ln(F(2))
assert F(".6931") < U < V < F(".6932")
assert 2*U/(8*F(".59")) > C

@lru_cache(None)
def lg(n,m):
    """Floor enclosure for log_2(N/n+C*m), in units of 1/UNIT."""
    if not n:
        return 0
    y = F(N,n)+C*m
    k = 0
    while y >= 2:
        y /= 2
        k += 1
    return k*UNIT+int(UNIT*ln(y)[0]/V)

@lru_cache(None)
def root(n):
    return isqrt(n*UNIT**2//N)

def cases():
    # P[j] is a bit mask of the cores containing C_j. Labels are 0,1,2.
    for P in ((1,2,4),(5,2,4),(5,2,5),(7,2,4),(7,6,6),
              (5,6,4),(7,6,4),(7,7,4)):
        e = [[int(bool(P[j]>>k&1)) for k in range(3)] for j in range(3)]
        r = [[0]*3 for j in range(3)]
        for j in range(3):
            m = P[j].bit_count()
            a = P.count(P[j])
            for k in range(3):
                if j == k:
                    continue
                if e[j][k]:
                    r[j][k]=min(F(1,2)+B/2**m,(2**(a-1)-1+B)/(2**a-1))
                else:
                    r[j][k]=B/2**max(1,m-1)
        if P not in ((5,6,4),(7,6,4),(7,7,4)):
            yield P,'general',e,r
            continue

        # C_2 is strictly greatest. A difference within the lower pair has
        # a point also belonging to an outside generator, in one orientation.
        if P != (7,7,4):
            z = [row[:] for row in r]
            z[1][0]=B/4
            yield P,'shared',e,z
        # The part unique to 2 has a point shared with >=2 outsiders.
        z = [row[:] for row in r]
        z[2][0]=z[2][1]=B/4
        yield P,'many',e,z
        # A collision on an ordinary lower generator requires a fixed outsider.
        z = [row[:] for row in r]
        for j in [0,1]:
            for k in range(3):
                if e[j][k] and k!=j:
                    z[j][k]=F(1,2)+B/2**(1+P[j].bit_count())
        yield P,'few',e,z

def coefficients(e,r):
    rows = []
    for j in range(3):
        k,l = (j+1)%3,(j+2)%3
        a,b = r[k][j]*DEN,r[l][j]*DEN
        assert a.denominator == b.denominator == 1
        a,b = int(a),int(b)
        lo,hi = max(0,a+b-DEN),min(a,b)
        u,w = e[k][j],e[l][j]
        rows.append((k,l,u,w,DEN-a-b,a,b,lo,hi))
    return rows

def test(rows):
    # The score and target are in units of 1/(1000*N*UNIT^2*DEN).
    def fits(X,Y):
        L=3*UNIT**2-sum(root(y)+1 for y in Y)**2
        L=max(0,L)
        gain = root(min(X))*sum(root(x) for x in X)
        target = ((DELTA.numerator*(1000//DELTA.denominator)*UNIT**2
                     -111*gain-1000*L)*N*DEN)
        if target<0:
            return True
        total = 0
        for j,(k,l,u,w,A,a,b,lo,hi) in enumerate(rows):
            if X[j]==0:
                continue
            # events on k,l equal 00,10,01,11. The fourth cost is zero.
            c00 = lg(Y[j],u+w)
            c10 = lg(N-X[l],w)
            c01 = lg(N-X[k],u)
            total += X[j]*(A*c00+a*c10+b*c01+min(lo*(c00-c10-c01),hi*(c00-c10-c01)))
        return total*1000*UNIT>target

    todo = [(0,0,N,0)]
    cells = depth = 0
    while todo:
        i,j,s,d=todo.pop()
        k=N-i-j
        if k<0:
            continue
        X=(i,j,max(0,k-2*s))
        Y=(min(i+s,N-j),min(j+s,N-i),k)
        if fits(X,Y):
            cells+=1
            depth=max(depth,d)
            continue
        assert s>1, (X,Y)
        s//=2
        for a in [i,i+s]:
            for b in [j,j+s]:
                todo.append((a,b,s,d+1))
    return cells,depth

if __name__=='__main__':
    t0=F('.59')
    assert ln(1/t0)[1] < DELTA*U
    assert ln(F(999,875))[0] > F('.191')*V
    assert F(7,999)>F(1,256)
    for t in (t0,F(5,8)):
        c=F('.585')-F('3.5')*(t-t0)
        assert c*V < 1-t
        assert F('.191')*F('3.5')*t*V < 1
    assert F('.585')*F('.191')>MU
    count=0
    for P,key,e,r in cases():
        cells,depth=test(coefficients(e,r))
        print(P,key,cells,depth,flush=True)
        count+=cells
    print("Total terminal cells",count)
