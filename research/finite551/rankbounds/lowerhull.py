from functools import cache
from math import comb
from limits import cap,plus
@cache
def sharp(a,t):
    pops=[i.bit_count() for i in range(1<<a)]
    ones=[0]*(a+1)
    out=[]
    for m in range(2,(1<<a)+1):
        # Add empty. For m <= half, discard full in the prescribed-union bound.
        n=m-int(m<=1<<(a-1))
        if m==2:prev=0
        for z in range(prev,n):ones[pops[z]]+=1
        prev=n
        k=(n-1).bit_length()
        y=comb(k,t)+sum(ones[max(0,k-t+1):])-1
        while len(out)>1:
            x0,y0=out[-2];x1,y1=out[-1]
            if (m-1-x1)*(y1-y0)>(x1-x0)*(y-y1):break
            out.pop()
        out.append((m-1,y))
    return [(x1-x0,y1-y0,x1*y0-x0*y1) for (x0,y0),(x1,y1) in zip(out,out[1:])]

def rank_rows():
    for a in range(6,15):
        r=15-a
        for t in range(cap(a-1,a)+1):
            H=plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
            for j in range(r+1):
                def f(h):
                    b=h+j
                    if b<3:return {}
                    if b==15 or a==b==h:return H
                    return {(321,a,b,h,t):1}
                for b in range(1,a-1):
                    for dx,dy,c in sharp(a,b):
                        if dx==dy or dy==0:continue
                        yield plus(*[((dx*(h<=b)-dy)*comb(a,h),f(h))for h in range(1,a+1)],(-c,f(a)))
