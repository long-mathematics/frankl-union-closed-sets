"""Rigorous boxes for the entropy and exponential tilt bound.
Python 3.10+, standard library. All real bounds use integer multiples of 1/B.
"""
from functools import lru_cache
from math import factorial

if not __debug__:
    raise SystemExit('Run with assertions enabled')
B = 10**18
C = 38196*B//100000
U = B-C
assert U*(U+B) > B**2
assert 3*B < 100*factorial(19)

def up(a,b):
    assert b>0
    return -((-a)//b)

@lru_cache(maxsize=65536)
def exp_bounds(x):
    assert -64*B <= x <= 64*B, x
    if x<0:
        lo,hi=exp_bounds(-x)
        return B*B//hi,up(B*B,lo)
    # Horner evaluation through degree 18 at x/(64 B).
    lo=hi=B
    for j in range(18,0,-1):
        lo=B+lo*x//(64*B*j)
        hi=B+up(hi*x,64*B*j)
    hi+=100    # Taylor remainder is at most 3/19!
    for _ in range(6):
        lo,hi=lo*lo//B,up(hi*hi,B)
    return lo,hi

def el(x): return exp_bounds(x)[0]
def eu(x): return exp_bounds(x)[1]

def verify(P,limit,t=12,start=0,penalty=0):
    # P and H=log m are scaled, limit and t are ordinary integers.
    # L=3H/5. d ranges from 0 to L(P-p).
    pmin=P-up(5*(P-C),2)
    if start: # residual theorem
        pmin=B//4
        assert start>=13 and P==2*B//5
    assert 0 < pmin < P < B//2
    Hmax=limit*B
    dmax=up(3*Hmax*(P-pmin),5*B)
    stack=[((start*B if start else Hmax//2,Hmax),(pmin,P),(0,dmax))]
    widths=tuple(v-u for u,v in stack[0])
    leaves=0
    while stack:
        box=stack.pop()
        (H1,H2),(p1,p2),(d1,d2)=box
        L1,L2=3*H1//5,up(3*H2,5)
        D2=up(L2*(P-p1),B)
        d2=min(d2,D2)
        if d1>d2: continue
        # Upper bound for M. Discard the positive exp(-L p) in the denominator.
        num=eu(t*p2)-B-t*p2
        den=L1*p1//B-B
        assert den>0 and num>0
        residual=D2-B+eu(-d1)
        assert residual>=0
        M=B+t*(P-p1)+up(num*residual,den)
        # Upper bound for L times the clipping loss.
        loss=min(2*eu(d2-B),eu(2*d2-B),up(5*(eu(2*d2)-B+22*B//1000),2))
        # Lower bound for t E[min(x(Z),p)] minus KL upper bound.
        z=t*(p1*(B-p1)//B-up(loss*B,L1))
        z-=up(max(H1*(p2-C),H2*(p2-C))+(B-p1)*d2,U)
        if start:
            # For H1>60 evaluate exp(-H1) at -60 instead.
            invN=eu(-min(H1,60*B))
            R=B-2*p1+invN
            if el(z+t*up(loss*B,L1)-t*(p1*(B-p1)//B))>B+R:
                leaves+=1
                continue
            M+=up(R*eu(-penalty),B)+100*up(invN*eu(t*p2),B)
            a=L1*(B-2*p2-B//100)//B
            prob=min(eu(2*d2-a),up((eu(2*d2)-B)*B,el(a)-B-a))
            z-=up((t*p2+penalty)*prob,B)
        if z>0 and el(z)>M:
            leaves+=1
            continue
        # Bisect the largest relative width. The choice only affects running time.
        box=((H1,H2),(p1,p2),(d1,d2))
        i=max(range(3),key=lambda j:(box[j][1]-box[j][0])*B//widths[j])
        a,b=box[i]
        mid=(a+b)//2
        assert a<mid<b,(box,z,M)
        for pair in ((a,mid),(mid,b)):
            stack.append(box[:i]+(pair,)+box[i+1:])
    print('PASS',P,'/',B,'from H =',start if start else str(limit)+'/2','through',limit,'t =',t,'certified boxes',leaves)

if __name__=='__main__':
    assert el(45*B)**2 > B**2*10**39
    verify(4001*B//10000,90)
    verify(4050*B//10000,60,11)
    verify(4100*B//10000,45,9)
    for start,end,t,penalty in [(13,15,3,4),(15,24,4,4),(24,40,10,10),(40,90,12,45)]:
        verify(2*B//5,end,t,start,penalty*B//10)
