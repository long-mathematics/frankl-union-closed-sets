from cuts import atomcuts,sidecuts
from two import pairbound
from marks import marks,mixed
from more import more
from exp import *
def problem(n,m,T,branch,c,price,cut):
    if branch=="cap":
        from cap import cap_model
        return cap_model(n,m,T,branch,c,price,cut)
    e=2
    D=m//2
    t=D-n; L=m-n-2
    r,A,groups,lin,rhs=spec(n,m,D,e,3,0,c,price)
    r.add([(S(j),1) for j in A if j<n-3],'stars')
    r.add([(k(a,a+1,a+1),-1) for a in A if a+1 in A]+[(W(a,a+1,a+1),-1) for a in A],'alledges',bb=-4*n)
    for a in A:
        h=n-a
        def count(j,c):
            return ([(W(a,a+j,a+j),c)] if a+j>=n-4 else [])+([(k(a,a+j,a+j),c)] if a+j in A else [])
        for j in range(1,h-1):
            r.add(count(j,h-j)+count(j+1,-j)+[(F(a),-comb(h,j+1))],'gsh',a,j)
        if 3<=h<=6:
            for i,vec in enumerate(hull(h)):
                r.add([(v,u) for j,w in enumerate(vec,1) for v,u in count(j,w) if u],'gfi',a,i)
    anti=branch in ('anti','weak','strong')
    if anti:r.add([(S(j),1) for j in A],'anti')
    r.masks=marks(n,m,(T if 3<=T<=6 else min(2,max(0,T))),r,A,branch=='cmp')
    if branch=='weak':pairbound(r,n,m,c,cut,A)
    atomcuts(n,m,r,A,anti)
    sidecuts(n,r,A)
    if branch in ('cmp','strong'):
        if branch=='cmp':
            from two import prefix
            gain=min(prefix(n,m,c,a,b,a) for a in range(2,t-3) for b in range(a+4,t+1))
        else:gain=cut
        gain+=general_correction(n,L,t,2,2,price)-general_correction(n,L,t,2,0,price)
        rhs-=100*gain
    if m>=157:
        p=2 if branch in ('cmp','strong') else 0
        rhs-=100*(general_correction(n,L,t,2,p,price,bonus=c,distance=4 if T==0 else 3)-general_correction(n,L,t,2,p,price))
    if m==159 and n>=17:
        from bundle import boost,SHAPES
        assert len(SHAPES)<=20
        boost(r,n,L,SHAPES)
    if (m==157 and n in (18,19)) or (m==159 and n>=17):
        from eight import enhanced
        enhanced(r)
    return more(n,m,c,r,A,groups,lin,rhs,str(T) if T>=0 else '')
