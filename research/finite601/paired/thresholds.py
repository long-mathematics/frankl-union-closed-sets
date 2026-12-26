"""Count common edges separately at each intersection size and threshold."""
from overlap import tails, Yentry, cell, comb, integer, intersects, plus
def tails_by_size(hi):
    assert 601<hi<=929
    for a in range(3,15):
        for b in range(a,15):
            for h in intersects(a,b,15):
                if a==b==h:
                    continue
                def tail(a,b,side,other,k):
                    # Among the possible common directions, how many are active at A?
                    if side:
                        return plus(*[(1,c) for t,c in tails(b,a,h) if t>=k])
                    return plus(*[(comb(15,a),Yentry(3,a,d,b-h-s,s,h))
                        for d in range(k,16-a) for s in range(d+1)
                        if (s if other else d-s)>=k])
                for u,v in ((0,0),(0,1),(1,0),(1,1)):
                    if min(a-u,b-v)<3 or (a==b and u>v):
                        continue
                    size=(15-a-b+h,b-h,a-h,h)[2*u+v]
                    if size<2:
                        continue
                    r=cell(hi,0,a-u,0,b-v,h-u*v)
                    terms=[]
                    for k in range(1,size+1):
                        w={(720,a,b,h,u,v,k):10**6}
                        yield integer(plus((1,w),(-1,tail(a,b,u,v,k))))
                        yield integer(plus((1,w),(-1,tail(b,a,v,u,k))))
                        terms.append((-1,w))
                    yield integer(plus((1,r),*terms))
