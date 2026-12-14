"""Last coordinate contribution. Positive quantities are rounded down."""
from functools import lru_cache
from bounds import S,step,mul,roof,L,K,phi0,el,eu,logbot,up
from math import isqrt
def seventh(n):
    a=0;b=1<<((n.bit_length()+6)//7)
    while a+1<b:
        c=(a+b)//2
        if c**7<=n:a=c
        else:b=c
    return a
def binary(x):
    # H(1,x)=(1+x) log(1+x) - x log x
    return mul(S+x,logbot(S+x))-(roof(x,logbot(x)+10000) if x else 0)
def saving(x):
    # 1+x-(1+x^(8/7))^(7/8)
    a=seventh(x**8//S)+1
    t=(S+a)**7*S
    return S+x-isqrt(isqrt(isqrt(t)))-1
G=1000
def table(f):
    return [0]+[f(i*step)for i in range(1,G+1)]
HB=table(binary);SV=table(saving)
def chord(a,b,tab):
    if a<b:a,b=b,a
    if a==b:return mul(a,tab[G])
    i,j=divmod(G*b,a)
    return ((a-j)*tab[i]+j*tab[i+1])//S
def test():
    for i in (370,416):
        h=mul(i*step,binary((1000-i)*S//i))
        assert 6585*S//10000<h<679*step-1000000
    assert mul(395*step,binary(605*S//395))>670*step
    assert logbot(469*S)+10000<6151*S//1000
    for j in range(1870):
        w=(j+1)*(S//10000)
        f=binary(el(-roof(L+2*K,w)))
        assert f>55*S//100
        h=min(679*step,832*step-450*j*(S//10**6))
        for r in (22*step,h):
            if r<22*step:continue
            assert mul(mul(381*step,r),584*step-up(r*S,f))>40*S//10000
    print("Verified last-coordinate selection on 1870 weight intervals")
def cover(box,arr,terms,N,f,pad,c2,need,end):
    p,q,h,k,_,_=box
    if (p<395 and p-box[5]<150) or p<370 or q>416 or need>=40*S//10000:return False
    # H_i < .022.  The probability of ambiguous lower endpoints is at most H_i/.55.
    delta=mul(381*step,(960-q)*step)
    coeff=(7*delta-roof(phi0+1,(1000-p)*step))//8
    if coeff<=0:return False
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    @lru_cache(None)
    def lower(a,b):
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        X=el(-roof(L,b)-roof(K,roof(b,b)))
        return el(P),X*S//(k*step)
    def cost(a,b,c,d):
        Y,X=lower(a,b);Z,W=lower(c,d)
        return chord(Y,Z,SV)+mul(coeff,chord(X,W,HB))
    def check(a,b,l,h):
        c=a+l
        if c>S:return True
        d=min(S,b+h)
        v=cost(a,min(b,S-l),c,d)
        if v>=target:return True
        if b-a<=S//100000 or b-a<h-l:return False
        mid=(a+b)//2
        return check(a,mid,l,h) and check(mid,b,l,h)
    todo=[(0,187*step)]
    while todo:
        l,h=todo.pop()
        # On this interval the adjusted value at M_i is bounded by a local grid maximum.
        j=(S-h)*N//S;last=up((S-l)*N,S)
        credit=c2-pad-max(f[i]-r*(N-i)//N for i in range(j,last+1))
        target=up(end*need-cost(S-h,S-l,S,S)-credit,4)
        if target<=0 or check(0,S-l,l,h):continue
        if h-l<=S//10000:return False
        mid=(l+h)//2
        todo.extend([(l,mid),(mid,h)])
    return True
if __name__=="__main__":test()
