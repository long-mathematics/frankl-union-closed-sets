"""Split the representations of each union by both input ranks and its predecessor count."""
from sections import cell, comb, integer, plus, point
from limits import cap, sizes
from paired import counts
def split(hi):
    assert 601<hi<=929
    def eq(r):
        if r:
            yield integer(r)
            yield integer(plus((-1,r)))
    for j in range(7,15):
        def N(t):
            return {(310,j,d,t):comb(15,j) for d in range(16-j)}
        def M(a,t):
            if a in (0,j):
                return N(t)
            return {(321,j,a,a,t):comb(15,j)*comb(j,a)}
        def P(a,b,t):
            if max(a,b)==j:
                return M(min(a,b),t)
            if a+b<j or min(a,b)<3:
                return {}
            return {(721,j,min(a,b),max(a,b),t):10**6}
        T=range(j+1)
        for t in T:
            # All pairs, including the two orders of distinct input ranks.
            yield from eq(plus(*[(1,P(a,b,t))for a in sizes(j)for b in sizes(j)],
                               *[(-10**6,{(716,j,d,t):1})for d in range(16-j)]))
            yield from eq(plus((1,P(j-1,j-1,t)),(-t*(t-1),N(t))))
            for a in range(3,j):
                # Fix an input X of rank a. The partners between C-X and C form a UC family.
                for b in range(max(3,j-a),j):
                    upper=min(comb(a,j-b),cap(b,j))
                    if b==j-1:
                        upper=min(upper,t)
                        lower=max(0,t+a-j)
                        if lower:
                            yield integer(plus((lower,M(a,t)),(-1,P(a,b,t))))
                    yield integer(plus((1,P(a,b,t)),(-upper,M(a,t))))
                    r=a+b-j
                    if 0<r<a-1:
                        yield integer(plus((a-r,P(a,b,t)),(-r,P(a,b+1,t)),(-comb(a,r+1),M(a,t))))
        for a in range(3,j):
            for b in range(max(a,j-a),j):
                h=a+b-j
                mul=comb(15,a)*comb(a,h)*comb(15-a,b-h)
                yield from eq(plus(*[(1,P(a,b,t))for t in T],(-mul,point(a,b,h,15))))
                # Count predecessors seen in the inputs, keeping their sizes.
                K=counts(a-1,b,h,False) if a>=4 else {}
                L=counts(b-1,a,h,False) if b>=4 else {}
                R=cell(hi,0,a-1,0,b-1,h-1) if h and a>=4 and b>=4 else {}
                yield integer(plus((1,K),(1,L),(1,R),*[(-t,P(a,b,t))for t in T]))
