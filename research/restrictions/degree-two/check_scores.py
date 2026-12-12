"""Upper-tail certificates for vertex-disjoint stars and odd cycles."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 300
BITS = 14
GRID = 1 << 32

def log_upper(a, b):
    """Upper bound on 2**BITS * log2(a/b) for 0 < a <= b."""
    assert 0 < a <= b
    k = b.bit_length() - a.bit_length()
    a <<= k
    if a < b:
        a <<= 1
        k += 1
    z, x = -k, (a*GRID + b-1)//b
    for _ in range(BITS):
        # Invariant: 2**j log2(original ratio) <= z + log2(x/GRID).
        z *= 2
        x = (x*x + GRID-1)//GRID
        if x >= 2*GRID:
            z += 1
            x = (x+1)//2
    assert GRID <= x <= 2*GRID
    return z + int(x > GRID)

# (number of leaves, 100*s) -> lower bound on D * C * h((1-s)/C)/2,
# where C = k*s + 1-s.
BONUS = {(1,60):145, (2,60):194, (2,74):158, (3,74):180, (3,100):0}

def verify_bonus():
    for (k,s),g in BONUS.items():
        p, q = 100-s, k*s+100-s
        assert 3*q % k == 0
        assert q**(3*q) >= ((p**p * (q-p)**(q-p))**3 << (2*g))

def verify_tail():
    """The logarithm tangent and the six per-vertex bounds in Section 6."""
    # e > sum through 6, ln 2 > 2*(1/3 + 1/81 + 1/1215 + 1/15309).
    assert F(1957,720) > F(2718,1000)
    assert 2*sum(F(1,j*3**j) for j in range(1,8,2)) > F(693,1000)
    assert (4 * F(2718,1000) * F(693,1000))**100 > 2**291
    for (k,s),g in {(1,50):150, **BONUS}.items():
        mass = F(k*s + 100-s,100)
        var = (mass/k)**2 * F(k*(k+2),16)
        cost = k+1 - F(g,D) - F(191,100)*mass + 4*var/3
        assert cost < -F(7,100)*(k+1)
    assert F(7,100)*30 > 2
    print("Variance bound verified for n >= 30")

def convolve(x, y):
    z = Counter()
    for i, c in x.items():
        for j, d in y.items():
            z[i+j] += c*d
    return z

@cache
def cycle(n):
    if n == 2:
        return Counter({0:3, D:1})
    # Initial bit, most recent bit, number of adjacent 11 pairs so far.
    states = Counter({(0,0,0):1, (1,1,0):1})
    for _ in range(n-1):
        new = Counter()
        for (a,b,t),count in states.items():
            new[a,0,t] += count
            new[a,1,t+b] += count
        states = new
    scores = Counter()
    for (a,b,t),count in states.items():
        scores[(t+a*b)*(D//2)] += count
    return scores

@cache
def balanced(n, minimum=2):
    if n == 0:
        return ((),)
    return tuple((j,) + tail for j in range(minimum,n+1)
                 if j == 2 or j % 2 for tail in balanced(n-j,j))

@cache
def stars(n):
    if n == 0:
        return {()}
    result = set()
    for b in range(1,(n-1)//2+1):
        for a in range(b+1,min(3*b,n-b)+1):
            s = 60 if a < 2*b else 74 if a < 3*b else 100
            k,r = divmod(a,b)
            block = ((k,s),)*(b-r) + ((k+1,s),)*r
            for more in stars(n-a-b):
                result.add(tuple(sorted(block+more)))
    return result

@cache
def balanced_law(parts):
    if not parts:
        return Counter({0:1})
    return convolve(cycle(parts[0]), balanced_law(parts[1:]))

@cache
def star_law(profile):
    if not profile:
        return 0,0,Counter({0:1})
    k,s = profile[-1]
    mass,bonus,counts = star_law(profile[:-1])
    weight = 3*(k*s+100-s)//k
    law = Counter({j*weight:comb(k,j) for j in range(k+1)})
    law[0] += 2**k
    return mass+k*weight, bonus+BONUS[k,s], convolve(counts,law)

def verify(n, profile, parts):
    # mass is D times total edge weight. bonus is D times entropy gain.
    mass, bonus, dist = star_law(profile)
    mass += (D//2)*sum(parts)
    bonus += (D//4)*sum(parts)
    dist = convolve(dist, balanced_law(parts))
    N = 1 << n
    assert sum(dist.values()) == N
    # Reserve compulsory zero-scoring strings before filling the top tail.
    used = total = 0
    if n < 10:
        if (3,100) not in profile:
            edges = sum(k for k,s in profile)+sum(parts)-parts.count(2)
            used = n+1-edges
        elif profile == ((3,100),):
            used = 8
    assert 0 <= used <= min(N//2,dist[0])
    dist[0] -= used
    tests = 0
    best = None
    for val,count in sorted(dist.items(), reverse=True):
        if not count:
            continue
        ends = [used+count]
        if used < N//2 < used+count:
            ends.append(N//2)
        for v in ends:
            if v < N//2:
                continue
            num = total + (v-used)*val
            if not num:
                continue
            tests += 1
            excess = ((n*D-bonus) << BITS) + mass*log_upper(num,v*mass) + D*log_upper(v,N)
            assert excess <= 0, (n, profile, parts, v, excess)
            best = max(best, excess) if best is not None else excess
        used += count
        total += val*count
    assert used == N and tests
    return tests, best

def endpoints(scores):
    """All upper-tail breakpoints in [1/2,1] together with the left endpoint."""
    N = sum(scores.values())
    assert N % 2 == 0
    used = total = 0
    for val, count in sorted(scores.items(), reverse=True):
        if used < N//2 < used+count:
            yield F(1,2), F(total+val*(N//2-used), N//2)
        total += val*count
        used += count
        if 2*used >= N:
            yield F(used,N), F(total,used)

def mixed():
    """No compulsory zeros when projecting onto the low vertices alone."""
    bad = set()
    cases = tests = 0
    for n in range(2,10):
        for parts in balanced(n):
            cases += 1
            for theta,y in endpoints(balanced_law(parts)):
                tests += 1
                # qbar = 2*y/(n*D), log2(4*qbar) + 2*log2(theta)/n <= 1/2
                if (8*y/(n*D))**(2*n) * theta**4 > 2**n:
                    bad.add(parts)
    assert bad == {(2,2,2), (2,2,3)}
    print("Mixed small profiles", cases, "endpoints", tests, "requiring bonus", sorted(bad))

def extra():
    # ln 2 > .693 by the atanh series and e > 2.718 by its Taylor series.
    assert sum(2*F(1,3)**i/i for i in (1,3,5,7)) > F(".693")
    assert sum(F(1,j) for j in (1,1,2,6,24,120,720)) > F("2.718")
    assert (F("2.718")*F(".693")*F(82,25))**8 > 2**21
    sets = tests = 0
    for n in (6,7):
        pairs = [(0,1),(2,3)]*2
        if n == 6:
            pairs += [(4,5)]*2
        else:
            pairs += [(4,5),(5,6),(6,4)]
        # Include also all possible new edges from the support to an outside bit.
        for a in range(n):
            for b in range(a+1,n+1):
                if pairs.count((a,b)) == 2:
                    continue
                scores = Counter()
                for x in product(range(2), repeat=n+1):
                    y = sum(x[i]*x[j] for i,j in pairs)
                    scores[F(82*y,25*n) + F(x[a]*x[b],4)] += 1
                sets += 1
                for theta,t in endpoints(scores):
                    tests += 1
                    # t + (2/n) log_2(theta) <= 5/4.
                    q = (t - F(5,4))*n/2
                    if q > 0:
                        assert theta.numerator**q.denominator << q.numerator <= theta.denominator**q.denominator, (n,a,b,theta,t,q)
    print("Augmented supports", sets, "endpoints", tests)

def direct_counts():
    """Independent consistency test on small score distributions."""
    tested = 0
    for n in range(3,12):
        for j in range(n+1):
            for profile in stars(j):
                for parts in balanced(n-j):
                    edges = []
                    start = 0
                    for k,s in profile:
                        weight = 3*(k*s + 100-s)//k
                        for i in range(1,k+1):
                            edges.append(((1 << start) | (1 << (start+i)),weight))
                        start += k+1
                    for size in parts:
                        # Two traversals of the same edge give mass one on a pair.
                        for i in range(size):
                            a, b = start+i, start+(i+1)%size
                            edges.append(((1 << a) | (1 << b),D//2))
                        start += size
                    assert start == n
                    actual = Counter(sum(w for e,w in edges if bits&e == e)
                                     for bits in range(1 << n))
                    assert actual == convolve(star_law(profile)[2], balanced_law(parts))
                    tested += 1
    print("Direct count through 11 vertices, profiles",tested)

def main():
    verify_bonus()
    verify_tail()
    cases = tests = 0
    for n in range(3,30):
        profiles = cuts = 0
        worst = None
        for j in range(n+1):
            for profile in stars(j):
                for parts in balanced(n-j):
                    count,margin = verify(n,profile,parts)
                    profiles += 1
                    cuts += count
                    if worst is None or margin > worst:
                        worst = margin
        print(n, "vertices", profiles, "profiles", cuts, "endpoints",
              "margin in millionths", -worst*10**6//(D << BITS))
        cases += profiles
        tests += cuts
    print("Total profiles",cases,"endpoints",tests)
    mixed()
    extra()
    direct_counts()

if __name__ == "__main__":
    main()
