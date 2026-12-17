"""Independent checks of the new four-coordinate suffix inequalities."""
from itertools import combinations
from math import exp, log, comb
from random import Random
rng=Random(160521)
def ent(xs):
    s=sum(xs)
    return s*log(s)-sum(a*log(a) for a in xs if a) if s else 0.
def drop(xs):
    return sum(xs)-sum(a**(10/9) for a in xs)**.9
def verify():
    assert comb(8,4)//2 > 4*5+11
    assert 93**10*2<100**10
    assert sum(93**j*100**(3-j) for j in range(4))*100000>=4*965*93*1000
    for attempt in range(1500):
        w=sorted(rng.random() for i in range(12))
        T=sum(w)
        assert 3*sum(w[:8])<=2*T and 5*w[7]<=T
        triples=rng.sample(list(combinations(range(8),3)),4)
        fours=rng.sample(list(combinations(range(8),4)),11)
        free=[s for s in combinations(range(8),4) if s not in fours and not any(set(r)<=set(s) for r in triples)]
        small=[s for s in free if sum(w[i] for i in s)<=T/3]
        assert small
        weights=[w[i]/T for i in rng.choice(small)]
        score=rng.uniform(0,1-sum(weights))
        members=rng.randrange(1,65536)
        def value(i):
            s=score+sum(b for j,b in enumerate(weights) if i&(1<<j))
            return exp(-1.78*s-3.27*s*s) if members&(1<<i) else 0
        masses=[value(i) for i in range(16)]
        output=[rng.random() if a else 0 for a in masses]
        cost=0
        for j in range(4):
            if any(a for i,a in enumerate(masses) if i&(1<<j)):
                absent=sum(a for i,a in enumerate(masses) if not i&(1<<j))
                assert ent(masses)+1e-12>=absent*ent([1,exp(-8.32*.334+3.27*.334**2)])
            cost+=sum(drop([output[i],output[i+(1<<j)]]) for i in range(16) if not i&(1<<j))
        assert drop(output)+1e-12>=.965*.93*cost
    print('Checked four-coordinate constants and 1500 weighted examples')
if __name__=='__main__':verify()
