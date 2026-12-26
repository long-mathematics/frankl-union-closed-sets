"""Bound the rank sum of any 245-set downset with 15 letter degrees at least five."""
from functools import cache
if not __debug__: raise SystemExit('Assertions required')

limit=245
U=[0,0]
for a in range(2,limit+1):
    U.append(max(U[i]+U[a-i]+i for i in range(1,a//2+1)))

@cache
def projection(r,k):
    # Upper bound for the contribution of k coordinates to rank sum.
    return max((U[i]+projection(r-i,k) for i in range(1,min(r,1<<k)+1)),default=0)

@cache
def basic(n,m,t):
    if m>1<<n or m<=n:return -1
    if not n:return 0
    best=-1
    for i in range(max(1,t),min(m//2,U[m]//n)+1):
        y=basic(n-1,m-i,(i+1)//2)
        if y>=0 and y+U[i]>=(n-1)*i:best=max(best,y+U[i]+i)
    return best

@cache
def possible(n,m,F,need):
    if m>245-3*(15-n):return False
    if basic(n,m,F[1] if n else 0)<max(need,F[-1]):return False
    if not n:return True
    for r in range(max(1,F[1]),min(m//2,U[m]//n)+1):
        w=max(need,F[-1],n*r)-r-U[r]
        if basic(n-1,m-r,(r+1)//2)<w:continue
        L=tuple(max(i*r,F[i+1]-r)-projection(r,i)for i in range(n))
        if possible(n-1,m-r,L,w):return True
    return False

if __name__=='__main__':
    assert basic(15,245,5)==900
    assert not possible(15,245,tuple(5*i for i in range(16)),887)
    print('At 245, canonical total at most',886,'and distinct wins at least',15*123-886)
