"""Count the proper supersets forced by an edge in a stable star."""
from limits import cap, comb, plus
from hostcuts import integer
from local import local

def star_rows():
    one={():1}
    c=plus((15,one),(-15,{(14,):1}))
    ranks=range(3,15)
    def tmax(a):
        return min(cap(a-1,a),a) if a>=4 else 0
    def tagged(tag,a,d,t):
        if tag==312 and not d:return {}
        return {(tag,a,d,t):3*comb(15,a)}
    def count(tag,a,d,pos=0):
        return plus(*[(1,tagged(tag,a,d,t))for t in range(pos,tmax(a)+1)])
    def above(a):
        # At most this many members of the lower section fit in the base.
        inside=1+sum(cap(b,a) for b in range(3,a+1))
        return max(0,(301-inside+2**a-1)//2**a)
    c2={local((15,12),0,0,0):15}
    c1={local((15,13),0,0,0):15}
    # Total doubled deficit, including the bottom and the top.
    twoD=plus((-15,one),(1,{(a,):(15-2*a)*comb(15,a)for a in ranks}))
    RX=plus(*[(1,count(312,a,d))for a in ranks for d in range(1,16-a)])
    RY=plus(*[(1,count(315,a,d))for a in ranks for d in range(1,16-a)])
    # RY includes one chosen leaf per center. The second leaf adds at least ten.
    yield integer(plus((2,RY),(20,c2),(-1,twoD)))
    yield integer(plus((1,RX),(5,c2),(-1,RY)))
    yield integer(plus((10,c1),(40,c2),(-1,twoD)))
    yield integer(plus((1,c2),(-1,count(312,12,1))))
    yield integer(plus((1,c2),(-1,count(315,13,2,1))))
    for sign in (-1,1):
        yield integer(plus((sign,c1),(-sign,count(312,13,1))))
    for tag in (312,315):
        A={(a,d):count(tag,a,d)for a in ranks for d in range(1,16-a)}
        total=plus(*[(1,v)for v in A.values()])
        # A base B forces a large number of STRICT supersets in the same direction.
        depth={(a,d):max(2**(d-1)-1,above(a-int(tag==315))) for a,d in A}
        bad=plus(*[(1,v)for key,v in A.items()if depth[key]>=5])
        yield integer(plus((5,c),(1,bad),(-1,total)))
        # For low ranks the additional cost of having even one base is spread over a rank cap.
        for top in range(3,7+int(tag==315)):
            h=above(top-int(tag==315))
            for start in range(3,top+1):
                bound=sum(cap(a,13 if tag==312 else 14) for a in range(start,top+1))
                chosen=plus(*[(1,v)for (a,d),v in A.items()if start<=a<=top])
                yield integer(plus((5*bound,c),(bound+h-5,chosen),(-bound,total)))

    for a in range(3,14):
        for k in range(1,15-a):
            required=plus(*[(1,count(312,a,d))for d in range(k,16-a)])
            available=plus(*[(1,count(315,a+1,d,1))for d in range(k,15-a)])
            yield integer(plus((1,required),(-1,available)))
        b=a+1
        for k in range(1,16-b):
            req=[]
            for d in range(1,k+1):
                for t in range(1,tmax(b)+1):
                    req.extend([((t-b)*comb(15,b),{(310,b,d,t):1}),(2,tagged(313,b,d,t)),
                                (-1,tagged(314,b,d,t)),(-1,tagged(315,b,d,t))])
            avail=plus(*[(1,count(312,a,d))for d in range(1,k+1)])
            yield integer(plus(*req,(-1,avail)))
