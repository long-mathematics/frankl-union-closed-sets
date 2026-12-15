"""Two final coordinates. All proof arithmetic is integral."""
from functools import lru_cache
from single import S,step,up,mul,roof,L,K,binary,el,logbot
from math import isqrt
G=561*S//100000
def per(x):return x*step
Q=per(594)
@lru_cache(None)
def ratio(t):
    return el(-roof(L+2*K,t)+mul(K,mul(t,t)))
@lru_cache(None)
def f(t):return binary(ratio(t))
def selection():
    assert mul(per(370),binary(630*S//370))>per(658)
    assert mul(per(406),binary(594*S//406))+10**8<per(678)
    assert 767*10<285*27
    assert Q-up(per(30)*S,f(per(285)))>per(514)
    assert Q-up(per(30)*S,f(per(150)))>per(549)
    for j in range(2850):
        h=min(per(678),per(767)-27*j*(S//100000))
        if h<per(30):continue
        for v in (per(30),h):
            assert mul(mul(per(381),v),Q-up(v*S,f((j+1)*(S//10000))))>G,j
    assert mul(mul(per(381),per(440)),mul(Q-per(440),f(per(410))))>G
    print('Checked low-entropy selection and diagonal threshold')
@lru_cache(None)
def error(t):
    g=f(per(t))
    l,h=0,154
    while l+1<h:
        m=(l+h)//2
        if mul(mul(per(381),per(m)),mul(Q-per(m),g))>G:h=m
        else:l=m
    assert mul(mul(per(381),per(h)),mul(Q-per(h),g))>G
    return per(h)
@lru_cache(None)
def loss(x,y):
    if x+y>410:return S
    return error(x+y)+up(per(30)*S,f(per(x)))+up(per(30)*S,f(per(y)))
@lru_cache(None)
def T(x,y,z):
    common=Q-loss(x,y)-loss(x,z)
    if common<=0:return 0
    t=per(x+y)
    # ratio for a base missing three points. Improved by the third weight.
    E=el(-roof(L+2*K,t)+mul(K,mul(t,t))+mul(2*K,mul(t,per(z-1))))
    return mul(mul(common,E),f(per(z)))
def run():
    selection()
    for k in range(13):
        C=5220+2700-(12-k)*767
        if C<0:continue
        W=min(1000,up(10*C,27))
        for _ in range(6):
            t=up(2*W,k)
            assert t<=410
            # entropy budget of the lightest two
            W=min(W,up((per(C)-mul(Q-error(t),f(per(t))))*10,27*step))
            if W<0:break
        if W<0:continue
        assert k>=3
        count=0;worst=S
        for a in range(W//k+1):
            for b in range(a,min(285,(W-a)//(k-1))+1):
                x,y=a+1,b+1
                zmax=min(285,up(W-a-b,k-2))
                # T is not assumed monotone in z. Bound the exponential with b.
                def low1():
                    t=per(x+y)
                    E=el(-roof(L+2*K,t)+mul(K,mul(t,t))+mul(2*K,mul(t,per(b))))
                    return mul(mul(max(0,Q-loss(x,y)-loss(x,zmax)),E),f(per(zmax)))
                v=low1()
                if v<=per(30):
                    v=sum(T(x,min(285,up(W-a-b*(r-2),k-r+1)),y)for r in range(3,k+1))
                assert v>per(30),(k,W,a,b,zmax,v)
                worst=min(v,worst);count+=1
        print('Low directions',k,'weight limit in thousandths',W,'boxes',count,'minimum',worst)
if __name__=='__main__':run()
