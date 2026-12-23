"""Independent finite diagnostics for the analytic steps, not interval proofs."""
from itertools import product
from math import log, sqrt


def h(x):
    return -x*log(x)-(1-x)*log(1-x) if 0 < x < 1 else 0.


def trace(rows, mask):
    freq = {}
    for x in rows:
        freq[x & mask] = freq.get(x & mask, 0)+1
    return sum((n/len(rows))*log(len(rows)/n) for n in freq.values())


def binary(rows, w):
    m = len(rows)
    p = [sum((x >> i) & 1 for x in rows)/m for i in range(3)]
    u2 = 0.
    for i,j in product(range(3),repeat=2):
        joint = sum((x >> i) & (x >> j) & 1 for x in rows)/m
        u2 += w[i]*w[j]*(joint-p[i]*p[j])**2
    ent = [trace(rows, mask) for mask in range(8)]
    single = sum(w[i]*h(p[i]) for i in range(3))
    # Exact distribution of the subset of indices sampled, allowing repeats.
    dist = [1.]+[0.]*7
    for k in range(1,41):
        new = [0.]*8
        for mask,i in product(range(8),range(3)):
            new[mask | (1 << i)] += dist[mask]*w[i]
        dist = new
        saved = single-sum(x*y for x,y in zip(dist,ent))/k
        if saved+1e-12 < 2*sqrt(u2)-.5/sqrt(k):
            raise ArithmeticError(rows,w,k)


def slope(q,s):
    return max(s*log(1-q**s)/log(1-q),h(q**s)/h(q))


def test_slope():
    count = 0
    for i in range(1,100):
        q = i/100
        for s in range(2,22):
            b = slope(q,s)
            for j in range(1,101):
                r = q+(1-q)*j/100
                x = q/r
                if x**s*h(r**s)+1e-12 < h(q**s)-b*(h(q)-x*h(r)):
                    raise ArithmeticError(q,s,r)
                count += 1
    return count


if __name__ == '__main__':
    for a in range(1,256):
        rows = [x for x in range(8) if a >> x & 1]
        for w in [(1/3,)*3, (.1,.2,.7), (.5,.5,0.)]:
            binary(rows,w)
    print('Sampled trace checks on all nonempty binary supports in dimension 3:',255*3*40)
    print('Two-point comparisons across orders 2 to 21:',test_slope())
