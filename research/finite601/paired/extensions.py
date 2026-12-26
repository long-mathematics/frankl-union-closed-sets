"""Distribute pairs of fixed input ranks by the number of extensions of their union."""
from sections import comb, integer, plus, point
from limits import cap, sizes
from paired import Yentry, Z
def extensions(hi):
    assert 601<hi<=929
    def eq(r):
        if r:
            yield integer(r)
            yield integer(plus((-1,r)))
    for j in range(3,15):
        D=range(16-j)
        def M(a,d):
            return plus((comb(15,j),Yentry(3,j,d,0,0,a)))
        def P(a,b,d):
            if max(a,b)==j:
                return M(min(a,b),d)
            if a+b<j or min(a,b)<3:
                return {}
            return {(722,j,min(a,b),max(a,b),d):10**6}
        for d in D:
            yield from eq(plus(*[(1,P(a,b,d))for a in sizes(j)for b in sizes(j)],
                               (-10**6,{(713,j,d):1})))
            for a in range(3,j):
                for b in range(max(3,j-a),j):
                    upper=min(comb(a,j-b),cap(b,j))
                    yield integer(plus((1,P(a,b,d)),(-upper,M(a,d))))
                    r=a+b-j
                    if 0<r<a-1:
                        yield integer(plus((a-r,P(a,b,d)),(-r,P(a,b+1,d)),(-comb(a,r+1),M(a,d))))
        for a in range(3,j):
            for b in range(max(a,j-a),j):
                h=a+b-j
                n=15-j
                count=comb(15,a)*comb(a,h)*comb(15-a,b-h)
                yield from eq(plus(*[(1,P(a,b,d))for d in D],(-count,point(a,b,h,15))))
                yield from eq(plus(*[(n-d,P(a,b,d))for d in D],(-n*count,Z(j,1,a,b,h))))
                for k in range(1,n+1):
                    for x in ((a,) if a==b else (a,b)):
                        required=plus(*[(comb(15,x),Yentry(3,x,e,j-x-r,r,h))
                                       for e in range(k,16-x)for r in range(min(e-k,j-x)+1)])
                        yield integer(plus((1,required),*[(-1,P(a,b,d))for d in range(k,n+1)]))
