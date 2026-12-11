"""Standard-library integer checks for the omission and sparse-witness results."""
from itertools import combinations
from math import comb
import hashlib


def build(n):
    t = 5*n
    top = (1<<n)-1
    rows = [0]*t
    # A fixed hash order in each column realizes exactly 2n of the t rows.
    for i in range(n):
        order = sorted(range(t), key=lambda a: hashlib.sha256(f"omission:{n}:{i}:{a}".encode()).digest())
        for a in order[:2*n]:
            rows[a] |= 1<<i
    return rows + [0,top] + [top ^ (1<<i) for i in range(n)]


def columns(family, n):
    return [sum(1<<a for a, row in enumerate(family) if row >> i & 1)
            for i in range(n)]


def verify_projections(cols, strength, allowed, start=0):
    if strength==0:
        assert allowed
        return 1
    total=0
    for i in range(start,len(cols)-strength+1):
        total += verify_projections(cols, strength-1, allowed & cols[i], i+1)
        total += verify_projections(cols, strength-1, allowed & ~cols[i], i+1)
    return total


def sparse_example(n=64):
    rows=build(n)
    m=len(rows)
    assert m==6*n+2==len(set(rows))
    top=(1<<n)-1
    assert all(x.bit_count()>2 for x in rows[:5*n])
    cols=columns(rows,n)
    assert all(c.bit_count()==3*n for c in cols)
    assert len(set(cols))==n
    universe=(1<<m)-1
    strength=4
    traces=verify_projections(cols,strength,universe)
    assert traces==2**strength*comb(n,strength)
    z=rows[0]|rows[1]
    distance=min((z^a).bit_count() for a in rows)
    assert distance>=n//8
    cont=[(c if z>>i & 1 else universe^c) for i,c in enumerate(cols)]
    witness=None
    for coords in combinations(range(n),strength+1):
        match=universe
        for i in coords:
            match &= cont[i]
        if not match:
            witness=coords
            break
    assert witness is not None
    # Every pair has a largest avoiding candidate (the union of the section),
    # but none of the pair-complements that candidate requires is present.
    present=set(rows)
    for i,j in combinations(range(n),2):
        pair=(1<<i)|(1<<j)
        section_union=0
        for row in rows:
            if not row & pair:
                section_union |= row
        assert section_union==top ^ pair and section_union not in present
    print("sparse rows, ground, common degree, minimum positive size:",
          m,n,cols[0].bit_count(),min(x.bit_count() for x in rows if x))
    print("all patterns checked on four points:",traces)
    print("specified missing union, minimum Hamming distance, minimum coordinate witness:",
          hex(z),distance,witness)
    print("absent maximal pair-omission unions:",comb(n,2))


def plane(q):
    # One vector representative for each projective point (also line normal).
    points=[(1,a,b) for a in range(q) for b in range(q)]
    points += [(0,1,b) for b in range(q)] + [(0,0,1)]
    n=q*q+q+1
    top=(1<<n)-1
    assert len(points)==n
    lines=[sum(1<<i for i,p in enumerate(points)
               if sum(v*w for v,w in zip(c,p)) % q == 0) for c in points]
    assert len(set(lines))==n and all(l.bit_count()==q+1 for l in lines)
    assert all((a&b).bit_count()==1 for a,b in combinations(lines,2))
    seen=set()
    for l in lines:
        for i,j in combinations([i for i in range(n) if l>>i&1],2):
            assert (i,j) not in seen
            seen.add((i,j))
    assert len(seen)==comb(n,2)==n*comb(q+1,2)
    family={0,top,*[top^(1<<i) for i in range(n)],*[top^l for l in lines]}
    assert len(family)==2*n+2
    assert all(a|b in family for a in family for b in family)
    print("projective-plane order, n, m, common pair-closure size:",q,n,len(family),q+1)


def masks(n,s):
    return [sum(1<<i for i in c) for c in combinations(range(n),s)]


def closure_audit(n=4):
    top=(1<<n)-1
    families=sections=0
    for code in range(1<<((1<<n)-2)):
        family=[0,top]+[i for i in range(1,top) if code>>(i-1)&1]
        table=set(family)
        if not all(a | b in table for a in family for b in family):
            continue
        families+=1
        closed={top ^ a for a in family}
        minimum=[min(a.bit_count() for a in family if a>>i & 1) for i in range(n)]
        # Exponentiate the additive information inequality with u_i=1/2.
        den=1<<n
        bit=den//2
        numerator, denominator=1,len(family)**den
        for a in minimum:
            gamma=den-(den>>a)
            numerator *= den**den * (gamma-bit)**(gamma-bit)
            denominator *= (den-bit)**(den-bit) * gamma**gamma
        assert numerator<=denominator
        for s in range(1,n+1):
            counts={b:0 for b in closed}
            closure_sum=0
            potential_product=1
            for sub in masks(n,s):
                b=top
                for c in closed:
                    if c & sub==sub:
                        b &= c
                assert b in closed
                counts[b]+=1
                sections+=1
                closure_sum+=b.bit_count()
                potential_product *= comb(b.bit_count(),s)
            for b in closed:
                assert sum(v for c,v in counts.items() if c & b==c)==comb(b.bit_count(),s)
            # Exact exponential form of E log capacity >= log binom(n,s)-log m.
            total=comb(n,s)
            assert potential_product*len(family)**total >= total**total
            assert closure_sum <= sum(total-comb(n-a,s) for a in minimum)
        for i,j in combinations(range(n),2):
            pair=(1<<i)|(1<<j)
            joined=0
            for a in family:
                if not a & pair:
                    joined|=a
            assert (joined==top^pair)==(top^pair in table)
    print("four-point union-closed families with empty/top, omission sections:",families,sections)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use normal Python assertion mode.")
    closure_audit()
    for q in [2,3,5,7,11]:
        plane(q)
    sparse_example()
    print("All checks passed.")
