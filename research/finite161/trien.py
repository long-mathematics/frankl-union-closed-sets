from two import *
from itertools import combinations_with_replacement,product
@cache
def possible(n,P,H,m=159,c=3,dmin=None):
    L=m-2-n; N=L+c; k=m//2-n
    g=defaultdict(list)
    for a,b,i in table(n,m,c,P):g[a,b].append(i)
    lo=min(a for a,b in g)
    if dmin is None:dmin=2*((22*(n-3)+52)//23)+1
    # input entropy charges rounded DOWN jointly with negation, scale LOG
    xi=[0]+[-((1618034*w*(N-k)*logs(N,w)[1]+999999)//1000000) for w in range(1,N+1)]
    yi=[0]+[w*logs(N*N,w)[0] for w in range(1,N*N+1)]
    rows=set()
    num=0
    for a,b,d in combinations_with_replacement(range(lo,k+1),3):
        deg=a+b+d
        for u,v,w in product(g[a,b],g[a,d],g[b,d]):
            # intersections ab, ad, bd
            # input x000=N-deg+u+v+w-t, x100=a-u-v+t...
            z=N-deg+u+v+w
            l=max(0,u+v-a,u+w-b,v+w-d,(z-c+1-(n-2)+1)//2)
            h=min(u,v,w,z-c-dmin)
            if l>h:continue
            aa=N-a-b+u;bb=N-a-d+v;dd=N-b-d+w
            for t in range(l,h+1):
                j=z-t
                x=[j,a-u-v+t,b-u-w+t,d-v-w+t,u-t,v-t,w-t,t]
                y0=j*j
                y1=dd**2-y0;y2=bb**2-y0;y3=aa**2-y0
                yy=[y0,y1,y2,y3,(N-d)**2-y0-y1-y2,(N-b)**2-y0-y1-y3,(N-a)**2-y0-y2-y3]
                yy.append(N*N-sum(yy))
                num+=1
                if sum(yi[i] for i in yy)+sum(xi[i] for i in x)-(3*k-deg)*448*LOG//100 < H*LOG:
                    rows.add((j-c,t,deg))
    print("Triple table",n,P,H,"examined",num,"retained summaries",len(rows),flush=True)
    return rows
