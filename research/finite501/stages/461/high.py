"""Gain from a high final entropy and the unused price at its mark."""
from newforest import *
def bound(q,k,N,fgrid,r,c2,pad,need):
    def improve(i):
        t=per(i)
        b=per(395)
        for _ in range(3):
            D=per(1000-q)-up(need*S,mul(per(381),b))
            assert D>0
            z=ratio(t)
            x=up((up(per(q)*S,D)-mul(t-step,z))*S,S+z)
            if x<0:return S
            z=max(z,el(-roof(t,L+7*x+roof(K,t))))
            b=max(b,mul(D,binary(z)))
        return b
    # lower bound on gain in units of m
    return min(c2-pad-max(fgrid[j]-r*(N-j)//N for j in range(N-(i*N+999)//1000,N-(i-1)*N//1000+1))+
        mul(per(381),improve(i))*S//per(k) for i in range(1,1001))
