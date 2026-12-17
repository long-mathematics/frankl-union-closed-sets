"""Select four light final directions and check the entropy alternatives."""
import edge, scalar, many
from functools import lru_cache
from bounds import S,step,phi0,el,eu,mul,up,roof
@lru_cache(None)
def forced(q,k,end,thr):
    return scalar.gain((1000-q)*scalar.S//1000,1000*scalar.S//(end*k),thr*scalar.S//1000)*end*S//scalar.S
@lru_cache(None)
def support(q,target,thr,t):
    Q=(1000-q)*step
    F=edge.f(t*step)
    def enough(x):
        return mul(mul(381*step,x),Q-up(x*S,F))>target
    # If H_{j-1} < b0 and next b < thr, then H_j < b0+thr.
    # Exclude the entire interval [b0,b0+thr] by concavity.
    lo=0;hi=mul(F,Q)//2
    if not enough(hi):return -1
    while hi>lo+1:
        a=(lo+hi)//2
        if enough(a):hi=a
        else:lo=a
    if not enough(hi+thr*step):return -1
    return (Q-up(hi*S,F))//step
def suffix(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    if h>0:
        z=up(S**3,start*(h*step)**2)
        A=el(arr[0]+sum(arr[8:]))
        credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
        need-=credit//end
    if need<=0:return 4
    if q>500 or k*end<2000:return False
    for thr in [70,62,55,48,42,35]:
        H=forced(q,k,end,thr)
        if H*4<end*need:continue
        D=support(q,need,thr,334)
        if D<310 or 9*mul(381*step,D*step)<roof(phi0+1,(1000-p)*step):continue
        for mesh in [10,5,2]:
            v=many.table(box,arr,terms,N,f,pad,c2,[(D,200,4)],mesh)[0][0]
            if 4*v>=end*need:return 9
            if 4*v<end*need-S//4:break
        return False
    return False
