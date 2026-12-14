"""Simultaneous lower bounds for all final directions using the five-edge order."""
from edge import S,step,mul,roof,el,up,SV,HB,chord,L,K,phi0,lru_cache
def table(box,arr,terms,N,f,pad,c2,tests,mesh=5):
    # endpoints on thousandth scale, closed cells
    assert 1000%mesh==0 and N%1000==0
    k=box[3]
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    @lru_cache(None)
    def lower(l,h):
        a=l*step;b=h*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        X=el(-roof(L,b)-roof(K,roof(b,b)))
        return el(P),X*S//(k*step)
    def pieces(a,b,c,d):
        Y,X=lower(a,b);Z,W=lower(c,d)
        return chord(Y,Z,SV),chord(X,W,HB)
    lam=roof(phi0+1,(1000-box[0])*step)
    @lru_cache(None)
    def coeff(d):return (9*mul(381*step,d*step)-lam)//10
    assert all(coeff(d)>0 and ways in (2,3) for d,lim,ways in tests)
    V=max(f);den=N//1000
    @lru_cache(None)
    def slack(a,b):return V-max(f[a*den:b*den+1])
    ret=[(10**6*S,0,0)]*len(tests)
    for l in range(0,max(t[1]for t in tests),mesh):
        h=l+mesh
        topY,topX=pieces(1000-h,1000-l,1000,1000)
        credit=c2-pad-max(f[j]-r*(N-j)//N for j in range((1000-h)*den,(1000-l)*den+1))
        rows=[]
        for a in range(0,1000-l,mesh):
            b=a+mesh
            Y,X=pieces(a,b,a+l,min(1000,b+h))
            rows.append((Y,X,slack(a,b),a*step//2,b*step//2))
        for i,(d,lim,ways) in enumerate(tests):
            if l>=lim:continue
            co=coeff(d)
            top=(topY if ways==2 else 96*topY//100)+mul(co,topX)+credit
            zero=pos=neg=10**6*S
            for Y,X,D,a2,b2 in rows:
                cost=(Y if ways==2 else 96*Y//100)+mul(co,X)+D//ways
                zero=min(zero,cost);pos=min(pos,cost+a2);neg=min(neg,cost-b2)
            five=zero+pos+2*neg+(1000-h)*step//2
            ret[i]=min(ret[i],(top+min(5*zero,max(4*zero,five)),l,top+4*zero))
    return ret

if __name__=="__main__":
    import time,check,edge
    from bounds import S,step,mul,roof,phi0
    import json,sys
    import parallel
    valid=json.load(open('sizes.json'))
    leaves=list(parallel.walk([0,500,70,1000,0,500],valid))
    T=[(440,285,2),(510,285,2),(530,143,2),(575,143,2),(420,125,3),(525,125,3),(541,125,3)]
    for i,(b,(idx,vec),s) in [(i,x)for i,x in enumerate(leaves) if x and x[0][0]==776 and x[2]==2 and x[0][2] in (494,495)][:3]:
     box=[(v+(k%2))//s for k,v in enumerate(b)]
     arr=[v*(S//10**8)for v in vec]
     N=4000
     c0,c2,tail,grid,pad=check.envelope(arr,N)
     lam=roof(phi0+1,(1000-box[0])*step)
     for run in range(2):
      t=time.perf_counter()
      now=table(box,arr,check.terms,N,grid,pad,c2,T,5)
      dt=time.perf_counter()-t
      t=time.perf_counter()
      old=[]
      for d,lim,ways in T:
       co=(9*mul(381*step,d*step)-lam)//10
       lo,hi=0,70
       while hi>lo+1:
        j=(lo+hi)//2
        ok=edge.charge(box,arr,check.terms,N,grid,pad,c2,j*469*S//10000,co,d,lim,ways)
        if ok:lo=j
        else:hi=j
       old.append(lo)
      d2=time.perf_counter()-t
      print(i,idx,b,'old',old,'new',[v*10000//(469*S)for v,l,z in now],round(d2,4),round(dt,4),flush=True)
