#!/usr/bin/env python3
"""Exact interval exclusions for the two-coordinate and second-moment tests.
Run under Python 3.10+ without -O. No nonstandard packages are needed.
"""
import math,sys
from functools import lru_cache
if not __debug__: raise RuntimeError("Assertions are required")
S=10**16
def up(a,b):
    assert b>0
    return -((-a)//b)
def mul(x,y):return x*y//S
def roof(x,y):return up(x*y,S)
def sq(x):return roof(x,x)
def div(x,y):return up(S*x,y)
def root(x):return math.isqrt(S*x)+1
@lru_cache(200000)
def ex(x):
    """Return lower and upper fixed-point bounds on exp(x/S)."""
    if x<0:
        a,b=ex(-x)
        return S*S//b,up(S*S,a)
    assert x<=1024*S
    a=b=S
    for i in range(18,0,-1):
        a=S+a*x//(1024*S*i)
        b=S+up(b*x,1024*S*i)
    b+=1   # 3/19! < 1/S
    for _ in range(10):
        a=mul(a,a)
        b=roof(b,b)
    return a,b
def el(x):return 0 if x< -1024*S else ex(x)[0]
def eu(x):return ex(x)[1]
def logpart(a,b):
    # 1 <= a/b <= 2. Use 2*atanh((a-b)/(a+b)).
    assert b<=a<=2*b
    t=(a-b)*S//(a+b)
    r=mul(t,t)
    v=0
    for i in range(35,0,-2):
        v=2*S//i+mul(v,r)
    return mul(v,t)
ln2=logpart(2,1)
@lru_cache(400000)
def eta(x):
    assert 0<=x<=S
    if not x:return 0
    y=x;j=0
    while 2*y<=S:y*=2;j+=1
    return mul(x,j*ln2+logpart(S,y))
def lo(x,y):
    assert x<=y
    return min(eta(x),eta(y))
def hi(x,y):
    assert x<=y
    if el(-S)<=y and x<=eu(-S):return eu(-S)
    return max(eta(x),eta(y))+10000
# Fractional bounds for phi, 1/e
F=16180339887498948
assert F*F-F*S-S*S<0<(F+1)**2-(F+1)*S-S*S
def phi(x):return mul(F,x) if x>=0 else mul(F+1,x)
def m(x):return mul(x,S-x)
@lru_cache(200000)
def bonus(p,q,r,s):
    # p..q for marginal, r..s joint presence
    if s>p or q-p>S//10:return 0
    c=hi(r,s)+2*hi(p-s,q-r)+hi(S-2*q+r,S-2*p+s)
    a,b=mul(S-q,S-q),sq(S-p)
    u,v=mul(S-2*q+r,S-2*q+r),sq(S-2*p+s)
    z=lo(u,v)+2*lo(max(0,a-v),b-u)+lo(max(0,S-2*b+u),min(S,S-2*a+v))
    return max(0,z-roof(roof(F+1,S-p),c))

@lru_cache(None)
def envelope(L,A,B):
    # Bound (exp(Ax-Bx^2)-1-Ax)/(exp(-Lx)-1+Lx) over x<=1.
    w=S//100
    ans=div(eu(roof(A,w))-S-mul(A,w),el(-roof(L,w))-S+mul(L,w))
    # Bisect cells unless the upper bound is already covered.
    stack=[(i*w,(i+1)*w) for i in range(1,100)]
    while stack:
        a,b=stack.pop()
        den=el(-roof(L,a))-S+mul(L,a)
        num=eu(roof(A,b)-mul(B,mul(a,a)))-S-mul(A,a)
        if num<=mul(ans,den):continue
        if b-a<=S//20000:
            ans=max(ans,div(num,den))
        else:
            v=(a+b)//2
            stack.extend([(a,v),(v,b)])
    return ans

def boundQ(p,q,r,s,V,a):
    # V bounds Var(S). a bounds E (S-p)_+.
    M=m(q)+1
    D=q-r
    # E T^2 <= D E T for T=p-Pr(i,j).
    best=roof(D,M)+roof(2*(S-p)-D,V)
    # Weighted triangle inequality for three independently sampled columns.
    d=p-s
    if 3*d>S and 2*m(p)>D:
        beta=(3*d-S)*(2*m(p)-D)//D
        g=max(3*D-S,up(D,5))
        C=min(D,div(2*roof(D,M+a)+2*roof(g,a),2*(m(p)+a)+beta))
        best=min(best,roof(C,M)+roof(2*(S-p)-C,V))
    return best

def check(H1,H2,P,L,tests,residual=False,*,moment_bound=boundQ):
    # all arguments scaled, tests in fixed point
    tests=[(A,B,envelope(L,A,B)) for A,B in tests]
    leaves=pairs=0
    stack=[(0,P,0,mul(L,P)+1)]
    while stack:
        p,q,d,e=stack.pop()
        R=P-p
        e=min(e,roof(L,R))
        if d>e:continue
        leaves+=1
        # phi(1-u)*(H-d_actual)-H, minimized at q and e
        base=min(mul(phi(S-q)-S,H) for H in (H1,H2))-roof(roof(F+1,S-p),e)
        if not residual and base>0:continue
        if residual:
            R0=S-2*p+eu(-H1)
            if el(base)>S+R0:continue
            z=mul(L,S-S//1000-2*q)
            assert z>0
            tail=min(S,eu(2*e-z),div(eu(2*e)-S,el(z)-S-z))
            beta=3*S if L>=25*S else S
            # removed rows with at most 1000 exceptional weights
            def penalty(H):
                return roof(H+beta,tail),roof(R0,eu(-beta))+1000*eu(H-H1)
        else:
            def penalty(H):return 0,0
        # Nonnegativity of the shifted moment remainders for V=L*(score-p).
        def impossible(shift):
            u=roof(L,q)+shift
            if u<=0:return False
            ratio=u*(S-eu(-u))//(eu(-u)-S+u)
            h=roof(L,R)-shift-ratio
            return roof(eu(e-shift) if h>=0 else el(d-shift),h)+ratio-mul(ratio-S,shift)<0
        if any(impossible(S*j//10) for j in (0,2,4,6,8,10,14,18,22)):continue
        G=roof(L,R)-S+eu(-d)
        assert G>=0
        M=m(p)
        if mul(L,p)>S:
            J=min(2*eu(e-S),eu(2*e-S),div(eu(2*e)-S+22*S//1000,4*S//10))
            def old(t):
                K=div(eu(t*q)-S-t*q,mul(L,p)-S)
                loss,extra=penalty(t*q)
                return el(base+t*(M-div(J,L))-loss)>S+t*R+roof(K,G)+extra
            if any(old(t) for t in (10,6,3,12,8,5,4,2,14,16,18,20,22)):continue
        if p>0 and q-p<=S//50:
            den=el(-roof(L,p))-S+mul(L,p)
            if den>0 and e<5*S:
                V=min(m(q)+1,div(roof(eu(e)-S,sq(q)),den))
                a=min(m(q)+1,div(eu(e-S),L),div(e+root(up(e,2)),L))
                values=[]
                for A,B,K in tests:
                    loss,extra=penalty(up(A*A,4*B))
                    if residual and H1==9*S:
                        # Derivative bound on exp(Ax-Bx^2) for the lightest size range
                        loss=0
                        extra=roof(R0,eu(roof(A,S-p)-mul(B,mul(S-q,S-q))))+roof(eu(up(A*A,4*B)-H1),root(roof(2*B,eu(-S))))
                    values.append((base+mul(A,M)-loss,B,S+roof(A,R)+roof(K,G)+extra))
                # Cover r in [0,p_actual]. The last interval uses only r>=.1.
                todo=[(0,S//10),(S//10,q)] if q>S//10 else [(0,q)]
                while todo:
                    r,s=todo.pop()
                    pairs+=1
                    Q=moment_bound(p,q,r,s,V,a)
                    if r>=S//10:g=0
                    else:g=bonus(p,q,r,s)
                    if any(el(b+g-roof(B,Q))>u for b,B,u in values):continue
                    if r>=S//10 or s-r<=max(S//100000, (q-p)//2,div(e-d,L)//2):
                        break
                    z=(r+s)//2
                    todo.extend([(z,s),(r,z)])
                else:continue
        if max(q-p,e-d)<=100000000000:
            raise ArithmeticError('Unresolved box',tuple(u/S for u in (p,q,d,e)))
        if (q-p)*L>=(e-d)*S:
            z=(p+q)//2;stack.extend([(p,z,d,e),(z,q,d,e)])
        else:
            z=(d+e)//2;stack.extend([(p,q,d,z),(p,q,z,e)])
    print("verified",H1/S,H2/S,P/S,L/S,leaves,pairs,flush=True)
# H1,H2 in nats, frequency in ten-thousandths, L, A, B
TABLE=[
(470,692,3855,340,38,49),
(300,470,3870,225,36,46),
(225,300,3890,150,33,42),
(150,231,3900,110,31,39),
(106,155,3950,77,28,35),
(75,106,4000,53,26,31),
(60,90,4025,46,25,30),
(45,60,4100,32,23,27),
(32,45,4160,23,21,24),
(22,32,4250,14,17,19),
(15,22,4350,10,14,15),
(10,15,4450,7,12,12),
(10,13,4500,6,11,11),
(7,10,4550,5,10,9),
(5,7,4550,4,9,8),
]
FIRST_RESIDUAL=len(TABLE)
TABLE+=[
(90,106,4000,60,26,31),
(60,90,4025,46,25,30),
(45,60,4080,33,23,27),
(40,45,4080,26,20,23),
(31,40,4167,24,20,22),
(24,32,4167,18,17,19),
(18,24,4167,13,15,16),
(14,18,4167,10,14,15),
(12,15,4167,9,12,12),
(9,12,4167,7,11,16),
]
def run(i):
    h,H,P,L,A,B=TABLE[i]
    tests=[(A*S*j//10,B*S*j//10) for j in (10,9,7,5,3)]
    if h==9:
        tests.extend((v*S,z*S) for v,z in [(5,7),(9,12),(7,9),(12,14),(7,15),(4,9),(5,13),(3,7)])
    check(h*S,H*S,P*S//10000,L*S,tests,i>=FIRST_RESIDUAL)
if __name__=='__main__':
    for h,j in [(692,300),(470,204),(300,130),(231,100),(155,67),(106,46),(90,39),(60,26),(45,19),(32,13),(22,9),(15,6),(10,4)]:
        assert el(h*S)>S*10**j
    assert eu(9*S)<8104*S and el(40*S)>10**17*S and el(13*S)>10**5*S
    for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(len(TABLE))):
        run(i)
