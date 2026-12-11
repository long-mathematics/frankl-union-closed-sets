from exp import *
def V(i,j):return ('order',i,j)
def partitions(n,T):
    return [(i,j) for i in range(n//2+1) for j in range((n-2*i)//3+1) if n-2*i-3*j>=3*T and i+2*j<=n-3]
def marks(n,m,T,r,A,comparable=False):
    L=m-n-2;t=m//2-n
    P=partitions(n,T)
    if comparable:P=P[1:]
    masks=[]
    for i,j in P:
        blocks=[1]*(n-2*i-3*j)+[2]*i+[3]*j
        x=(1<<n)-1;a=0
        marks=[x]
        for b in blocks:
            marks.append(x^(((1<<b)-1)<<a))
            for z in range(1,b):marks.append(x^(1<<(a+z)))
            a+=b
        masks.append((V(i,j),marks))
    r.eq([(v,1) for v,_ in masks],'choose',bb=1)
    for h in range(1,4):
        r.eq([(S(n-h),-1)]+[(v,sum(z.bit_count()==n-h for z in ms)) for v,ms in masks],'mc',h)
        if h>=2:
            b=n-h
            r.add([(W(a,b,u),1) for a in A for u in range(b+1,n+1) if max(a,b)<=u<=a+b]+[(S(b),-t)],'cmax',b)
            r.add([(W(a,b,u),u-b-1) for a in A for u in range(b+1,n+1) if max(a,b)<=u<=a+b]+[(S(b),-(h-1)*(t-(5*2**(h-2)-1)))],'lmax',b)
    for a in A:
        r.add([(W(a,b,u),u-b-1) for b in (n-3,n-2) for u in range(b+2,n+1) if max(a,b)<=u<=a+b]+[(F(a),3-a)],'three',a)
        r.add([(W(a,b,u),1) for b in (n-3,n-2) for u in range(b+1,n+1) if max(a,b)<=u<=a+b]+[(F(a),-a)],'ccount',a)
        if a>=n-3:
            for b in (n-3,n-2):
                r.add([(W(a,b,b),1)]+[(F(a),-((n-a)//(n-b)))],'outs',a,b) if b>=a else None
    return masks

def mixed(n,A,ell,masks):
    if masks is None:return gramdata(n,A,ell)
    B,G=gramdata(n,A,ell)
    C=[b for b in range(n-3,n+1) if b<=n-ell]
    for a,row in zip(B,G):
        row.extend([[(W(a,b,u),gram(n,a,b,u,ell)) for u in range(max(a,b),min(n,a+b)+1)] for b in C])
    for j,b in enumerate(C):
        row=[z[len(B)+j] for z in G[:len(B)]]
        for c in C:
            row.append([(v,sum(gram(n,b,c,(x|y).bit_count(),ell) for x in ms if x.bit_count()==b for y in ms if y.bit_count()==c)) for v,ms in masks])
        G.append(row)
    return B+C,G
