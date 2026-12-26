"""Finite audit only. Python 3.10+, assertions enabled, no packages."""
from collections import Counter
from fractions import Fraction
from math import prod

def closed(f):
    return all(a | b in f for a in f for b in f)

def frequencies(f,n):
    return [sum((r >> i)&1 for r in f) for i in range(n)]

def test_masks(f,n):
    # exp(-t_i)=1/(i+2). Count each joint row/mark atom exactly,
    # scaling all weights by the product of the denominators.
    top = (1<<n)-1
    by_mark = {}
    for x in f:
        mass = 0
        marks = top ^ x
        while True:
            w=prod(i+1 for i in range(n) if marks >> i & 1)
            by_mark.setdefault(marks,{})[x]=w
            mass+=w
            if not marks:
                break
            marks=(marks-1)&(top^x)
        assert mass==prod(i+2 for i in range(n) if not x>>i & 1)
    for b,atoms in by_mark.items():
        assert len(set(atoms.values()))==1
        assert set(atoms)=={x for x in f if not b&x}
        assert closed(atoms)
    return len(by_mark)

def small():
    families=ranks=entropy=masks=0
    for n in range(1,5):
        top=(1<<n)-1
        for mask in range(1,1<<top):
            f={top}|{x for x in range(top) if mask>>x&1}
            if not closed(f):
                continue
            families+=1
            m=len(f)
            ds=frequencies(f,n)
            assert 2*max(ds)>=m
            for j,d in enumerate(sorted(ds,reverse=True)):
                if m>2**j:
                    # (m-2d) log m <= 2(m-d) j log 2
                    assert m**max(0,m-2*d)<=2**(2*(m-d)*j)
                    ranks+=1
            # H_u = sum b log b / m over the low-coordinate fibres.
            # For the lower bound, testing the left ends of steps suffices.
            for d in sorted({0,*ds}):
                if 2*d>=m:
                    break
                low=sum(1<<i for i,t in enumerate(ds) if t<=d)
                counts=Counter(x&low for x in f)
                assert prod(b**b for b in counts.values())**(4*m)>=m**((m-2*d)**2)
                entropy+=1
            masks+=test_masks(f,n)
    print(families,'families on their full labelled unions of size 1 through 4')
    print(ranks,'rank and',entropy,'conditional entropy tests with 1/2 substituted for c')
    print(masks,'nonempty conditional mark fibres with exact masses')

def boundary():
    num=0
    for n in range(1,7):
        top=(1<<n)-1
        for f in [set(range(top+1)),{0}|{x for x in range(top+1) if x&1}]:
            if len(f)<2:
                continue
            N=len(f)
            for u in map(Fraction,['1/2','2/5','1/3','1/5','1/8']):
                t=-(-max(frequencies(f,n))*u.denominator//u.numerator)-N
                chain={(2**j-1)<<n for j in range(t+1)}
                g=chain|{x|max(chain) for x in f if x}
                assert len(g)==N+t and closed(g)
                assert max(frequencies(g,n))<=u*len(g)
                assert len({tuple(x>>i&1 for x in g) for i in range(n+t)})==n+t
                assert Counter(x&top for x in g)==Counter({x:(1 if x else t+1) for x in f})
                num+=1
    print(num,'chain extensions with exact incidences, separation and fibre counts')

if __name__=='__main__':
    assert __debug__
    small()
    boundary()
