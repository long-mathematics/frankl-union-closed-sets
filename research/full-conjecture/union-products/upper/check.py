"""Search and verify the constant profile on four points. Integers only."""
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")


def families(n):
    if n==0:
        return [(),(0,)]
    small = families(n-1)
    return [a+tuple(x+(1<<(n-1)) for x in b) for a in small for b in small
            if all(x|y in b for x in a for y in b)]


def upper(f):
    def visit(i,a):
        if i<0:
            if len(a)>1:
                yield a
            return
        yield from visit(i-1,a)
        if all(x in a or x|f[i]!=x for x in f[i+1:]):
            yield from visit(i-1,a+(f[i],))
    yield from visit(len(f)-1,())


def directions(k,d):
    if len(d)==1:
        yield (k,)
        return
    for h in range(k+1):
        for rest in directions(k-h,d[1:]):
            yield (h,)+rest


def test(f):
    bits = [i for i in [1,2,4,8] if i&f[-1]]
    constraints = [(len(a),tuple(sum(not x&i for x in a) for i in bits)) for a in upper(f)]
    m = len(f)
    for den in range(1,81):
        # largest allowed integer dot product for each upper-set size
        caps = {}
        for a,d in constraints:
            if a not in caps:
                lo,hi=0,a*den+1
                rhs=a**(a*den)
                while hi-lo>1:
                    mid=(lo+hi)//2
                    if m**(2*mid)<=rhs:
                        lo=mid
                    else:
                        hi=mid
                caps[a]=lo
        for w in directions(den,bits):
            if all(sum(i*j for i,j in zip(w,d))<=caps[a] for a,d in constraints):
                assert sum(w)==den and min(w)>=0
                for a,d in constraints:
                    assert m**(2*sum(i*j for i,j in zip(w,d))) <= a**(den*a)
                return den,len(constraints)
    raise AssertionError(f)


def main():
    diamond=(0,3,5,6,7)
    assert all(5**(2*j)<=(j+1)**(3*(j+1)) for j in range(4))
    assert min(3*len(set(u)&{3,7})-len(u) for u in upper(diamond))==0
    assert 4**4*5**6>3**3*7**6
    all_f = [f for f in families(4) if len(f)>1]
    assert len(all_f)==4943
    candidates = {f for f in all_f if not f[0]}
    original=len(candidates)
    perms=[tuple(sum(i for j,i in enumerate(p) if x>>j&1) for x in range(16))
           for p in permutations((1,2,4,8))]
    reps=largest=count=0
    while candidates:
        f=min(candidates)
        den,tests=test(f)
        reps+=1
        count+=tests
        largest=max(largest,den)
        images={tuple(sorted(p[x] for x in f)) for p in perms}
        assert images<=candidates
        candidates.difference_update(images)
    print("Nontrivial families",len(all_f),"containing the empty row",original)
    print("Representatives",reps,"upper sets of size at least two",count)
    print("Largest denominator used",largest)


if __name__=="__main__":
    main()
