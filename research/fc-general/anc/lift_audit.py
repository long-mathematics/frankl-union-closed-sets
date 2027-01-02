"""Count omitted rows by products, and check the increment series."""
from math import comb,prod
from fractions import Fraction as Q
if not __debug__:raise RuntimeError("assertions required")
weights=(69728,25257,12272,4524,2080,832)
total=[0]*12
for i in range(12):
    b=i//4;c=i%4
    blocks=[]
    for j in range(3):
        allowed=[]
        for x in range(16):
            if j==b and not x>>c&1:continue
            if j<=b and any(x&e==e and (j<b or e>>c&1) for e in (7,11)):continue
            allowed.append(x)
        blocks.append(allowed)
    assert [len(x) for x in blocks]==[13]*b+[5+(c>=2)]+[16]*(2-b)
    for v in range(12):
        j,t=divmod(v,4)
        balance=sum(1-2*((x>>t)&1) for x in blocks[j])*prod(len(blocks[u]) for u in range(3) if u!=j)
        if i<2:balance+=1-2*(v in (2,3))
        total[v]+=weights[i//2]*balance
assert total==[-1152]*12
print('product balances',total)
def divide(nums,den,degree):
    a=[]
    for k in range(degree+1):
        c=nums.get(k,0)-sum(x*a[k-i] for i,x in enumerate(den[1:],1) if i<=k)
        a.append(Q(c,den[0]))
    return a
def C(n,r):return comb(n,r) if r>=0 else 0
# Coefficient of binom(t,j) in the s-step increment is the coefficient
# of z^(k-j) after removing the common (1+z)^t factor.
N=88
for s in range(1,73):
    q=divide({i+2:comb(s,i) for i in range(1,s+1)},[2,2,1],N)
    r=divide({i+9:comb(s,i) for i in range(1,s+1)},[comb(12,j) for j in range(1,13)],N)
    assert q[:5]==[0,0,0,Q(s,2),Q(s*(s-3),4)] and r[:11]==[0]*10+[Q(s,12)]
    if s==12:
        assert all(q[t]==sum(2*C(b,t-3)+C(b,t-4) for b in [0,4,8])
                   and r[t]==(t==10) for t in range(N+1))
    assert all((x+y).denominator==1 for x,y in zip(q,r))==(s%12==0)
    if s in (4,12):
        for a in range(1,7):
            rr=divide({i+9:comb(s*a,i) for i in range(1,s*a+1)},[comb(12,j) for j in range(1,13)],N)
            for d in range(N+1):
                assert rr[d]==sum(r[d-i]*comb(s*b,i) for b in range(a) for i in range(min(d,s*b)+1))
print('increments through rank',N,'steps 1-72, repeated 4 and 12 steps')
print('PASS')
