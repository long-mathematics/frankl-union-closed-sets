from probe import Z, Yentry, comb, cap, plus
from math import lcm, gcd
from functools import reduce

def integer(row):
    den=reduce(lcm,(v.denominator for v in row.values()),1)
    nums={k:int(v*den)for k,v in row.items() if v}
    g=reduce(gcd,nums.values(),0)
    return {k:v//g for k,v in nums.items()}

def hostcuts():
    for r in range(4,14):
        t=15-r
        for j in range(1,t):
            def deficit(a):
                # Unmarked j-sets not avoiding extensions, weighted by internal a-count.
                return plus(*[(comb(t-d,j),Yentry(3,r,d,0,0,a)) for d in range(t-j+1)],
                            (-comb(t,j)*comb(r,a), Z(r,j,0,a,0)))
            total=deficit(0)
            for a in range(3,r):
                w=deficit(a)
                yield integer(plus((-1,w)))
                yield integer(plus((1,w),(-cap(a,r),total))) if j>1 else integer(w)
            if j>2:
                # All present unmarked j-extensions fail avoidance. Every failure
                # contains some unmarked b-extension, b >= 2.
                yield integer(plus((-1,total),*[(1,Yentry(3,r,d,j,0,r)) for d in range(t-j+1)]))
                yield integer(plus((1,total),*[(-comb(t-d-b,j-b),Yentry(3,r,d,b,0,r))
                                              for d in range(t-j+1) for b in range(2,j+1)]))
