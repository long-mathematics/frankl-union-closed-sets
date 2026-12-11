from itertools import combinations
from collections import Counter
from functools import cache

def bins():
    return [(a,b) for a in range(4,8) for b in range(a,9) if (a,b)!=(4,4)]

@cache
def vectors():
    # Enumerate complementary splits up to symmetry of the first split.
    sides=[x for x in range(128) if x.bit_count()==4]
    result=[]
    for p in range(6):
        seen=set()
        for ps in (combinations(sides[1:],p-1) if p else [()]):
            rows={0}
            for a in ((sides[0],)+ps if p else ()):
                rows|={x|b for x in rows for b in (a,a^255,255)}
            R=[x for x in rows if x!=0]
            out=Counter((x.bit_count(),y.bit_count()) for x in R for y in R if x|y==255)
            seen.add(tuple(out[a,b] for a,b in bins()))
        for v in sorted(seen):
            if not any(x!=v and all(i<=j for i,j in zip(x,v)) for x in seen):
                result.append((p,*v))
    return result

def enhanced(r):
    from exp import k,F
    table=vectors()
    for j,key in enumerate([F(8),k(4,4,8)]+[k(a,b,8) for a,b in bins()]):
        terms=[(('extra',i),([1,2*p]+v)[j]) for i,(p,*v) in enumerate(table)]+[(key,-1)]
        (r.eq if j<=1 else r.add)(terms,'forced',j)

if __name__=='__main__':print(len(vectors()),Counter(row[0] for row in vectors()))
