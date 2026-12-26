"""Count the common paired points from mixed or double upper endpoints."""
from limits import cap
from sections import cell, intersects, comb, integer, plus
from probe import Yentry

def tails(a,b,h):
    # A with B, overlap h. Distribution of T_B.
    m=comb(15,a)*comb(a,h)*comb(15-a,b-h)
    for t in range(min(b,cap(b-1,b))+1):
        yield t,{(321,b,a,h,t):m} if a!=b or h!=a else {(310,b,d,t):m for d in range(16-b)}
def overlap(hi):
    for a in range(3,15):
        for b in range(4,15):
            for h in intersects(a,b-1,14):
                R=cell(hi,0,a,0,b-1,h)
                X={}
                for d in range(1,16-a):
                    for t in range(1,d+1):
                        u=Yentry(3,a,d,b-h-t,t,h)
                        if u:X[d,t]=u
                for k in range(1,min(b-h,15-a)):
                    yield integer(plus((1,R),*[(-comb(15,a)*min(t,k),u)for (d,t),u in X.items()],*[(-max(0,min(b-h,t)-k),u)for t,u in tails(a,b,h)]))
    for a in range(4,15):
        for b in range(a,15):
            for h in intersects(a,b,15):
                if h<=1:continue
                R=cell(hi,0,a-1,0,b-1,h-1)
                for k in range(1,h):
                    yield integer(plus((1,R),*[(-min(t,k),u)for t,u in tails(a,b,h)],*[(-max(0,min(h,t)-k),u)for t,u in tails(b,a,h)]))
                    yield integer(plus((1,R),*[(-min(t,k),u)for t,u in tails(b,a,h)],*[(-max(0,min(h,t)-k),u)for t,u in tails(a,b,h)]))
