"""A deterministic local search at selected sizes beyond the exact base dimension."""
import random


def probe(n,k):
    N=1<<n
    target=(n+1)*k-2*sum(j.bit_count() for j in range(k))
    neighbors=[sum(1<<(x^(1<<j)) for j in range(n)) for x in range(N)]
    point_bits=[[(x>>j)&1 for j in range(n)] for x in range(N)]
    rng=random.Random(9283*N+k)
    best=None
    best_aperiodic=None
    def remember(rows,score):
        nonlocal best,best_aperiodic
        best=score if best is None else min(best,score)
        if best_aperiodic is not None and score>=best_aperiodic:
            return
        members=set(rows)
        # Every possible nonzero period sends the first member to some other member.
        for y in rows[1:]:
            v=rows[0]^y
            if all((x^v) in members for x in rows):
                return
        best_aperiodic=score
    for start in range(6):
        if start%3==0:
            rows=list(range(k))
        elif start%3==1:
            low=list(range((k+1)//2))
            rows=low+[N-1-x for x in range(k//2)]
        else:
            rows=rng.sample(range(N),k)
        chosen=sum(1<<x for x in rows)
        outside=[x for x in range(N) if not chosen & (1<<x)]
        imbalances=[sum(2*point_bits[x][j]-1 for x in rows) for j in range(n)]
        edges=sum((neighbors[x]&chosen).bit_count() for x in rows)//2
        score=n*k-2*edges+sum(map(abs,imbalances))
        remember(rows,score)
        for step in range(10000):
            ia,ib=rng.randrange(k),rng.randrange(N-k)
            x,y=rows[ia],outside[ib]
            without=chosen^(1<<x)
            extra_edges=(neighbors[y]&without).bit_count()-(neighbors[x]&chosen).bit_count()
            new=[s+2*(b-a) for s,a,b in zip(imbalances,point_bits[x],point_bits[y])]
            delta=sum(map(abs,new))-sum(map(abs,imbalances))-2*extra_edges
            phase=step%2500
            # Three short uphill allowances; every cycle finishes with greedy descent.
            if delta>0 and not (delta<=2 and phase<1600 and rng.randrange(8)==0
                                or delta<=6 and phase<400 and rng.randrange(20)==0):
                continue
            chosen=without|(1<<y)
            rows[ia],outside[ib]=y,x
            score+=delta
            imbalances=new
            remember(rows,score)
            if score<target:
                raise AssertionError((n,k,score,target,sorted(rows)))
        assert score==n*k-sum((neighbors[x]&chosen).bit_count() for x in rows)+sum(map(abs,imbalances))
    return best-target, best_aperiodic-target


if __name__=="__main__":
    print("n k minimum_observed_gap minimum_observed_aperiodic_gap (edge-count units)")
    for n in range(6,9):
        N=1<<n
        sizes={N//4+1,5*N//16,N//3-1,N//3,N//3+1,11*N//32,3*N//8}
        for k in sorted(sizes):
            first,second=probe(n,k)
            print(n,k,first,second)
