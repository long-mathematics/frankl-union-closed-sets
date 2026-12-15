"""Exact integer replay for the four-set bound. Run with Python 3.10+."""
import json
from pathlib import Path
from collections import Counter
from itertools import permutations, combinations
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
data = json.loads(Path(__file__).with_name('certificates.json').read_text())


def rows(d):
    """Each row represents constant + positive bits - negative bits >= 0."""
    N = 4 << d
    triples = [3 + (4 << i) for i in range(d)]
    for x in range(N):
        for y in range(x):
            if y & x != y:
                yield (1, [x | y], [x, y])
    if d == 4:
        # A missing top has one bit per triple and target, shared by inputs.
        for i, t in enumerate(triples):
            for x in range(N):
                yield (0, [x | t, N*(i+1) + (x | t)], [x])
    else:
        # Rows of R are indexed by x+N.
        for x in range(N):
            yield (0, [x+N], [x])
            for t in triples:
                yield (0, [x | t], [x+N])
            for y in range(N):
                yield (1, [x | y], [x+N, y])


def costs(d):
    N = 4 << d
    triples = [3 + (4 << i) for i in range(d)]
    w, z, h = (6, 3, 2) if d == 4 else (75, 50, 48)
    c = [w*(2*(x & 3).bit_count()-2) + z*(2*(x >> 2).bit_count()-d)
         for x in range(N)]
    if d == 3:
        return [a+h for a in c] + [-h]*N
    for t in triples:
        for x in range(N):
            if t & x == 0:
                c[x] += h
                c[x | t] -= h
    # A bit for a target not containing t may simply be set to zero.
    return c + [10]*(N*4)


def tree_check(d,tree):
    R=list(rows(d))
    c=costs(d)
    scale=10**8
    def visit(node,fix):
        if node and isinstance(node[0],int):
            x,left,right=node
            assert 0<=x<len(c) and x not in fix
            return visit(left,{**fix,x:0})+visit(right,{**fix,x:1})
        # Subtract nonnegative multiples of the constraints from the target.
        res=[scale*a for a in c]
        low=0
        for i,a in node:
            assert 0<=i<len(R) and a>=0
            b,p,q=R[i]
            low-=b*a
            for x in p:res[x]-=a
            for x in q:res[x]+=a
        low+=sum(k*fix[x] if x in fix else min(0,k) for x,k in enumerate(res))
        assert low > -scale
        return 1
    return visit(tree,{})

def cone(i,T,common,d,w,terms):
    n=len(w)
    N=1<<n
    assert all(t<N for t in T) and min(w)>0 and d>0
    scale=10**9
    Knum=111 if i==2 else 66
    if common:
        limit=11 if i==14 else 10
        assert (limit+1)*d >= sum(w) and (limit+2)*d >= 2*sum(w)
    r=Counter()
    def independent(x):
        return all(x&t!=t for t in T)
    for x in range(N):
        r[x]=sum(v if x>>j&1 else -v for j,v in enumerate(w))*scale
        if common:
            if independent(x):
                r[x]+=d*scale
                r[x+N]-=d*scale
        else:
            for t in T:
                if x&t==t:r[x]-=d*scale
                if x&t==0:r[x]+=d*scale
    def forces(p,z):
        x=p%N
        assert 0<=p<2*N and (p<N or independent(x))
        assert x!=z and x|z==z
        for t in T:
            if t&z==t:x|=t
        assert x==z
    for key,a in terms:
        assert a>=0
        op,*args=key
        if common:
            if op=='u':
                x,=args
                assert 0<=x<N and independent(x)
                p,q=[x+N],[x]
            elif op=='s':
                z,x=args
                assert 0<=z<N
                forces(x,z)
                p,q=[z],[x]
            else:
                assert op=='j'
                z,x,y=args
                assert 0<=z<N and 0<=y<N
                forces(x,z)
                forces(y,z)
                p,q=[z,(x%N)|y],[x,y]
        else:
            if op=='s':
                t,z,x=args
                paths=[(t,z)]
                p,q=[z],[x]
            else:
                assert op=='j'
                z,x,y,paths=args
                p,q=[z,x|y],[x,y]
            assert 0<=z<N
            for t,b in paths:
                assert t in T and 0<=b<N and t&b==t
                p.append((t,b))
            for x in q:
                assert 0<=x<N
                reached={x}
                for _ in paths:
                    reached.update([b for t,b in paths if any(y|t==b for y in reached)])
                assert z in reached
        for b in p:r[b]-=a
        for b in q:r[b]+=a
    # The target multiplied by the extra factor 7 clears K's denominator.
    # K*d need not be integral. A negative value is at most -1/7.
    low=sum(min(0,7*k+(Knum*d*scale if isinstance(b,tuple) else 0)) for b,k in r.items())
    assert low > -scale,(i,low)
    return len(terms)

