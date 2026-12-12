"""Integer lower bounds on prefix scores. Python 3.9+, no dependencies."""
from fractions import Fraction
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 10**9
UNIT = 10**6 * D

@lru_cache(None)
def partial(num, den):
    # 1 <= num/den <= 2. Error < 2/D including the floor.
    t = Fraction(num - den, num + den)
    return int(2 * D * sum(t**i / i for i in range(1, 21, 2)))

@lru_cache(None)
def bounds(M, j):
    if not j:
        return 0, 0
    e = (M // j).bit_length() - 1
    lo = e * partial(2, 1) + partial(M, j << e)
    return lo, lo + 2 * (e + 1)

def run(n):
    k, N = 89-n, 180-n
    # x = input histogram, indexed by binary masks; y = ordered OR output.
    X = [-1618034*(N-k)*j*bounds(N,j)[1] for j in range(N+1)]
    Y = [10**6*j*bounds(N*N,j)[0] for j in range(N*N+1)]
    penalty = 4480000*D

    def score(x):
        y = list(x)
        p = len(x).bit_length()-1
        for i in range(p):
            for j in range(len(y)):
                if j & (1<<i):
                    y[j] += y[j-(1<<i)]
        y = [v*v for v in y]
        for i in range(p):
            for j in range(len(y)):
                if j & (1<<i):
                    y[j] -= y[j-(1<<i)]
        assert min(x) >= 0 and min(y) >= 0 and sum(y) == N*N
        mass = sum(bin(j).count('1')*v for j,v in enumerate(x))
        return (sum(Y[v] for v in y) + sum(X[v] for v in x)
                - penalty*(p*k-mass)) // UNIT

    rows = {}
    def record(label, v):
        count, prev = rows.get(label, (0, 10**9))
        rows[label] = (count+1, min(v, prev))

    # Low comparability branch. First restrict the degrees of any leaf.
    leaves = set()
    for a in range(2,k+1):
        for b in range(a+4, min(k,2*a+n+1)+1):
            if score((N-b,0,b-a,a)) < 1175:
                leaves.add(a)
    assert leaves == set(range(k-6,k-3))

    # Pairs. d is ordinary distance, r and s are directed differences.
    for a in range(2,k+1):
        for b in range(a,k+1):
            for i in range(a+1):
                r, s = a-i, b-i
                d = r+s
                h = N-a-b+i
                v = score((h,r,s,i))
                if d >= 2 and b <= k-9:
                    record('same',v)
                if d >= 3 and b <= k-4:
                    record('distinct',v)
                if d <= 24 and s >= 6:
                    record('anti',v)
                if d <= 24 and s >= 7 and v < 1175:
                    # Neither endpoint can be the leaf. Test the third column.
                    assert a > k-4
                    for c in leaves:
                        for u in range(r+1):
                            for w in range(s+1):
                                for t in range(min(c-u-w,i)+1):
                                    z = c-u-w-t
                                    if z <= h:
                                        record('leaf',score((h-z,r-u,s-w,i-t,z,u,w,t)))

    # A 5-set separator with full q=7 forces at least 48 ordinary z-only rows.
    # The first column has 6 ordinary occurrences without the second.
    for b in range(7):
        for i in range(k-6+1):
            h = N-6-b-i
            if score((h,6,b,i)) >= 1175:
                continue
            for u in range(7):
                for w in range(b+1):
                    for t in range(min(k-u-w-48,i)+1):
                        for z in range(48, min(h,k-u-w-t)+1):
                            record('exterior',score((h-z,6-u,b-w,i-t,z,u,w,t)))
    for label, goal in [('anti',872), ('same',1175), ('distinct',1175),
                        ('leaf',1374), ('exterior',1374)]:
        count, low = rows[label]
        assert count > 0 and low >= goal
        print(f'{n:2d}  {label:9s} {count:7d}  {low:5d}')

if __name__ == '__main__':
    print(' n  test        count  lower')
    for n in range(18,23):
        run(n)
