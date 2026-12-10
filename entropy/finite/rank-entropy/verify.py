"""Replay nonnegative combinations of rank, Gram and Shannon inequalities."""
from collections import defaultdict
from functools import cache
from math import comb, perm
from pathlib import Path
import json
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ROOT = Path(__file__).resolve().parent
LOG = 10**16
DEN = 10**50
WT = 10**12
PRICE = 10**16


def series(u, v):
    # 2 atanh(u/v) for 0 <= u/v <= 1/3. Floor each term.
    assert 0 <= 3*u <= v and v > 0
    a, b, total = u, v, 0
    for i in range(24):
        total += (2*LOG*a) // ((2*i+1)*b)
        a *= u*u
        b *= v*v
    # Tail <= (9/4) * 3^(-49) < 1/LOG.
    return total, total+25


@cache
def logs(p, q=1):
    assert type(p) is type(q) is int and min(p,q)>0
    if p<q:
        lo, hi = logs(q,p)
        return -hi, -lo
    z = 0
    while p >= 2*q:
        z += 1
        q *= 2
    lo, hi = series(p-q,p+q)
    a, b = series(1,3)
    return lo+z*a, hi+z*b


@cache
def split(u,v):
    return (u+v)*logs(u+v)[0] - u*logs(u)[1] - v*logs(v)[1]


