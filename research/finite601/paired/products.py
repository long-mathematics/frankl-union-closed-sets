"""Products of rank-count inequalities in sections."""
from sections import cell, comb, integer, intersects, plus
from paired import improve
from limits import sizes
from limits import cap
from itertools import combinations
from fractions import Fraction
from functools import cache
@cache
def comparisons(lo,hi):
    """The two output groupings for each of the seven lengths, in order."""
    rows=tuple(r for r in improve(lo,hi) if r.get((710,0),0)>0)
    assert len(rows)==14
    return rows

def forms(lo,hi):
    E={(1,0):1}
    L={(1,a):1 for a in sizes(14)}
    U={(2,a):1 for a in range(2,15)}
    P={(0,a):1 for a in range(3,15)}
    M=plus((1,L),(1,U))
    H=plus((1,L),(-1,U),(-1,E))
    # twice the sum of deficits.
    D=plus((1,{(x,a):15-2*(a+(x==2)) for x,a in M}),(-15,E))
    c=plus((1,E),(-1,{(1,14):1}))
    R=plus((1,P),(-5,E))
    yield 'one',E
    yield 'center',c
    yield 'deficit',H
    yield 'edges',R
    yield 'lower',plus((1,M),(-lo,E))
    yield 'upper',plus((-1,M),(hi,E))
    yield 'all',D
    yield 'others',plus((1,D),(-1,H))
    yield 'coatom',plus((1,{(1,14):1}))
    yield 'global',plus((1,D),(-150,E),(10,{(1,14):1,(2,13):1}))
    # use (2*deg of point) <= family size - 1
    for a in range(3,15):
        yield ('paired',a),{(0,a):1}
        yield ('minus',a),{(1,a):1,(0,a):-1}
        yield ('plus',a),{(2,a):1,(0,a):-1}
    yield ('plus',2),{(2,2):1}
    for a in (3,4,14):
        N={(1,a):1,(2,a-1):1}
        yield ('cap',a),plus(({3:3,4:68,14:15}[a],E),(-1,N))
        if a==14:yield 'coatoms',plus((1,N),(-12,E))
    for a in range(3,14):
        b=cap(a,13)
        yield ('low',a),plus((b,E),(cap(a,14)-b,{(1,14):1}),(-1,{(1,a):1}))
    # any positive section and occupied exterior of F_0 are UC
    for lo0,J,label in [(3,L,'low'),(2,U,'high'),(3,P,'paired'),(2,plus((1,L),(1,U),(-1,P)),'union')]:
        for a in range(lo0,14):
            yield ('shadow',label,a),plus((comb(14,a+1),E),*((-(14-a)*w if b==a else a*w,{(t,b):1})for (t,b),w in J.items()if b==a or b==a+1))
@cache
def C(hi,x,y):
    p,a=x;q,b=y
    return plus(*[(1,cell(hi,p,a,q,b,h)) for h in intersects(a,b,14)])
def prod(hi,f,g):
    return plus(*[(u*v,C(hi,x,y)) for x,u in f.items()for y,v in g.items()])
def center(hi):
    X=dict(forms(601,hi))
    B=plus((1,X['edges']),(5,X['one']),(1,X['deficit']))
    return integer(plus((30,prod(hi,X['center'],B)),(-1,prod(hi,X['one'],X['all']))))
def products(hi,lo=601):
    assert 601<hi<=929
    F=dict(forms(lo,hi))
    yield center(hi)
    for a in range(3,15):
        J=prod(hi,F['center'],F['paired',a])
        T=plus((1,J),(-3*comb(15,a),{(309,a,d):1 for d in range(1,16-a)}))
        if T:
            yield integer(T)
            yield integer(plus((-1,T)))
    for x,y in combinations(F,2):
        if not any(isinstance(i,str) or i[0]=='cap' for i in (x,y)):
            continue
        row=prod(hi,F[x],F[y])
        if row and min(row.values())<0:
            yield integer(plus((-1,row)))
    # Add the directional deficit term to both kinds of entropy comparisons.
    edge=plus((1,F['edges']),(5,F['one']))
    extra=prod(hi,F['deficit'],edge)
    for r in comparisons(lo,hi):
        z=r[710,0]
        yield integer(plus((1,r),(Fraction(28*z,25*10**7),extra)))
