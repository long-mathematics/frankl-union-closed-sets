"""Compare the number of common directions to the two endpoint histograms."""
from sections import cell, comb, integer, intersects, plus, point
from limits import cap
from probe import Yentry
from paired import cell_scale

def shared(hi):
    ranks=range(3,15)
    def R(a,b):
        if min(a,b)<3:return {}
        return plus(*[(1,cell(hi,0,a,0,b,h)) for h in intersects(a,b,14)])
    def eqn(z):
        if z:
            yield integer(z)
            yield integer(plus((-1,z)))
    def tmax(a):return min(cap(a-1,a),a) if a>=4 else 0
    def J(a,b,d,t):return {(718,a,b,d,t):cell_scale(hi)}
    def M(a,b):
        return [(d,t,J(a,b,d,t)) for d in range(16-a) for t in range(tmax(a)+1)]
    for a in ranks:
        for b in ranks:
            for d in range(16-a):
                # Sum against the known histogram for d on a member of rank a.
                terms=[(comb(15,a),Yentry(3,a,d,b-h-r,r,h)) for h in intersects(a,b,15) for r in range(d+1)]
                yield from eqn(plus(*terms,*[(-1,J(a,b,d,t))for t in range(tmax(a)+1)]))
            for t in range(tmax(a)+1):
                H={(310,a,d,t):1 for d in range(16-a)}
                L=plus(*[(comb(15,a)*comb(a,h)*comb(15-a,b-h),H if a==h==b else {(321,a,b,h,t):1})for h in intersects(a,b,15)]) if a>=4 else plus(*[(comb(15,a)*comb(a,h)*comb(15-a,b-h),point(a,b,h,15))for h in intersects(a,b,15)])
                yield from eqn(plus((1,L),*[(-1,J(a,b,d,t))for d in range(16-a)]))
        for d in range(16-a):
            for t in range(tmax(a)+1):
                H={(310,a,d,t):comb(15,a)}
                mass=plus(*[(1,J(a,b,d,t)) for b in ranks],(2,H))
                if a>=7:
                    yield from eqn(plus((1,mass),(-cell_scale(hi),{(715,a,d,t):1})))
                else:
                    yield plus((601,H),(-1,mass))
                    yield plus((-hi,H),(1,mass))
        for b in range(a,15):
            # Paired directions at both rows. Any of three endpoint selections on each side.
            for X in [(0,1),(0,),(1,)]:
                for Y in [(0,1),(0,),(1,)]:
                    if len(X)+len(Y)<3:continue
                    both=plus(*[(1,R(a-i,b-j))for i in X for j in Y])
                    if not both:continue
                    def tail(a,b,I,k):return plus(*[(1,u)for d,t,u in M(a,b) if sum((d,t)[i] for i in I)>=k])
                    tag=(len(X)*10+X[0],len(Y)*10+Y[0])
                    coeff=[]
                    for k in range(1,16):
                        p=tail(a,b,X,k)
                        q=tail(b,a,Y,k)
                        if not p or not q:break
                        w={(719,a,b,*tag,k):cell_scale(hi)}
                        yield integer(plus((1,w),(-1,p)))
                        yield integer(plus((1,w),(-1,q)))
                        coeff.append((-1,w))
                    yield integer(plus((1,both),*coeff))
