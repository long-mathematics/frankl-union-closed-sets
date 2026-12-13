"""Exact weighted kernel rows and a comparison with the existing Gram basis."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       'entropy' / 'finite' / 'rank-entropy'))
from verify import gram, k, Rows


def ranks(n):
    return range(3, n-1)


def unions(n, a, b):
    return range(max(a,b), min(n,a+b)+1)


def add_kernel(rows, n, vector, weights=None, scale=Q(1)):
    """Add a <= 0 row in verify.Rows format. Y and Y00 count ordered pairs.

    None uses the original unmarked Y variables. A tuple uses one Y00
    block per coordinate, counting pairs omitting that coordinate twice.
    The caller supplies these populations or links them to a marked lift.
    """
    assert all(a in ranks(n) and isinstance(x, (int,Q)) for a,x in vector.items())
    assert isinstance(scale, (int,Q)) and scale >= 0
    if weights is not None:
        weights = tuple(weights)
        assert len(weights)==n and all(isinstance(w, (int,Q)) and w>=0 for w in weights)
    line = defaultdict(Q)
    for a,x in vector.items():
        for b,y in vector.items():
            for u in unions(n,a,b):
                c = -Q(2*x*y)/(2+scale*(2*u-a-b))
                key = k(a,b,u)
                if weights is None:
                    line[key] += c*(n-u)
                else:
                    for i,w in enumerate(weights):
                        if w:
                            line[('Y00',i,*key)] += w*c
    rows.add([(v,x) for v,x in line.items() if x], 'subset',
             tuple(sorted(vector.items())), weights, scale)


def solve(matrix):
    """Gauss-Jordan in exact rationals, with the last column the RHS."""
    for i in range(len(matrix)):
        j = next(j for j in range(i,len(matrix)) if matrix[j][i])
        matrix[j],matrix[i] = matrix[i],matrix[j]
        matrix[i] = [Q(v,matrix[i][i]) for v in matrix[i]]
        for j in range(len(matrix)):
            if i!=j:
                c = matrix[j][i]
                matrix[j] = [v-c*w for v,w in zip(matrix[j],matrix[i])]
    return [r[-1] for r in matrix]


@cache
def expand(n,a,b):
    U = unions(n,a,b)
    L = range(len(U))
    eq = [[gram(n,a,b,u,l) for l in L]+[Q(2*(n-u),2+2*u-a-b)] for u in U]
    sol = solve([row[:] for row in eq])
    for row in eq:
        assert sum(c*x for c,x in zip(row,sol))==row[-1]
    return sol


def psd(M):
    """Check PSD by exact symmetric elimination, allowing zero pivots."""
    rank = 0
    for i,row in enumerate(M):
        pivot = row[i]
        assert pivot >= 0
        if not pivot:
            assert not any(row[i:])
            continue
        rank += 1
        for j in range(i+1,len(M)):
            ratio = M[j][i]/pivot
            for t in range(i+1,len(M)):
                M[j][t] -= ratio*row[t]
    return rank


def compare(n):
    dims = []
    for l in range(n//2+1):
        A = [a for a in ranks(n) if l<=min(a,n-a)]
        M = [[expand(n,a,b)[l] for b in A] for a in A]
        assert all(M[i][j]==M[j][i] for i in range(len(A)) for j in range(i))
        dims.append(psd(M))
    entries = sum(len(unions(n,a,b)) for a in ranks(n) for b in ranks(n))
    print('n',n,'ordered orbit entries',entries,'PSD block ranks',*dims)


def marked_demo():
    # Four 4-sets with a common point and disjoint triples, and their
    # extensions by one common new point. One of the 15 points is unused.
    small = [1 | (7 << (1+3*j)) for j in range(4)]
    rows = small + [a | (1<<13) for a in small]
    n = 15
    Y = Counter((a.bit_count(),b.bit_count(),(a|b).bit_count())
                for a in rows for b in rows)
    assert len(set(rows)) == 8
    # A formal one-coordinate split of each ordered pair orbit, in
    # status order 00,01,10,11. The other 14 marks share the remainder.
    special = {(4,4,4):(2,0,0,2),(5,5,5):(2,0,0,2),
               (4,4,7):(2,4,4,2),(5,5,8):(2,4,4,2),
               (4,5,5):(4,0,0,0),(4,5,8):(0,4,4,4)}
    for a,b,u in list(special):
        h,i,j,l = special[a,b,u]
        special[b,a,u] = h,j,i,l
    assert Y == {key:sum(v) for key,v in special.items()}
    data = {}
    for (a,b,u),num in Y.items():
        totals = [num*w for w in (n-u,u-a,u-b,a+b-u)]
        first = special[a,b,u]
        rest = tuple(Q(t-f,n-1) for t,f in zip(totals,first))
        assert min(rest)>=0 and sum(rest)==num
        assert all(s==0 or t>0 for s,t in zip(first,totals))
        for i in range(n):
            data[i,a,b,u] = rest if i else first
    for i in range(n):
        for a in (4,5):
            for b in (4,5):
                h,j,l,m = (sum(data[i,a,b,u][s] for u in unions(n,a,b)
                               if (a,b,u) in Y) for s in range(4))
                r,t = data[i,a,a,a][0],data[i,b,b,b][0]
                assert h+j==4*r and h+l==4*t and h+j+l+m==16
    def test(scale,weights):
        out = Rows()
        add_kernel(out,n,{4:1,5:-1},weights,scale)
        terms,rhs = next(iter(out.values()))
        values = {key:num for key,num in Y.items() if key[0]<=key[1]}
        values.update({('Y00',*key):v[0] for key,v in data.items() if key[1]<=key[2]})
        return rhs-sum(v*values.get(k,0) for k,v in terms)
    delta = (1,)+(0,)*14
    assert test(1,None)==test(1,(1,)*n)>=0
    assert test(0,delta)==0 and test(1,delta)==Q(-1,3)
    print('formal marked split, unmarked',test(1,None),'marked at 0',test(0,delta),
          'marked at 1',test(1,delta))


if __name__=='__main__':
    for n in range(15,19):
        compare(n)
    marked_demo()
