"""Layer allocation for arbitrary maximum degree. Integer one-sided bounds."""
from functools import lru_cache
from math import comb
if not __debug__:
    raise RuntimeError("Please enable assertions")
S=10**14
def ceil(x,y):
    return -(-x//y)
def up(x,n): return ceil(x**n,S**(n-1)) if n else S
def down(x,n): return x**n//S**(n-1) if n else S

@lru_cache(None)
def slopes(D,p,A):
    # The list stores prefix sums of upper bounds on w_i/A^(p-i)
    # and suffix sums of upper bounds on w_i, in increasing exponent.
    l=2**(D-1)
    val=[]
    for j in range(p+1):
        num=comb(p,j)*(l//2)**j*(l//2-1)**(p-j)
        den=l**p
        val.append((ceil(S*num*S**j,den*A**j),ceil(S*num,den)))
    b=sum(v for _,v in val)
    a=0
    out=[(0,b)]
    for h,v in val:
        a+=h
        b-=v
        out.append((a,b))
    return out

def cov(D,p,A,t,z=S):
    # All input and output values except D,p are scaled by S.
    return min(S,ceil(min(a*t+b*z for a,b in slopes(D,p,A)),S))

@lru_cache(None)
def charge(D,p,A,numer,denom):
    # price = numer/(S*denom)
    return min(numer*down(A,j)//(S*denom)-cov(D,p,A,up(A,j)) for j in range(p+1))

def solve(D,k,K,steps=400):
    """Max degree D, sizes k through K, frequency of a degree-D point."""
    assert 3<=D<=8 and D<k<=K and steps>0
    b=S-S//(2**(D-1))
    a=[S//2]
    def layer(degree,s,shift):
        R=S
        for j in range(degree-1,0,-1):
            A=a[max(0,s-j-shift)]
            J=min(charge(D,p,A,R,j+1) for p in range(s,K))
            R=max(0,S+(degree-j)*J)
        return degree*R
    for s in range(1,k):
        A=a[-1]
        q=S-down(S-up(b,s),D-1)
        loss=ceil(S*q,S+q)
        if 2*A*(S+2*(S-b)) >= 2*S*S:
            prices=[layer(r,s,1) for r in range(1,D)]
            worst=0
            for i in range(steps):
                lo=i*S//steps
                hi=ceil((i+1)*S,steps)
                f=0
                for R in prices:
                    f=min(S,f+cov(D,s,A,hi,S-f))
                    worst=max(worst,ceil(S*S*f,S*S+R*lo))
            loss=min(worst,loss)
        a.append(S-loss)
    odds=layer(D,k-1,0)*down(a[-1],K-1)//S
    return S*odds//(S+odds)

if __name__=="__main__":
    for D,k,K,limit in [(3,9,13,5065),(3,10,19,5057),(3,11,27,5049),
                        (4,24,24,5246),(4,24,25,5062),(4,25,31,5213),(4,26,38,5313),
                        (5,64,65,5608),(5,66,73,6741),(5,64,69,5220),(5,65,79,5317)]:
        value=solve(D,k,K)
        print(D,k,K,'frequency lower bound scaled by',S,':',value,flush=True)
        assert value*10000 > limit*S
    print('PASS')
