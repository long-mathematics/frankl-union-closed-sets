"""Exact checks for the examples, overlap exponents, and finite transport tests."""
from fractions import Fraction as Q
from itertools import product


def require(ok):
    if not ok:
        raise ArithmeticError("check failed")


def closed(family):
    return all(a | b in family for a in family for b in family)


def product_rows(a,b):
    return {x | y for x in a for y in b}


def frequencies(family, d):
    return [Q(sum(x >> i & 1 for x in family), len(family)) for i in range(d)]


def example(d):
    m = (1 << d)-2
    a = set(range(1 << d))-{1,2}
    b = set(range(1 << d))-{0,4}
    require(len(a)==len(b)==m and closed(a) and closed(b))
    require(product_rows(a,b)==b)
    pa,pb = frequencies(a,d),frequencies(b,d)
    require(pa[2]==Q(1,2)+Q(1,m) and pb[2]==Q(1,2))
    require(max((x+y)/2 for x,y in zip(pa,pb)) <= Q(1,2)+Q(1,m))
    require((a-b)=={0,4} and (b-a)=={1,2})
    # Leaving a trace unchanged and adding the marked bit to positive rows.
    f = a | {v+(1 << d) for v in b}
    require(closed(f))
    return m


def powers():
    a,b = {0,1,3,7},{4,5,6,7}
    require(closed(a) and closed(b) and product_rows(a,b)==b)
    # Destination weights in eighths. Each pair can be coupled over its output.
    from_a = [(0,4),(0,6),(1,5),(1,5),(3,7),(3,7),(7,7),(7,7)]
    from_b = [(4,4),(4,7),(5,5),(5,5),(6,6),(6,7),(7,7),(7,7)]
    for source,edges in ((a,from_a),(b,from_b)):
        require(all(x in source and y in b and x|y==y for x,y in edges))
        require(all(sum(x==v for x,y in edges)==2 for v in source))
        require([sum(y==v for x,y in edges) for v in sorted(b)]==[1,2,1,4])
    # Tight upper-set means for the two nonconstant log-mass increments.
    for bitset,weight in [(1,6),(3,4)]:
        require(2*sum(x&bitset==bitset for x in a)==weight)
    require(2*3+2*2+4*1==14)  # entropy 14/8 bits
    for k in (1,2,3):
        def words(rows):
            return {sum(v<<(3*i) for i,v in enumerate(t)) for t in product(rows,repeat=k)}
        left,right=words(a),words(b)
        require(product_rows(left,right)==right)
        require(len(left)==len(right)==4**k)


def increasing_sets(f):
    rows=sorted(f)
    for mask in range(1<<len(f)):
        a={x for i,x in enumerate(rows) if mask>>i&1}
        if all(x|y in a for x in a for y in f):
            yield a


def binary_splits():
    families=cases=cuts=strict=0
    for index in range(1,1<<8):
        f={i for i in range(8) if index>>i&1}
        if not closed(f):
            continue
        families+=1
        upper=list(increasing_sets(f))
        for b in upper:
            a=f-b
            if not a or not b or not closed(a):
                continue
            cases+=1
            ab=product_rows(a,b)
            require(ab<=b and closed(b))
            # Uniform input laws can be transported to uniform on b exactly
            # when the product is b and the upper cuts all hold.
            bad=False
            for g in upper:
                cuts+=1
                x=Q(len(g&a),len(a))
                y=Q(len(g&b),len(b))
                require(not x or y>0)
                if x>y:
                    bad=True
            if ab==b and bad:
                strict+=1
    print('Three-point families, splits, upper cuts, full products failing domination:',
          families,cases,cuts,strict)


def exponents():
    for bound in (Q('.40168055558'),Q('.40421009919')):
        p,t=Q('.425'),Q('.4')
        e=1-(p/bound-1)/(2*t*t)
        print('At cap .425 and densities >= .4, exponent x 10^5 floored:', e*10**5//1)
        require(e>Q('.81857'))
        if bound>Q('.40421'):
            require(e>Q('.83927'))


def log_bounds(x):
    # Rational bounds by the atanh series after power-of-two reduction.
    if x < 1:
        l,h = log_bounds(1/x)
        return -h,-l
    if x > 2:
        l,h = log_bounds(x/2)
        a,b = log_bounds(Q(2))
        return l+a,h+b
    z = (x-1)/(x+1)
    lo = 2*sum(z**k/k for k in range(1,32,2))
    return lo,lo+2*z**33/(33*(1-z*z))


def finite():
    for m,k,thresholds in [(521,260,(13,14)), (523,261,(13,14)), (1000,499,(19,20))]:
        r,q=Q(k,m),1-Q(k,m)
        mean_hi=q*log_bounds(Q(m-k))[1]+r*log_bounds(Q(k))[1]
        for d,least in zip((Q('.40168055558'),Q('.40421009919')),thresholds):
            def low(x):
                return log_bounds(x)[0]
            # An upper event with at least k rows, intersecting in at most least-1.
            a,b=Q(k-least+1,m-k),Q(least-1,k)
            require(0<b<a<1)
            kl=a*low(a/b)+(1-a)*low((1-a)/(1-b))
            require(r*q*(low(q/r)+2*kl)>(r/d-1)*mean_hi)
        print('Size, degree, overlap lower bounds:',m,k,*thresholds)


if __name__=='__main__':
    binary_splits()
    powers()
    print('Exact example checked through three copies. Loss per copy in bits:',Q(1,4))
    print('Near-half block sizes:',[example(d) for d in range(3,9)])
    exponents()
    finite()
