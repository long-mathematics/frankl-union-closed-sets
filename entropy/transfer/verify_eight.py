"""Exact arithmetic for the eight-cluster bound and entropy constants."""
from fractions import Fraction as F
from itertools import combinations

if not __debug__:
    raise RuntimeError('Do not disable assertions.')

A, L, b = 110687060904, 90002882342, 900
p0 = F(".38509156")
def slack(e):
    return (A+b)*e-b-L*e*e

elo = F('0.00000000813103167869884')
ehi = F('0.00000000813103167869886')
assert slack(elo) < 0 < slack(ehi)
assert A+b > 2*L*ehi
plo, phi = p0/(1-elo), p0/(1-ehi)
assert F('.38509156313119169') < plo < phi < F('.38509156313119170')
assert 1+1/(1-2*plo) > F('5.3512905894878128')
assert F('0.385091') < plo and phi < F('0.385092')
assert 3*plo>1 and 5*phi<2
assert 8*plo>3 and 13*plo>5
n = 6
rows=[]
def row(I, c):
    rows.append([F(int(i in I)) for i in range(1,n+1)] + [F(c)])
for i in range(1,n+1):
    row([i+1],0)
    rows[-1][i-1] -= 1
row(range(1,n+1),1)
for I in [[1],[2,3],[4,5,6]]:
    row(I,F('.385092'))
for I in [[1,2],[1,3,4],[2,3,4,5],[3,4,5,6]]:
    row(I,F('.614909'))

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def line(eq):
    # Parametrize all solutions of the 5 equalities by one free variable.
    mat=[r[:] for r in eq]
    pivot=[]
    for j in range(n):
        k=len(pivot)
        i=next((i for i in range(k,n-1) if mat[i][j]),None)
        if i is None:
            continue
        mat[i],mat[k]=mat[k],mat[i]
        mat[k]=[v/mat[k][j] for v in mat[k]]
        for h in range(n-1):
            if h!=k and mat[h][j]:
                mat[h]=[v-mat[h][j]*w for v,w in zip(mat[h],mat[k])]
        pivot.append(j)
    if len(pivot)!=n-1:
        return
    t=next(j for j in range(n) if j not in pivot)
    a=[F(0)]*n
    d=[F(0)]*n
    d[t]=F(1)
    for j,r in zip(pivot,mat):
        a[j],d[j]=r[-1],-r[t]
    lo,hi=F(0),F(1)
    for r in rows:
        u,v=dot(r,d),r[-1]-dot(r,a)
        if u>0:hi=min(hi,v/u)
        elif u<0:lo=max(lo,v/u)
        elif v<0:return
    if lo>hi:return
    def val(y):
        x=[a[i]+y*d[i] for i in range(n)]
        tail=1-sum(x)
        if mode==1: return dot(x,x)+tail*tail
        if mode==2: return dot(x,x)+x[-1]**2+(tail-x[-1])**2
        return dot(x,x)+tail*x[-1]
    yield val(lo)
    yield val(hi)
    second=val(1)+val(-1)-2*val(0)
    if second<0:
        mid=(val(-1)-val(1))/(2*second)
        if lo<mid<hi:yield val(mid)

# Two weighted-count disjunctions. The first branch implies [1,6].
base=rows[:]
values=[]
for branch in [([1,5],), ([2,4,5],[1,6]), ([2,4,5],[2,3,6]), ([2,4,5],[2,4,5,6])]:
    rows=base[:]
    for I in branch:
        row(I,F('.385092'))
    this=rows[:]
    for mode in ([0] if branch[-1] != [2,4,5,6] else [1,2,3]):
        rows=this[:]
        if mode==1: # tail <= x_6
            rows.append([F(-1)]*5+[F(-2),F(-1)])
        if mode==2: # x_6 <= tail <= 2x_6
            rows.append([F(1)]*5+[F(2),F(1)])
            rows.append([F(-1)]*5+[F(-3),F(-1)])
        if mode==3: # tail >= 2x_6
            rows.append([F(1)]*5+[F(3),F(1)])
        values.extend(v for eq in combinations(rows,n-1) for v in line(eq))
print(len(values),'endpoint or stationary values, maximum',max(values))

assert max(values)==F(118417429459,500000000000)
upper=F('.236835')
assert max(values)<upper
kupper=(1-elo)*(A+b-2*L*elo)/plo
sigma = F('.47')*(1-upper-ehi**2)-2*ehi
assert sigma > F('.35855')
gain=((1-upper)*L*(1-ehi)**2 + 9997917658*sigma)/kupper
assert gain>F('.25144')
assert 2*gain/(1-2*plo)**2 > F('9.5215')
print('PASS. Frequency coefficient > .25144, linear correction > 9.5215')
