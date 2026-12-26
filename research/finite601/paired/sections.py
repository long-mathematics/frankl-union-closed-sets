"""Moment inequalities for three families on the complement of a point."""
from paired import counts, integer
from limits import comb, intersects, plus, point, sizes
from math import perm
from functools import cache

@cache
def cell(hi,x,a,y,b,h):
    if x>y or x==y and a>b:return cell(hi,y,b,x,a,h)
    v=15*comb(14,a)*comb(a,h)*comb(14-a,b-h)
    if x==0:
        if y==0:return {(712,a,b,h):min(v,15*hi**2)}
        return counts(a,b,h,y==2)
    return {k:v for k in point(a+int(x==2),b+int(y==2),h+int(x==y==2),15)}
def gram(hi,l):
    U=[(x,a)for x in range(3)for a in range(l,15-l)if a+int(x==2)>=3 or x==1 and a==0]
    def entry(x,a,y,b):
        def g(h):
            return sum((-1)**i*comb(l,i)*perm(h,l-i)*perm(14-a-b+h,l-i)*perm(a-h,i)*perm(b-h,i) for i in range(l+1))
        return plus(*[(g(h),cell(hi,x,a,y,b,h))for h in intersects(a,b,14)])
    return U,[[entry(*i,*j)for j in U]for i in U]
def squares(hi,directions):
    assert len(directions)==8
    for l,ds in enumerate(directions):
        U,G=gram(hi,l)
        for i in range(len(G)):
            yield integer(plus((-1,G[i][i])))
        for d in ds:
            assert all(type(v)==int for v in d) and len(d)==len(U)
            yield integer(plus(*[(-x*y,c)for x,row in zip(d,G)for y,c in zip(d,row)if x*y]))
def more(hi):
    for a in range(3,15):
        for b in range(a,15):
            # If A subset B and A+i present, then B+i is present.
            yield integer(plus((1,cell(hi,0,a,1,b,a)),(-1,cell(hi,0,a,0,b,a))))
        # Positive section size plus one is at most negative section size.
        for f in [[(1,0)],[(1,1),(-1,0)],[(1,2),(-1,0)]]:
            def count(y,b,h):
                return plus(*[(c,cell(hi,t,a,y,b,h)) for c,t in f])
            lower=plus(*[(1,count(1,b,h)) for b in sizes(14) for h in intersects(a,b,14)])
            upper=plus(*[(1,count(2,b,h)) for b in range(2,15) for h in intersects(a,b,14)])
            yield integer(plus((1,upper),(-1,lower),(1,count(1,0,0))))
