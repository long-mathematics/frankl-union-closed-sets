"""Rank model with an upper bound on compressed star size."""
from exp import *
from more import more
from cuts import atomcuts,sidecuts

def cap_model(n,m,e,branch,c,price,D,max_star=4):
    L=m-n-2
    r,A,groups,lin,rhs=spec(n,m,D,e,3,0,c,price)
    # Do not use the star theorem or any pair, isolation or avoidance test.
    assert max_star in (4,5) and (e+3)*(2**max_star-1)+n-max_star>D
    r.masks=None
    r.add([(k(a,a+1,a+1),-1) for a in A if a+1 in A]+[(W(a,a+1,a+1),-1) for a in A],'alledges',bb=-(e+2)*n)
    for a in A:
        h=n-a
        def count(j,c):
            return ([(W(a,a+j,a+j),c)] if a+j>=n-max_star else [])+([(k(a,a+j,a+j),c)] if a+j in A else [])
        for j in range(1,h-1):
            r.add(count(j,h-j)+count(j+1,-j)+[(F(a),-comb(h,j+1))],'gsh',a,j)
        if 3<=h<=6:
            for i,vec in enumerate(hull(h)):
                r.add([(v,u) for j,w in enumerate(vec,1) for v,u in count(j,w) if u],'gfi',a,i)
    atomcuts(n,m,r,A,False,extra=max_star-3)
    sidecuts(n,r,A,extra=max_star-3)
    return more(n,m,c,r,A,groups,lin,rhs,'',max_star)
