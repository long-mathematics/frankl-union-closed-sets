from newscalar import lines
import edge,charge,scalar
from bounds import *
from functools import lru_cache
@lru_cache(None)
def high(q,k,end,th):
    Q=(1000-q)*step
    d=1000*S//(end*k)
    assert d<Q
    # piecewise tangent envelope through b=.12, quadratic thereafter
    best=scalar.gain((1000-q)*scalar.S//1000,1000*scalar.S//(end*k),120*scalar.S//1000)*S//scalar.S
    for i in range(th,120):
        x,y=i*step,(i+1)*step
        # affine factor decreasing, product concave per line
        v=max(min(z*(381*d+c*(Q-d)-l*z)//(1000*S)for z in (x,y)) for c,l in lines)
        best=min(best,v)
    return best

@lru_cache(None)
def fs(t):
    return [edge.f(min(t,up(j*1000,j+4))*step) for j in range(1,6)]
def low(q,t,th,need,r):
    Q=(1000-q)*step;F=fs(t)
    assert all(a >= b > 0 for a,b in zip(F,F[1:]))
    a=th*step
    # For fixed H, max sum b_j H_j/F_j attained by loading last positions first.
    # On [(n-1)a,n a] each sum is convex so endpoint checks suffice.
    vals=[]
    for i in range(0,r*th+1):
        y=i*step
        b=[max(0,min(a,y-(r-1-j)*a))for j in range(r)]
        loss=sum(up(z*sum(b[:j+1]),F[j]) for j,z in enumerate(b))
        sq=sum(roof(z,z)for z in b)
        vals.append((y,loss,sq))
    D=1000
    for x1,x2 in zip(vals,vals[1:]):
        def cost(c,k):
            return [((381*mul(Q,y)-(381-c)*l-k*s)//1000,y) for y,l,s in (x1,x2)]
        pairs=[cost(c,k) for c,k in [(0,0)]+lines]
        if any(all(u>=need for u,y in pp)for pp in pairs):continue
        D=min(D,max(min(u*1000//y if y else 1000 for u,y in pp)for pp in pairs))
    return D
@lru_cache(None)
def mid(q,k,end,th):
    # Last high bit up to .35 pays directly
    Q=(1000-q)*step;d=1000*S//(end*k)
    best=S
    for i in range(th,350):
        x,y=i*step,(i+1)*step
        d1=max(d,Q-up(y*S,fs(556)[0]))
        v=max(min(z*(381*d1+c*(Q-d1)-l*z)//(1000*S)for z in (x,y)) for c,l in lines)
        g=max(0,106*(Q-d)//100-y)
        v=max(v,381*d*x//(1000*S)+x*g*g//(20*S*(Q-d)))
        best=min(best,v)
    return best

def last(box,arr,start,end,terms):
    p,q,h,k,w,y=box
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    best=100*S
    for i in range(0,1000,5):
        a=i*step;b=a+5*step
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        y0=el(P)
        fl=tilted(b)[0];fu=tilted(a)[1]
        upper=up((2*fu+roof(fu,fu))*S*S,start*(h*step)**2)
        pay=max(mul(S-eu(-j*100*step),y0)-roof(j*100*step,upper) for j in range(51))
        best=min(best,pay+113*fl//k)
    return best
def test(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    z=up(S**3,start*(h*step)**2)
    A=el(arr[0]+sum(arr[8:]))
    credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
    need-=credit//end
    if need<=0:return 4
    if q>500 or k*end<2000:return False
    H=high(q,k,end,40)
    th=next((a for a in range(15,41) if high(q,k,end,a)>=H),40)
    if H*5<need:
        if 4*H+mid(q,k,end,th)<need or 5*H+last(box,arr,start,end,terms)//end<need:return -3
    tests=[]
    for r in range(1,6):
        x=need-(5-r)*H
        if x<=0:continue
        D=low(q,556,th,x,r)
        if 9*D*step<=roof(phi0+1,(1000-p)*step):return -1
        tests.append((D,200,r))
    for mesh in [10,5,2]:
        ret=charge.table(box,arr,terms,N,f,pad,c2,tests,mesh)
        short=max((need-(5-r)*H)*end-r*v[0] for v,(D,_,r)in zip(ret,tests))
        if short<=0:return 11
        if short>S//2:break
    return -2
