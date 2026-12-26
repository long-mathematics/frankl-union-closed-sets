"""Finite checks only. Run with Python 3 and assertions enabled."""
from collections import Counter
from math import log2

def closed(rows):
    return all((a|b) in rows for a in rows for b in rows)

def separates(rows,n):
    return len({tuple((row>>i)&1 for row in rows) for i in range(n)}) == n

def essential(rows,n):
    return all(any((x ^ (1<<i)) in rows for x in rows) for i in range(n))

def degrees(rows,n):
    return sorted((sum((r>>i)&1 for r in rows) for i in range(n)),reverse=True)

def main():
    assert __debug__
    best = {}
    optimizers = Counter()
    examples = {}
    total = checks = 0
    for n in range(1,5):
        top=(1<<n)-1
        for mask in range(1,1<<top):
            rows={top}|{r for r in range(top) if mask>>r & 1}
            if not closed(rows):
                continue
            total+=1
            m=len(rows)
            ds=degrees(rows,n)
            best[m]=min(best.get(m,m),ds[0])
            assert 2*ds[0]>=m
            for j,d in enumerate(ds):
                if 2**j<m:
                    assert d/m+1e-13>=.5-.5*j/(log2(m)-j)
                    checks+=1
            if separates(rows,n):
                assert ds[0]>=n
                if m<=2**(n-1):
                    optimizers[m,ds[0],essential(rows,n)]+=1
                    examples[m,ds[0]]=rows
    assert [best[m] for m in range(2,7)]==[1,2,2,3,4]
    assert all((m,best[m]) not in examples for m in range(2,6))
    for n,rows in ((3,{0,2,4,5,6,7}),(4,{0,7,11,13,14,15})):
        assert closed(rows) and separates(rows,n) and essential(rows,n)
        assert degrees(rows,n)[0]==best[6]
    print(total,'union-closed families of at least two rows with prescribed full union on 1–4 points')
    print(checks,'applicable rank bounds checked using 1/2 in place of c')
    print('Minimum maximum degrees through size 6:', [best[m] for m in range(2,7)])
    print('Labelled separating noncompact six-row optimizers on four points:',sum(optimizers[6,4,e] for e in [True,False]))
    print('With all points essential:',optimizers[6,4,True])
    print('The separating degree bound rules out larger grounds through size 6.')
if __name__=='__main__':
    main()
