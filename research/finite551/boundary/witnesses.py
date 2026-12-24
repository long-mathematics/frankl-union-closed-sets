"""Integer lower bounds on cube boundaries and last-bit payments."""
from functools import lru_cache
from bounds import S,step,up,roof,mul,el,eu,L,K,tilted
import edge,strong

def boundary():
    # Split along a bit. At most min(a,b) cross edges are present.
    edges=[0,0]
    for k in range(1,7):
        n=len(edges)-1
        edges=[max(edges[i]+edges[t-i]+min(i,t-i)
                   for i in range(max(0,t-n),min(n,t)+1))
               for t in range(2*n+1)]
        if k<5:continue
        B=[k*r-2*e for r,e in enumerate(edges)]
        assert B[0]==B[-1]==0
        assert all(B[(a+b)%(2*n)]<=B[a]+B[b] for a in range(2*n) for b in range(2*n))
        for m in (597,599):
            if k==6:
                v=B[(m-1)%64]
                assert v>36
                print('Six bits',m,'boundary beyond empty',v)
            else:
                gaps=[B[(m-r-1)%32]-5*(r-4) for r in (5,6,7)]
                assert min(gaps)>0
                print('Five bits',m,'boundary margins',*gaps)

@lru_cache(None)
def middle(q,k,project):
    # A last bit of weight at most .500, or two bits of total weight at most .667.
    Q=(1000-q)*step
    d=1000*S//(599*k)
    best=S
    for i in range(18,350):
        x,y=i*step,(i+1)*step
        F=edge.f((667 if project else 500)*step)
        d1=max(d,Q-up(y*S,F)-(13*step if project else 0))
        v=max(min(z*(381*d1+c*(Q-d1)-l*z)//(1000*S)for z in (x,y))for c,l in strong.lines)
        g=max(0,106*(Q-d)//100-y)
        v=max(v,381*d*x//(1000*S)+x*g*g//(20*S*(Q-d)))
        best=min(best,v)
    return best

def witness(box,arr,terms,index):
    # Index zero denotes the projected witness with one or two lifts.
    p,q,h,k,w,y=box
    assert 5*1000*1000<597*h*(1000-q)
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    best=100*S
    for i in range(0,1000,5):
        a=i*step;b=a+5*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        y0=el(P)
        fl=tilted(b)[0];fu=tilted(a)[1]
        if index:
            assert K%2==0
            product=eu(-mul(L,a)-mul(K//2,mul(a,a)))
            pairs=2*index*fu+roof(fu,fu)+(index-1)*(index-2)*product
        else:
            pairs=4*fu+4*roof(fu,fu)
        upper=up(pairs*S*S,597*(h*step)**2)
        pay=max(mul(S-eu(-j*100*step),y0)-roof(j*100*step,upper) for j in range(51))
        best=min(best,pay+113*fl//k)
    return best
