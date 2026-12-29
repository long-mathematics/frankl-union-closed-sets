"""Check small-member counts over a range of family sizes by exact rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as Fr
from math import comb, perm
from pathlib import Path
from functools import lru_cache
import gzip
import json
if not __debug__:
    raise RuntimeError("Run without Python optimization.")
HERE=Path(__file__).resolve().parents[3]/"feedback"/"ranks"

def Y(a,b,u):return (min(a,b),max(a,b),u)
def f(a):return Y(a,a,a)
def W(a,b,u):return ('W',a,b,u)
def S(a):return ('S',a)
def P(a):return ('P',a)
def Q(a):return ('Q',a)
def rank(a,b):return range(max(a,b),min(13,a+b)+1)
def gram(a,b,u,l):
    j=a+b-u
    return sum((-1)**i*comb(l,i)*perm(j,l-i)*perm(13-u,l-i)*perm(a-j,i)*perm(b-j,i)
               for i in range(l+1))
def read(name):return [tuple(map(int,r.split()))for r in (HERE/name).read_text().splitlines()]
def scale(x,r):return [(t,x*w)for t,w in r]
A=range(3,12)
B=range(3,14)
N=10**9
def intervals(x):
    # For 1 <= x <= 2, log x equals 2 atanh((x-1)/(x+1)).
    z=(x-1)/(x+1)
    lo=sum(2*z**i/i for i in range(1,23,2))
    return lo,lo+3*abs(z)**23
@lru_cache(None)
def logbounds(x):
    x=Fr(x)
    assert x>0
    h=0
    while x>2:x/=2;h+=1
    while x<1:x*=2;h-=1
    lo,hi=intervals(x)
    a,b=intervals(Fr(2))
    lo+=min(a*h,b*h)
    hi+=max(a*h,b*h)
    return Fr((lo*N).__floor__(),N),Fr((hi*N).__ceil__(),N)
def U(t):
    # outward upper bound for the convex function
    a,b=logbounds(t)
    p=Fr(191*t-8090,1000)
    return max(a*p,b*p)-t
def outputs(u):
    return [(Y(a,b,u),1)for a in A for b in A if max(a,b)<=u<=a+b]
def size(u):return [(Q(u),1)]+([(P(u),1)]if u in A else [])
def make(lo,hi,entropies,grams):
    C = 78
    # In each row, the left side is at most the right side.
    # The symbol y was a slack during discovery. Its value here is zero.
    rows=[]
    def add(terms,b=0):
        line=defaultdict(int)
        for x,c in terms:line[x]+=c
        rows.append(({x:c for x,c in line.items()if c},b))
    def eq(terms,b=0):
        add(terms,b)
        add(scale(-1,terms),-b)
    eq([(f(a),1)for a in A],1)
    eq([(S(b),1)for b in range(3,13)]+[(S(13),-13)])
    add([(S(b),12-b) for b in A]+[(S(13),-C)])
    eq([(Q(13),1)],1)
    add([(f(a),2*a)for a in A]+[(S(13),13*11)],13)
    # Aggregate each residual anchor against residual and removed rows.
    for a in A:
        e=13-a
        def sm(w):
            return [(Y(a,b,u),w(b,u))for b in A for u in rank(a,b)]
        def inner(w):
            return [(W(a,b,u),w(u-b-1,13-u))for b in range(3,13)for u in rank(a,b)if b<u]
        def outer(w):
            return [(W(a,b,b),w(12-b))for b in range(a,13)]
        eq(sm(lambda b,u:1)+[(P(a),-1)])
        eq(inner(lambda i,j:1)+[(f(a),-a)])
        eq(outer(lambda i:1)+[(f(a),-e)])
        eq([(W(a,13,13),1),(f(a),-1)])
        eq([(W(a,a,a),1)])
        add(sm(lambda b,u:2*(a+b-u))+[(f(a),12*a-max(6,a)),(P(a),-a)])
        add(sm(lambda b,u:2*(u-a))+[(f(a),12*e-max(6,e)),(P(a),-e)])
        add(inner(lambda i,j:i+j)+outer(lambda i:i)+[(f(a),-C)])
        for b in A:
            for u in rank(a,b):
                v=comb(u,a)*comb(a,a+b-u)
                add([(Y(a,b,u),1),(S(u),-v)]+([(f(u),-v)]if u in A else []))
        # Union-closed families on the interior of the anchor.
        for r in range(e+1):
            u=a+r
            def term(j,c):
                b=r+j
                return [] if b<3 else [(W(a,b,u),c)]+([(Y(a,b,u),c)]if b in A else [])
            add(term(a,1)+[(f(a),-comb(e,r))])
            for j in range(max(0,3-r),a):add(term(j,1)+term(a,-comb(a,j)))
            if a<=6:
                for row in read('h%d'%a):
                    add(sum([term(j,z)for j,z in enumerate(row,1)if z],[]))
            else:
                for j in range(max(1,4-r),a):
                    add(term(j-1,a-j+1)+term(j,1-j)+term(a,-comb(a,j)))
                for j in range(max(1,3-r),a):
                    for z in (1,2,4,8,16):
                        if z>=comb(a,j):continue
                        add(term(j,2*z)+term(a,-z*(z+1))+sum([term(p,-comb(p,j)*comb(j,2*j-p))for p in range(j+1,min(2*j,a)+1)],[]))
    for b in range(3,13):
        eq([(W(a,b,u),1)for a in A for u in rank(a,b)]+[(Q(b),-1)])
        add([(W(a,b,b),-2)for a in A if a<=b]+[(Q(b),1),(S(b),10)])
    # Principal filters
    for a in A:
        d=13-a
        def count(h,c):
            return [(v,c)for v in (([Y(a,a+h,a+h)]if a+h in A else [])+[W(a,a+h,a+h)])]
        for j in range(1,d):
            for h in range(2,min(j+1,d)+1):
                add(count(1,comb(j,h-1))+count(h,-1)+[(f(a),comb(j,h)-j*comb(j,h-1))])
        for j in range(1,d-1):
            add(count(j,d-j)+count(j+1,-j)+[(f(a),-comb(d,j+1))])
        if 3<=d<=6:
            for row in read(f'h{d}'):
                add([(v,w*c) for j,w in enumerate(row,1) for v,c in count(j,1)])
    add([(P(3),1),(Q(3),1)],6)
    # Positive semidefinite kernels.
    for l in range(7):
        for a in A:
            if min(a,13-a)>=l:
                add([(Y(a,a,u),-gram(a,a,u,l))for u in rank(a,a)])
    for l,v in grams:
        assert 0<=l<=7 and len(v)==9
        T=[a for a in A if min(a,13-a)>=l]
        add([(Y(a,b,u),-gram(a,b,u,l)*Fr(v[a-3]*v[b-3],N*N))for a in T for b in T for u in rank(a,b)])
    # homogeneous intervals
    mass=[(P(a),1)for a in A]
    add(mass+[('y',1)],hi)
    add(scale(-1,mass)+[('y',1)],-lo)
    add([(S(13),lo),('y',1)],1)
    add([(S(13),-hi),('y',1)],-1)
    for a in range(3,13):
        for R,T in [(S,Q)]+([(f,P)]if a in A else []):
            add([(R(a),lo),(T(a),-1),('y',1)])
            add([(R(a),-hi),(T(a),1),('y',1)])
    # Secant of the upper bounds on the scalar entropy expression.
    slope=(U(hi)-U(lo))/(hi-lo)
    for c in entropies:
        assert len(c)==11 and all(x>0 for x in c)
        row=scale(-slope,mass)+[('y',1)]
        for u,w in zip(B,c):
            x=Fr(w,N)
            row+=scale(logbounds(x)[0],outputs(u))+scale(-x,size(u))
        add(row,U(lo)-lo*slope)
    return rows


def replay(record):
    lo, hi = record['lo'], record['hi']
    assert 49 <= lo < hi <= 8192
    rows = make(lo, hi, record['en'], record['gr'])
    den = 10**19
    total = defaultdict(Fr)
    rhs = 0
    for i, weight in record['prices']:
        assert 0 <= i < len(rows) and weight > 0
        terms, bound = rows[i]
        rhs += weight*bound
        for v, c in terms.items():
            total[v] += weight*c
    mult = record['mult']
    assert mult in (1, 3)
    for a in (3, 4):
        w = mult if a == 3 else 1
        total[P(a)] += den*w
        total[Q(a)] += den*w
    # Every normalized coordinate is between 0 and hi+13.
    err = (hi+13)*sum(min(0, c) for v, c in total.items() if v != 'y')
    lower = Fr(err-rhs, den)
    assert lower > (17 if mult == 1 else 22)
    print(mult, lo, hi, len(record['prices']), lower*10**6//1)
    return lo, hi


def integers(x):
    if isinstance(x, dict):
        return all(integers(v) for v in x.values())
    if isinstance(x, list):
        return all(integers(v) for v in x)
    return type(x) is int


if __name__ == '__main__':
    path = Path(__file__).with_name('certificates.json.gz')
    records = json.loads(gzip.decompress(path.read_bytes()))
    assert integers(records)
    print('triple_weight lo hi multipliers lower_bound_in_millionths')
    last = {1: 49, 3: 49}
    for record in records:
        lo, hi = replay(record)
        m = record['mult']
        assert lo == last[m]
        last[m] = hi
    assert last == {1: 8192, 3: 8192}
    print('Verified t + b >= 18 and 3t + b >= 23.')
