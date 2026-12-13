"""Independent finite checks for the inequalities in the tilt extension."""
from fractions import Fraction as Q
from itertools import combinations


def diagnostics():
    n,r = 18,7

    count = moved = 0
    # Six translates of each such column have common marginal p.
    for tail in combinations(range(1,n),r-1):
        cols = [frozenset((j+s)%n for j in (0,)+tail) for s in (0,1,2,4,7,10)]
        d = [[r-len(a&b) for b in cols] for a in cols]  # units 1/n
        D = max(map(max,d))
        for c in (230,260,280):
            f = [[x*(1000*x-c*n) for x in row] for row in d]
            z = [1,4,2,5,3,6]
            total = sum(z)
            def form(weights, matrix):
                return sum(a*b*v for a,row in zip(weights,matrix)
                           for b,v in zip(weights,row))
            # Check the projection bound as an identity with a sum of squares.
            m = form(z,d)
            var = sum((n*sum(x for x,A in zip(z,cols) if i not in A)
                       -total*(n-r))**2 for i in range(n))
            assert n*(total**2*r*(n-r)-n*m)==var
            while True:
                active = [i for i,w in enumerate(z) if w]
                pair = next(((i,j) for i,j in combinations(active,2)
                             if d[i][j]*1000<=c*n),None)
                if pair is None:
                    break
                i,j = pair
                left,right = z.copy(),z.copy()
                left[i] += left[j]
                left[j] = 0
                right[j] += right[i]
                right[i] = 0
                old = form(z,f)
                z = max((left,right),key=lambda a:form(a,f))
                assert form(z,f)>=old and sum(z)==total
                moved += 1
            if len(active)>=2:
                a = max(d[i][j] for i,j in combinations(active,2))
                assert n*form(z,f)<=total**2*(1000*a-c*n)*r*(n-r)
            count += 1
    print('Six-column laws and thresholds',count,'merges',moved)


def identities():
    # Nonuniform stationary examples for a three-point support.
    # Build the matrix from the 8 actual atom masses of a balanced law.
    tested = 0
    for a,b,c in combinations(range(25,33),3):
        p = 39
        y = 2
        ds = [a,b,c]
        x = [100-sum(ds)-y]+[sum(ds)-d-p+y for d in ds]+[p-d-y for d in ds]+[y]
        assert min(x)>=0 and sum(x)==100
        masks = [0,1,2,4,6,5,3,7]
        def bit(i,j):
            return (masks[i]>>j)&1
        ds2 = [sum(v for i,v in enumerate(x)
                   if bit(i,(j+1)%3) and not bit(i,(j+2)%3)) for j in range(3)]
        assert ds2==ds
        for C in (22,23,24):
            f = [v*(v-C) for v in ds]
            z = [v*(sum(f)-2*v) for v in f]
            if min(z)<=0:
                continue
            pay = [sum(z[j]*f[3-i-j] for j in range(3) if i!=j) for i in range(3)]
            assert len(set(pay))==1
            value = Q(pay[0],sum(z))
            for t in range(C+1,36):
                R = Q((t-C)*p*(100-p),100)
                if sum(f)<=t*(t-C)+2*R:
                    assert value<=max(R,Q(max(f),2))
                tested += 1
    assert tested
    print('Stationary three-column comparisons',tested)


if not __debug__:
    raise RuntimeError("Enable assertions")


if __name__=='__main__':
    diagnostics()
    identities()