def entropy(n,L):
    """Lower bound for L^2 times output entropy, in LOG units."""
    q = (L+n-1)//2
    V = [0]*(L+1)
    for t in range(2,L+1):
        V[t] = max(V[v]+V[t-v]+v for v in range(1,t//2+1))
    inf = 10**50

    @cache
    def cost(j,d):
        if d==1:
            assert j>=2
            return min((q-b)*split(b,2) for b in (2,min(q,j)))
        return min((q-b)*((d-1)*split(1,1)+split(b-d+1,1))
                   for b in (d,min(q,j+d)))

    @cache
    def best(s,j,prev):
        if j>=q:
            return 0
        if not s or L-j>2**s:
            return inf
        low = max((prev+1)//2, (3*(n-s+1)+1)//2 - j, 2 if j<2 else 1)
        high = min(L-q, (L-j)//2, V[L-j]//s)
        return min((cost(j,d)+best(s-1,j+d,d) for d in range(low,high+1)),
                   default=inf)
    dp = best(n,0,2)
    assert 0<=dp<inf
    return (16180339*q*L*logs(L)[0]+3819660*dp)//10**7


def k(a,b,u):
    return min(a,b), max(a,b), u


def F(a):
    return k(a,a,a)


def S(a):
    return ('S',a)


def W(a,b,u):
    return ('w',a,b,u)


@cache
def hull(a):
    return [tuple(map(int,r.split())) for r in (ROOT / f'h{a}').read_text().splitlines()]


def check_traces():
    with tempfile.TemporaryDirectory() as tmp:
        for name in ('overlap/check_overlap','profiles'):
            exe = Path(tmp)/'check'
            subprocess.run(['g++','-std=c++17','-O3',str(ROOT/(name+'.cpp')),'-o',exe],check=True)
            if name!='profiles':
                subprocess.run([exe],check=True)
                continue
            for a, expected in enumerate((12,71,681,11981),3):
                data = subprocess.check_output([exe,str(a)],text=True)
                profiles = {tuple(map(int,r.split())) for r in data.splitlines()}
                assert len(profiles)==expected
                for v in hull(a):
                    assert len(v)==a
                    for p in profiles:
                        assert len(p)==a and sum(x*y for x,y in zip(p,v))<=0


class Rows(dict):
    def add(self,terms,*label,bb=0):
        assert label not in self
        self[label] = terms,bb

    def eq(self,terms,*label,bb=0):
        self.add(terms,*label,bb=bb)
        self.add([(v,-w) for v,w in terms],*label,'rev',bb=-bb)


@cache
def gram(n, a, b, u, l):
    j = a + b - u
    return sum(((-1) ** i * comb(l, i) * perm(j, l - i) * perm(n - u, l - i) * perm(a - j, i) * perm(b - j, i) for i in range(l + 1)))

def model(o, n, L, d=3, disj=True, extra=True, limited=False):
    o.n = n
    o.L = L
    o.d = d
    A = range(d, n - 1)
    t = (L - n + 1) // 2
    rn = lambda a, b: range(max(a, b), min(n, a + b) + 1)

    def rankSum(j, c):
        return [(S(j), c)] + ([(F(j), c)] if j < n - 1 else [])
    eq = o.eq
    add = o.add
    eq([(F(a), 1) for a in A], 'size', bb=L)
    eq([(S(n), 1)], 'u', bb=1)
    eq([(S(b), 1) for b in range(d, n)], 'sum', bb=n)
    add([(S(b), n - 1 - b) for b in A], 'comps', bb=n - 1)
    add([(k(a, a + 1, a + 1), -1) for a in range(d, n - 2)], 'edges', bb=-2 * n)
    add([(F(a), a) for a in A] + [(S(b), 4 * (n - 1 - b)) for b in A], 'tot', bb=n * t)
    for a in A:
        f = F(a)
        e = n - a

        def sm(w):
            return [(k(a, b, u), w(b, u)) for b in A for u in rn(a, b)]

        def inner(w):
            return [(W(a, b, u), w(u - b - 1, n - u)) for b in range(d, n) for u in rn(a, b) if b < u]

        def outer(w):
            return [(W(a, b, b), w(n - 1 - b)) for b in range(a, n)]
        eq(sm(lambda b, u: 1) + [(f, -L)], 'mass', a)
        eq(inner(lambda i, j: 1) + [(f, -a)], 'im', a)
        eq(outer(lambda i: 1) + [(f, -e)], 'om', a)
        eq([(W(a, n, n), 1), (f, -1)], 'top', a)
        eq([(W(a, a, a), 1)], 'nest', a)
        add(sm(lambda b, u: a + b - u) + [(f, -t * a)] + inner(lambda i, j: 4 * i), 'di', a)
        add(sm(lambda b, u: u - a) + [(f, -t * e)] + inner(lambda i, j: 4 * j) + outer(lambda i: 4 * i), 'do', a)
        add(inner(lambda i, j: i + j) + outer(lambda i: i) + [(f, 1 - n)], 'cover', a)
        if disj and d == 3:
            for ext in (0, 1):
                add([(t, u - a if ext else a + 3 - u) for u in rn(a, 3) for t in [k(a, 3, u), W(a, 3, u)]] + [(f, -(e if ext else a))], 'trdis', a, ext)
            add([(k(a, 3, u), 1) for u in rn(a, 3)] + [(f, -(n // 3))], 'cap', a)
            if a == 3:
                add([(k(3, 3, u), 1) for u in (4, 5)], 'disj')
            add([(k(a, 3, a), 1), (W(a, 3, a), 1), (f, -(a // 3))], 'within', a)
            if e >= 3:
                add([(k(a, 3, a + 3), 1), (W(a, 3, a + 3), 1), (f, -(e // 3))], 'beyond', a)
        for b in A:
            for u in rn(a, b):
                j = a + b - u
                add([(k(a, b, u), 1)] + rankSum(u, -comb(u, a) * comb(a, j)), 'hi', a, b, u)
        for r in range(e + 1):
            u = a + r

            def term(j, c):
                b = r + j
                return [] if b < d else [(W(a, b, u), c)] + ([(k(a, b, u), c)] if b < n - 1 else [])
            add(term(a, 1) + [(f, -comb(e, r))], 'sz', a, r)
            for j in range(max(0, d - r), a):
                add(term(j, 1) + term(a, -comb(a, j)), 'share', a, r, j)
            if a <= 6:
                for i, row in enumerate(hull(a)):
                    add(sum([term(j, int(v)) for j, v in enumerate(row, 1) if v], []), 'hull', a, r, i)
            else:
                for j in range(max(1, d - r + 1), a):
                    add(term(j - 1, a - j + 1) + term(j, 1 - j) + term(a, -comb(a, j)), 'shadow', a, r, j)
                if extra:
                    for j in range(max(1, d - r), a):
                        for z in (1, 2, 4, 8, 16):
                            if z >= comb(a, j) or (limited and j > 3):
                                continue
                            add(term(j, 2 * z) + term(a, -z * (z + 1)) + sum([term(p, -comb(p, j) * comb(j, 2 * j - p)) for p in range(j + 1, min(2 * j, a) + 1)], []), 'jpair', a, r, j, z)
    if d == 3:
        add([(W(3, b, u), 1) for b in range(3, n) for u in rn(3, b) if u - b > 1], 'order3')
        for r in range(3, n - 2):
            for j in range(4):
                b = r + j
                u = r + 3
                add([(('cube', r), comb(3, j)), (W(3, b, u), -1)] + ([(k(3, b, u), -1)] if b < n - 1 else []), 'cube', r, j)
        eq([(('cube', r), 1) for r in range(3, n - 2)] + [(F(3), -1)], 'cubes')
    for b in range(d, n):
        eq([(W(a, b, u), 1) for a in A for u in rn(a, b)] + [(S(b), -L)], 'removed', b)
        add([(W(a, b, b), -1) for a in A if a <= b] + [(S(b), L - t)], 'avoid', b)
    return A


def check(n,m,path,J=None):
    assert 15<=n<=18 and 51<=m<=141 and m%2==1
    L = m-n-2
    lo = entropy(n,L)
    rows = Rows()
    A = model(rows,n,L)
    if J is not None:
        assert 0<=J<=n//3
        for a in A:
            rows.eq([(v,1) for u in range(a,min(a+3,n)+1)
                     for v in (k(a,3,u),W(a,3,u))]+[(F(a),-J)],'count',a)
        for i in range(1,J+1):
            rows.add([(S(3*i),-1)]+([(F(3*i),-1)] if 3*i in A else []),
                     'unions',i,bb=-comb(J,i))
    X = defaultdict(int)
    rhs = 0
    # Multiply each inequality by L*DEN and its nonnegative integer price.
    for tag,price in json.loads(path.read_text()):
        name,*args = tag
        assert type(price) is int and price>=0
        if name=='gram':
            ell,*vec = args
            assert all(type(i) is int for i in args) and 0<=ell<=n//2
            B = range(max(3,ell),min(n-2,n-ell)+1)
            assert len(B)==len(vec)
            for a,x in zip(B,vec):
                for b,y in zip(B,vec):
                    if not x*y:
                        continue
                    c = -price*L*x*y
                    for u in range(max(a,b),min(a+b,n)+1):
                        X[k(a,b,u)] += c*gram(n,a,b,u,ell)
        elif name=='en':
            assert len(args)==n-2
            weights = {u:logs(w,WT)[0] for u,w in enumerate(args,3)}
            c = price*(DEN//LOG)
            rhs += c*(L*L*(2*logs(L)[1]-LOG)-lo)
            for a in A:
                for b in A:
                    for u in range(max(a,b),min(a+b,n)+1):
                        X[k(a,b,u)] += c*weights[u]
            for u,w in enumerate(args,3):
                X[S(u)] -= price*(DEN//WT)*w
                if u in A:
                    X[F(u)] -= price*(DEN//WT)*w
        else:
            terms,b = rows[tuple(tag)]
            c = price*L*DEN
            rhs += b*c
            for v,w in terms:
                X[v] += w*c

    # The entries in each of the four blocks have bounded total mass.
    mass = {'y':L*L,'w':(n+1)*L,'S':n+1,'cube':L}
    smallest = dict.fromkeys(mass,0)
    for v,c in X.items():
        key = 'y' if type(v[0]) is int else v[0]
        smallest[key] = min(smallest[key],c)
    gap = sum(mass[t]*smallest[t] for t in mass)-rhs
    assert type(gap) is int and gap>0, (n,m,gap,smallest)
    millionths = gap*10**6//(DEN*PRICE*L)
    print(f'n={n} m={m} J={str(J) if J is not None else "*"}  certified separation >= {millionths} / 1000000',flush=True)
    return millionths


if __name__=='__main__':
    check_traces()
    for n in range(15,25):
        for m in range(2*n+3,51,2):
            L = m-n-2
            q = (L+n-1)//2
            assert 1618*q*logs(L)[0] > 1000*L*logs(m-1)[1]
    print("Direct entropy comparison passed through 49.")
    for n,limit in [(15,139),(16,133),(17,133),(18,131)]:
        for m in range(51,limit+1,2):
            check(n,m,ROOT/'dual'/f'{n}-{m}.json')
    for n,m in [(15,141),(16,135),(18,133)]:
        for J in range(n//3+1):
            check(n,m,ROOT/'dual'/f'{n}-{m}-{J}.json',J)
    print("All listed cases passed.")
