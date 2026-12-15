"""Standalone integer interval checks for the fixed-entropy tail estimate."""
from functools import cache
if not __debug__: raise RuntimeError('Enable assertions')
S=10**18
phi=1618033988749894849
assert (phi-1)**2-(phi-1)*S-S*S<0<phi**2-phi*S-S*S
def up(a,b):return -(-a//b)
def logpart(a,b):
    # log(a/b), 1 <= a/b <= 2, lower approximation
    assert b<=a<=2*b
    t=(a-b)*S//(a+b)
    r=t*t//S
    v=0
    for i in range(43,0,-2):
        v=2*S//i+r*v//S
    return t*v//S
ln2=logpart(2,1)
@cache
def eta(x):
    assert 0<x<=S
    y=x;j=0
    while 2*y<=S:y*=2;j+=1
    return x*(j*ln2+logpart(S,y))//S
def at(x):
    b=eta(x)+eta(S-x)
    return b*S//x,up((b+100000)*S,x)
def scalar():
    assert at(62*S//100)[0]>106*S//100
    assert ln2+10000<694*S//1000
    assert 4*ln2+logpart(100,64)+2*ln2>46*S//10
    todo=[(62*S//100,99*S//100)]
    leaves=0
    while todo:
        l,h=todo.pop()
        a=at(l)[1]
        gap=max(0,106*S//100-at(h)[0])
        if at(up(h*h,S))[0]*20*S*S >= a*(20*S*phi+gap*gap):
            leaves+=1
            continue
        assert h>l+1,(l,h)
        k=(l+h)//2
        todo.extend([(l,k),(k,h)])
    print('Scalar intervals',leaves)
def gain(Q,d,b):
    # lower bound for all conditional entropies b' >= b
    x=Q-d
    assert 0<d<Q<=S and b>=0
    cut=106*x//100
    if b>=cut:return 381*d*b//(1000*S)
    best=381*d*cut//(1000*S)
    for lo in range(b,cut,S//10000):
        gap=max(0,cut-lo-S//10000)
        best=min(best,381*d*lo//(1000*S)+lo*gap*gap//(20*S*x))
    return best
if __name__=='__main__':
    scalar()
    for M in [469,499]:
        for q,k in [(590,250),(611,248)]:
            b=395*S//1000
            d=1000*S//(M*k)
            old=381*d*b//(1000*S)
            new=gain(q*S//1000,d,b)
            print('M, 1000Q, 1000h, old, new in units of 1e-18',M,q,k,old,new)
            assert new>old
