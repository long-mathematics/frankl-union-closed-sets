from labelled import four,key,sig,H,X
from limits import plus
def tri_rows(tags):
    for s,i,j,b in tags:
        assert all(type(t)is int for t in (s,i,j,b))and 0<=i<j<len(four)and 0<=b<32768 and 5<=b.bit_count()<=14
        a,c=four[i],four[j]
        q={key(a,c):1}
        u={key(a,b):1}
        v={key(c,b):1}
        x=X(sig(a)); y=X(sig(c));z=X(sig(b))
        if s==0:yield plus((1,u),(1,v),(-1,z),(-1,q))
        elif s==1:yield plus((1,q),(1,v),(-1,y),(-1,u))
        elif s==2:yield plus((1,q),(1,u),(-1,x),(-1,v))
        elif s==3:yield plus((1,x),(1,y),(1,z),(-1,q),(-1,u),(-1,v),(-1,H))
        else:raise ValueError