def shape(T):
    # Pairwise intersection multiplicities, for maximum point degree two.
    assert max(Counter(j for t in T for j in range(t.bit_length()) if t>>j&1).values())<=2
    return min(tuple((x&y).bit_count() for x,y in combinations(p,2)) for p in permutations(T))

def graph(m,edges):
    labels=[0]*m
    bit=1
    for a,b,k in edges:
        for _ in range(k):
            labels[a]|=bit
            labels[b]|=bit
            bit*=2
    for j in range(m):
        assert labels[j].bit_count()<=3
        while labels[j].bit_count()<3:
            labels[j]|=bit
            bit*=2
    return shape(labels)

def check_shapes():
    def check(i,m,edges):
        assert shape(data[str(i)][0])==graph(m,edges),i
    for k,i in enumerate([15,4,5,7]):
        check(i,4,[(0,j,1) for j in (1,2,3)]+[(1,2,1),(2,3,1),(1,3,1)][:k])
    check(6,4,[(0,j,1) for j in (1,2,3)]+[(1,2,2)])
    for i,seq in [(3,[2,1,1]),(8,[2,1,1,1]),(9,[2,1,2,1]),(11,[2,1,1,1,1]),
                  (16,[2,1,2]),(10,[2,1,1,2]),(12,[2,1,1,1])]:
        m=len(seq)+(i in (16,10,12))
        check(i,m,[(j,(j+1)%m,k) for j,k in enumerate(seq)])
    for i,parts in [(13,[3]),(14,[1,1,1]),(17,[4]),(18,[1,1,1,1]),(19,[2,1,1]),(20,[2,2]),(21,[3,1])]:
        T=data[str(i)][0]
        for j in range(max(T).bit_length()):
            v=1<<j
            if not all(t&v for t in T):continue
            edges=[t^v for t in T]
            sizes=[]
            while edges:
                e=edges.pop()
                c=[e]
                for a in c:
                    for b in edges.copy():
                        if a&b:
                            edges.remove(b)
                            c.append(b)
                assert any(all(b&(1<<h) for b in c) for h in range(max(T).bit_length()))
                sizes.append(len(c))
            assert sorted(sizes)==sorted(parts)
            break
        else:raise AssertionError(i)
    assert data["0"][0]==[11,13,14] and data["1"][0]==[19,22,25] and data["2"][0]==[35,38,56]

def main():
    assert set(data)==set(map(str,range(22)))
    def integers(obj):
        return all(map(integers,obj)) if isinstance(obj,list) else type(obj) in (int,bool,str)
    for i in range(22):
        T,*args=data[str(i)]
        assert integers([T,*args]) and len(set(T))==len(T) and all(t.bit_count()==3 for t in T)
        if i in (13,17):
            d=3 if i==13 else 4
            assert T==[3+(4<<j) for j in range(d)]
            print(i,T,'branch leaves',tree_check(d,*args))
        else:
            assert args[0] == (i in (10,12,14,15,16))
            print(i,T,'common' if args[0] else 'robust',cone(i,T,*args))
    check_shapes()
    print('PASS all inequalities and intersection patterns')

def check_count():
    """Extra checks on the small graphs used in the global argument."""
    from itertools import product
    from fractions import Fraction as F
    shapes={i:shape(data[str(i)][0]) for i in [3,4,5,6,7,8,9,10,11,12,15,16]}
    # Check the other possible chords in a walk of four or five distinct
    # vertices. Every subset of the vertices is eligible for a certificate.
    for seq in ((2,1,2),(2,1,1,2),(2,1,1,1)):
        m=len(seq)+1
        chords=[(i,j) for i,j in combinations(range(m),2) if j>i+1]
        for values in product(range(3),repeat=len(chords)):
            e=[(j,j+1,k) for j,k in enumerate(seq)]
            e.extend((i,j,k) for (i,j),k in zip(chords,values) if k)
            if any(sum(k for i,j,k in e if v in (i,j))>3 for v in range(m)):
                continue
            def occurs(i):
                for s in combinations(range(m),len(data[str(i)][0])):
                    sub=[(s.index(x),s.index(y),k) for x,y,k in e if x in s and y in s]
                    if graph(len(s),sub)==shapes[i]:
                        return True
                return False
            assert any(occurs(i) for i in [3,4,5,6,7,8,9,10,11,12,16])
    # The neighbours of a linear triple are grouped by its three points.
    for ds in product(range(3),repeat=3):
        a=sum(ds)
        mixed=sum(ds[j]*(2-ds[k]) for j in range(3) for k in range(3) if k!=j)
        assert mixed<=8
        bound=2*sum(ds[j]*(2*ds[k]+4*(2-ds[k])) for j in range(3)
                    for k in range(3) if k!=j)
        assert bound<=min(32*a,16*a+32)
        assert 20+F(10,4)*bound<=90+45*a
    assert F(14*118,118-14)<16
    assert 15+11+90<=117
    assert F(7*236,12)+117-F(1,4)==F(3053,12)
    print('PASS walk cases, local counts and coefficient 3053/12')

if __name__=='__main__':
    main()
    check_count()
