from exp import *
def prefix(n,m,c,a,b,i):
    L=m-n-2;t=m//2-n;N=L+c
    x=N-a-b+i
    y0=x*x;y1=(N-b)**2-y0;y2=(N-a)**2-y0
    z=[y0,y1,y2,N*N-y0-y1-y2]
    y=[x,a-i,b-i,i]
    gain=sum(w*logs(N*N,w)[0] for w in z if w)-((1618034*(N-t)*sum(w*logs(N,w)[1] for w in y if w)+999999)//1000000)-448*(2*t-a-b)*LOG//100
    return gain//LOG
@cache
def table(n,m,c,cut):
    t=m//2-n
    return [(a,b,i) for a in range(2,t+1) for b in range(a,t+1) for i in range(a+1) if a+b-2*i>=3 and prefix(n,m,c,a,b,i)<cut]
def pairbound(r,n,m,c,cut,A):
    v=table(n,m,c,cut)
    lo=min(x[2] for x in v);hi=max(x[2] for x in v)
    amin=min(x[0] for x in v)
    for a in A:
        r.add([(k(a,b,u),u-a-b) for b in A for u in range(max(a,b),min(a+b,n)+1)]+[(F(a),a*amin)],'amin',a)
    r.add([(k(a,b,u),comb(a+b-u,2)) for a in A for b in A for u in range(max(a,b),min(a+b,n)+1)]+[(F(a),-(lo+hi)*comb(a,2)) for a in A],'cor',bb=-lo*hi*comb(n,2))
