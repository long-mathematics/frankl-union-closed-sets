"""Simultaneous lower bounds for all final directions with up to seven directions."""
from edge import S,step,mul,roof,el,up,HB,chord,L,K,phi0,lru_cache
from edge import nth
def drop(x):
    a=nth(x**10//S,9)+1
    return (S+x-nth((S+a)**9*S,10)-1)
SV=[drop(i*step)for i in range(1001)]
@lru_cache(None)
def discount(r):
    return sum(933**j*1000**(r-1-j)for j in range(r))*S//(r*1000**(r-1))
def table(box,arr,terms,N,f,pad,c2,tests,mesh=5,bins=False,reduce=False):
    # endpoints on thousandth scale, closed cells
    assert 1000%mesh==0 and N%1000==0
    assert all(0<=a<b<=1000 and a%mesh==b%mesh==0 for _,(a,b),_ in tests)
    k=box[3]
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    @lru_cache(None)
    def lower(l,h):
        a=l*step;b=h*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        X=el(-roof(L,b)-roof(K,roof(b,b)))
        return (77*el(P)//100 if reduce else el(P)),X*S//(k*step)
    def pieces(a,b,c,d):
        Y,X=lower(a,b);Z,W=lower(c,d)
        return chord(Y,Z,SV),chord(X,W,HB)
    lam=roof(phi0+1,(1000-box[0])*step)
    @lru_cache(None)
    def coeff(d):return (9*d*step-lam)//10
    assert all(coeff(d)>0 and 1<=ways<=7 for d,lim,ways in tests)
    V=max(f);den=N//1000
    @lru_cache(None)
    def slack(a,b):return V-max(f[a*den:b*den+1])
    ret=[(10**6*S,0,10**6*S)]*len(tests)
    record=[[] for _ in tests]
    for l in range(0,1000,mesh):
        h=l+mesh
        topY,topX=pieces(1000-h,1000-l,1000,1000)
        credit=c2-pad-max(f[j]-r*(N-j)//N for j in range((1000-h)*den,(1000-l)*den+1))
        rows=[]
        for a in range(0,1000-l,mesh):
            b=a+mesh
            Y,X=pieces(a,b,a+l,min(1000,b+h))
            rows.append((Y,X,slack(a,b),a*step//2,b*step//2))
        for i,(d,lim,ways) in enumerate(tests):
            if not lim[0]<=l<lim[1]:continue
            co=coeff(d)
            top=mul(discount(ways),topY)+mul(co,topX)+credit
            zero=pos=neg=10**6*S
            for Y,X,D,a2,b2 in rows:
                cost=mul(discount(ways),Y)+mul(co,X)+D//ways
                zero=min(zero,cost);pos=min(pos,cost+a2*3//4);neg=min(neg,cost-up(b2*3,2))
            ordered=2*pos+2*neg+(1000-h)*step*3//4
            val=top+min(6*zero,max(4*zero,ordered))
            if bins:record[i].append(val)
            ret[i]=(*min(ret[i][:2],(val,l)),min(ret[i][2],top+10*zero))
    return (ret,record) if bins else ret
assert 2*933**10 < 1000**10
