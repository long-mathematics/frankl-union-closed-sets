"""Count the omitted rows by block products. No original proof code imported."""
from fractions import Fraction as Q
from math import prod,comb

if not __debug__: raise RuntimeError('enable assertions')
def audit():
    core=[{0,1,2},{0,1,3}]
    block=[{i for i in range(4) if m>>i&1} for m in range(16)]
    early=[S for S in block if not any(C<=S for C in core)]
    assert len(early)==13
    # If a column is in block j, the missing rows have product form
    # with one local factor, except for the restored 10-set.
    total=[0]*12
    for i,w in enumerate([69728,25257,12272,4524,2080,832]):
        for v in [2*i,2*i+1]:
            j,l=divmod(v,4)
            local=[S for S in block if l in S and not any(l in C and C<=S for C in core)]
            factors=[early]*j+[local]+[block]*(2-j)
            num=prod(map(len,factors))
            for u in range(12):
                b,k=divmod(u,4)
                incl=sum(k in S for S in factors[b])*(num//len(factors[b]))
                bal=num-2*incl
                if v<2:bal+=-1 if u in [2,3] else 1
                total[u]+=w*bal
    print('Balances by products',total)
    assert total==[-1152]*12

def q(n):
    # Series division by 2 + 2z + z^2.
    a=b=Q(0)
    for i in range(9):
        a,b=b,(comb(n,i)-int(i==0)-2*b-a)/2
    return b

def L(t):return 2*comb(t,7)+comb(t,6)
def diff(row):return [v-u for u,v in zip(row,row[1:])]
def polynomial():
    # Degree <= 8. Equality at nine points suffices.
    for n in range(9):
        assert q(n+4)-q(n)==L(n)
        assert q(n+12)-q(n)==sum(L(n+4*j) for j in range(3))
    a=[1+q(t+12)-q(t) for t in range(9)]
    coeff=[]
    while a:
        coeff.append(a[0])
        a=diff(a)
    print('Binomial coefficients of increment',list(map(int,coeff)))
    assert all(v.denominator==1 for v in coeff)
    assert coeff[-1]==0
if __name__=='__main__':
    audit(); polynomial()
    print('PASS')
