"""Outward rational arithmetic for the covariance bound. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, isqrt

N = 6*10**10
R = N//6
GRID = 10000
BINS = 160


def require(test, *args):
    if not test:
        raise ArithmeticError(args)


def down(x):
    return int((x*N)//1)


def up(x):
    return -down(-x)


def small_log(y):
    # 1 <= y <= 2. Sum 2 atanh(z) with powers rounded down at scale D.
    D = N**2
    z = (y-1)/(y+1)
    require(0 <= z <= Q(1,3))
    num, den = z.numerator, z.denominator
    power = D*num//den
    total = 0
    for k in range(1, 32, 2):
        total += 2*(power//k)
        power = power*num**2//den**2
    # Each power loses < 2/D. Terms and rounding lose < 100/D in all.
    # Tail <= 2/(33*3^33*(1-1/9)).
    return Q(total, D)


@lru_cache(None)
def logs(y):
    require(y >= 1)
    k = 0
    while y > 2:
        k += 1
        y /= 2
    lo = small_log(y)+k*LN2
    return lo, lo+Q(k+1,N)


LN2 = small_log(Q(2))


def entropy(y, end):
    return y*logs(1/y)[end]+(1-y)*logs(1/(1-y))[end]


def exp_hi(t):
    require(0 < t <= 2)
    term = total = Q(1)
    for j in range(1, 21):
        term *= t/j
        total += term
    return total+term*t/(21-t)


def drop(gap, variance):
    # Upper bound on (sqrt(gap^2 + variance) - gap)/2, in grid units.
    return (isqrt(gap*gap+variance)+1-gap+1)//2 if variance else max(0,-gap)


def band(i):
    a,b = Q(i,GRID),Q(i+1,GRID)
    l,h = 1-b,1-a
    xm,xp = 1-2*b,1-2*a
    f = down(a*h*(2+2*xm**2/3+2*xm**4/5))
    target = up((4*b/5+Q(18,100))/6)
    hc = entropy(b,1)
    logc = logs(1/b)[0]
    d2 = hc-entropy(l*l,0)+b*l*logs(h/a)[1]
    slope = logs((2-a)/l)[1]
    # Each row gives the values at u = j/(4 BINS), for each tilt.
    base = []
    for s in range(2,22):
        zlo = 1-h**s
        beta = max(s*logs(1/zlo)[1]/logc,entropy(h**s,1)/entropy(a,0))
        gain = down(2*(1-beta))
        require(gain >= 0, i,s,gain)
        T = sum(comb(s,j)*(h*h)**(s-j)*(b*l)**(j-2) for j in range(2,s+1))
        curves = []
        if s == 2:
            # Exact tangent at z_2. Only the truncation costs anything.
            curves.append((0,down(Q(1,6)-d2),up(slope*slope*T/(4*BINS)**2)))
        tilts = PAIR if s == 2 else HIGH if s <= 6 else HIGH[1:7:3]
        for t,et in tilts:
            avg = t*zlo-logs(1+b*(et-1))[1]
            curves.append((down(avg-d2 if s == 2 else avg),R-down(avg),
                           up(t*t*T/(4*BINS)**2)))
            # A separate bound using the upper endpoint of the score.
            cap = min(avg,Q(1,6)-t*(min(s*b,1)-zlo))
            curves.append((down(cap-d2 if s == 2 else cap),0,0))
        if s >= 3:
            curves.append((0,0,0))
        cols = []
        shift = down(entropy(l**s,0)-hc) if s >= 3 else 0
        for value,gap,scale in curves:
            cols.append([shift + gain*j//(4*BINS) + value - drop(gap,scale*N*j*j)
                         for j in range(BINS+1)])
        # For each bin select one curve valid over its whole length.
        base.append([max(min(col[j],col[j+1]) for col in cols) for j in range(BINS)])
    best = [N]*20
    for j,err in enumerate(base[0]):
        # C_s=(c(s-2)-x)*F + (c(s-2)/x-1)*err + bound_s - target*(s-2)
        err = min(0,err)
        if err < 0:
            require(xm>0,i,j,err)
        ratio = 0 if err == 0 else b/xm
        af = (a*f+ratio*err)//1
        pair = -((-(xp*f+err))//1)
        best[0] = min(best[0],af-target)
        for s in range(3,22):
            margin = (s-2)*(af-target)-pair+base[s-2][j]
            best[s-2] = min(best[s-2],margin)
            require(margin>0,i,j,s,margin,err)
    require(best[0] >= N//25,i,best[0])
    return best


PAIR = [(Q(t,100),exp_hi(Q(t,100))) for t in (35,42,49,56,63,70,77,84,91,98,105)]
HIGH = [(Q(t,10),exp_hi(Q(t,10))) for t in range(4,17)]


if __name__ == '__main__':
    require(Q(100,N**2)+Q(2*9,33*3**33*8)<Q(1,N))
    best = [N]*20
    for i in range(4*GRID//10, GRID//2):
        best = list(map(min,best,band(i)))
    print('Frequency bands, covariance bins:', GRID//10, BINS)
    print('Minimum tail slope in millionths:', int(best[0]*10**6//N))
    for s in range(3,22):
        print('Order',s,'margin in millionths:',int(best[s-2]*10**6//N))
    require(20*Q(1,25)>logs(Q(2))[1]+Q(1,10))
    print('Tail from order 22 passed.')
