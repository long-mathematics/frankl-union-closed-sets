"""Integer comparison for dense fibres and for last-bit payments."""
END=589
from functools import lru_cache
from bounds import S,step,up,roof,mul,el,eu,L,K,tilted
import edge,strong

def excluded(sizes,n,d):
    # Fibres are sorted by size. Use a strict gap below the chosen suffix.
    for i,h in enumerate(sizes):
        if 2*h-n <= (sizes[i-1] if i else 0):continue
        if sum(sizes[i:i+(len(sizes)-i)//2+1])>d:
            assert 1<=len(sizes)-i<=35
            return True
    return False

def count(B,total,d,cap):
    n=len(B)-1
    def visit(left,lo,slack,partial):
        answer=0
        if left%n==0:
            assert excluded(partial+[n]*(left//n),n,d), (total,d,partial,left)
            answer+=1
        for i in range(lo,min(left+1,n)):
            if B[i]<=slack:
                answer+=visit(left-i,i,slack-B[i],partial+[i])
        return answer
    return visit(total,1,cap,[])

def boundary():
    edges=[0,0]
    for k in range(1,7):
        n=len(edges)-1
        edges=[max(edges[i]+edges[t-i]+min(i,t-i)
                   for i in range(max(0,t-n),min(n,t)+1))
               for t in range(2*n+1)]
        if k<5:continue
        B=[k*r-2*e for r,e in enumerate(edges)]
        assert B[0]==B[-1]==0 and min(B[1:-1])>0
        for m in range(587,600,2):
            d=(m-1)//2
            if k==6:
                print('Six bits',m,'profiles',count(B,m-1,d,60))
            else:
                print('Five bits',m,'profiles',*(count(B,m-1-r,d-2,5*(r-4)+10*(r<=7)) for r in range(5,11)))

@lru_cache(None)
def middle(q,k,project):
    # A last bit of weight at most .400, or two bits of total weight at most .667.
    Q=(1000-q)*step
    d=1000*S//(END*k)
    best=S
    for i in range(18,320):
        x,y=i*step,(i+1)*step
        F=edge.f((667 if project else 400)*step)
        d1=max(d,Q-up(y*S,F)-(13*step if project else 0))
        v=max(min(z*(381*d1+c*(Q-d1)-l*z)//(1000*S)for z in (x,y))for c,l in strong.lines)
        g=max(0,106*(Q-d)//100-y)
        v=max(v,381*d*x//(1000*S)+x*g*g//(20*S*(Q-d)))
        best=min(best,v)
    return best

def witness(box,arr,terms,index):
    assert 1<=index<=6
    p,q,h,k,w,y=box
    assert 7*1000*1000<587*h*(1000-q)
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    best=100*S
    for i in range(0,1000,5):
        a=i*step;b=a+5*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        y0=el(P)
        fl=tilted(b)[0];fu=tilted(a)[1]
        assert K%2==0
        product=eu(-mul(L,a)-mul(K//2,mul(a,a)))
        pairs=2*index*fu+roof(fu,fu)+(index-1)*(index-2)*product
        upper=up(pairs*S*S,587*(h*step)**2)
        pay=max(mul(S-eu(-j*100*step),y0)-roof(j*100*step,upper) for j in range(51))
        best=min(best,pay+103*fl//k)
    return best

def projected(box,arr,terms,index):
    assert 1<=index<=2
    p,q,h,k,w,y=box
    assert 7*1000*1000<587*h*(1000-q)
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    best=100*S
    for i in range(0,1000,5):
        a=i*step;b=a+5*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        y0=el(P)
        fl=tilted(b)[0];fu=tilted(a)[1]
        pairs=4*(2*index-1)*fu+4*roof(fu,fu)
        upper=up(pairs*S*S,587*(h*step)**2)
        pay=max(mul(S-eu(-j*100*step),y0)-roof(j*100*step,upper) for j in range(51))
        best=min(best,pay+103*fl//k)
    return best
