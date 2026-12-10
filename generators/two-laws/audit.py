"""Independent checks of the finite constants, layer formula and small systems."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def check_barrier():
    n=48
    b=n*(n+1)//2
    assert n*(b+2)*16 < 2**(n-1)
    assert 2*n*(b+2)**2*10**6 < 2**(n-1)
    assert (n+1)*(n+2)**2 < 2*n**3
    assert comb(n,3)==17296
    b12=sum(comb(150,j) for j in range(1,12))
    m12=2**150-b12
    assert 16*150*(b12+2)<m12 and 300*(b12+2)**2*10**6 < m12
    assert 139*11<2**11-1
    r,R=Q(99,100),Q(101,100)
    u=Q(4,1000)
    assert u**2/(2*(1+u))>Q(1,10**6)
    assert (1-u)/(1+u)>r and (1+u)/(1-u)<R
    z=r/(2+r)
    assert 2*sum(z**j/j for j in (1,3,5))>Q(68,100)
    a,b,c=Q(35,100),Q(46,100),Q(15,100)
    assert 6*Q(68,100)*(Q(68,100)-a)>R
    def s(x): return (r-x)/(1+x)
    def G(x,y): return 3*((x+2*y)*s(y)+y*s(x))
    assert min(G(a,0),G(b,R),G(0,c))>R
    assert s(c)>c*(1+r) and b>3*c
    print("Independent-block obstruction verified at the lower endpoint n = 48")

def check_layers():
    for g in range(2,101):
        for r in range(1,g):
            a=(g+2*r)//(r+1)
            assert a<=g-r+1
            y=sum(comb(g-a,j) for j in range(r+1))
            z=sum(comb(g,j) for j in range(r+1))
            assert y*(r+1)**r <= z*r**r
    print("Initial-layer inequality verified through g = 100")

def powers_from(gens):
    rows={0}
    for e in gens:
        rows|={a|e for a in rows}
    return frozenset(rows)

def audit_small():
    # Each irreducible list is obtained once by constructing the family.
    # Enumerate all 2^15 input lists, including redundant lists.
    pts=[1,2,4,8]
    rows_seen=set()
    total=0
    for mask in range(1,2**15):
        fam=powers_from(e for e in range(1,16) if mask>>(e-1)&1)
        if fam in rows_seen:
            continue
        rows_seen.add(fam)
        gens=[e for e in fam if e and e not in powers_from(f for f in fam if f and f!=e and f&e==f)]
        assert powers_from(gens)==fam
        k=max(map(int.bit_count,gens))
        m=len(fam)
        vertices=[v for v in pts if max(fam)&v]
        M=L=R=0
        for v in vertices:
            mv=sum(1 for a in fam if a&v and a^v not in fam)
            lv=sum(1 for a in fam if not a&v and a|v not in fam)
            assert mv-lv==2*sum(bool(a&v) for a in fam)-m
            M+=mv
            L+=lv
            for a in fam:
                if a&v or a|v in fam: continue
                res={e&~a for e in gens if e&v}
                R+=sum(not any(f!=e and f&e==f for f in res) for e in res)
        if k>=2: assert M*(2**(k-1)-1)>=(k-1)*R
        if len(set(map(int.bit_count,gens)))==1 and all((e&f).bit_count()<=1 for e,f in combinations(gens,2)):
            if len({sum(bool(e&v) for e in gens) for v in vertices})==1:
                assert M>=L
        total+=1
    print("Addition and removal inequality verified on",total,"distinct nontrivial families on up to four labelled points")

if __name__=='__main__':
    check_barrier()
    check_layers()
    audit_small()
